# uz-asr-bench

An open, reproducible benchmark of speech recognition (ASR) models on **Uzbek**.

Which open model understands spoken Uzbek best, and where does each one fail? This repo answers that
with the same test set, the same text normalization and the same scoring for every model. Anyone can
rerun it on a regular CPU and add a new model with one script.

> 🇺🇿 O'zbek tilidagi nutqni matnga aylantiruvchi ochiq modellarni bir xil test to'plamida solishtirish.
> 🇷🇺 Открытое сравнение моделей распознавания узбекской речи на одном тестовом наборе.

## Results

FLEURS Uzbek (`uz_uz`) test set, first 200 clips sorted by file name (~41 minutes of read speech).
Lower is better.

<!-- RESULTS:START -->
| System | Clips | WER % | CER % | RTF (CPU) |
|---|---:|---:|---:|---:|
| GigaAM Multilingual v2 RNN-T, punctuated head (`e2e`) | 200 | **7.0** | **2.0** | 2.12 |
| GigaAM Multilingual v2 RNN-T, plain head (`raw`) | 200 | 10.0 | 4.1 | 2.12 |
| Whisper large-v3-turbo | — | _pending_ | _pending_ | — |

**First findings**

- GigaAM handles read Uzbek well: about 7 wrong words in 100, 2 wrong characters in 100.
- Most of the gap between the two GigaAM heads is **numbers**. The plain head writes them as words
  (`o'n yetti`, `bir ming to'qqiz yuz qirqinchi`), the punctuated head and the FLEURS references use digits
  (`17`, `1940`). A number normalizer (words ↔ digits) is the obvious next step for fair scoring and for
  real apps that need digits (prices, phone numbers, dates).
- On a 4-thread CPU without GPU GigaAM runs at ~2× real time (2 s of compute per 1 s of speech).
<!-- RESULTS:END -->

- **WER** — word error rate, **CER** — character error rate, after normalization (see below).
- **RTF** — processing time ÷ audio length on a 4-thread Intel i5-4590 CPU, no GPU. Below 1 = faster than real time.
- Per-clip predictions are in [`predictions/`](predictions), the worst clips per model in [`results/RESULTS.md`](results/RESULTS.md).

## Models

| System | Model | License |
|---|---|---|
| `gigaam-multilingual_v2_rnnt-raw` | [GigaAM](https://github.com/salute-developers/GigaAM) Multilingual v2 (RNN-T), plain-text head, `language="uz"` | MIT |
| `gigaam-multilingual_v2_rnnt-e2e` | same model, punctuated head | MIT |
| `whisper-large-v3-turbo` | [OpenAI Whisper](https://github.com/openai/whisper) large-v3-turbo via [faster-whisper](https://github.com/SYSTRAN/faster-whisper), int8, `language="uz"`, beam 5 | MIT |

GigaAM is developed by SaluteDevices (Sber). Whisper is developed by OpenAI. This project is not
affiliated with either.

## Normalization

Reference and hypothesis go through the same steps (`scripts/score.py`):

1. Lowercase, Unicode NFC.
2. Cyrillic Uzbek → Latin (a model that answers in Cyrillic is not penalized for the script).
3. All apostrophe variants (`' ʻ ʼ ‘ ’ \``) → `'`, so `o'zbek` and `oʻzbek` are the same word.
4. Hyphens → spaces, other punctuation removed.

## Run it yourself

Needs Python 3.12, [uv](https://github.com/astral-sh/uv) and ~1 GB of disk for the audio.

```bash
# 1. Test set: FLEURS Uzbek test (Google, CC-BY 4.0)
mkdir -p data/fleurs_uz/audio
curl -L -o data/fleurs_uz/test.tsv https://huggingface.co/datasets/google/fleurs/resolve/main/data/uz_uz/test.tsv
curl -L https://huggingface.co/datasets/google/fleurs/resolve/main/data/uz_uz/audio/test.tar.gz | tar -xz -C data/fleurs_uz/audio

# 2. Whisper + scoring
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python faster-whisper jiwer
.venv/bin/python scripts/run_whisper.py --model large-v3-turbo --limit 200

# 3. GigaAM (separate venv, CPU torch)
git clone https://github.com/salute-developers/GigaAM /tmp/GigaAM
uv venv --python 3.12 .venv-gigaam
uv pip install --python .venv-gigaam/bin/python torch torchaudio --index-url https://download.pytorch.org/whl/cpu
uv pip install --python .venv-gigaam/bin/python /tmp/GigaAM
.venv-gigaam/bin/python scripts/run_gigaam.py --model multilingual_v2_rnnt --limit 200

# 4. Score everything in predictions/
.venv/bin/python scripts/score.py
```

Runs are resumable: a rerun skips clips already in `predictions/*.jsonl`. Drop `--limit` to use all
862 test clips (~2.8 hours of audio).

## Add a model

Write `scripts/run_<name>.py` that appends `{"file": ..., "hyp": ..., "sec": ...}` lines to
`predictions/<system>.jsonl` (see `scripts/common.py`), then run `score.py`. Pull requests welcome.

## Roadmap

- [ ] Full 862-clip FLEURS test set
- [ ] More models: Whisper small/medium, MMS, wav2vec2/Conformer models fine-tuned on Uzbek
- [ ] More test data: Common Voice Uzbek, conversational and phone-quality speech, Uzbek-Russian code-switching
- [ ] Number normalization for Uzbek (words ↔ digits) and scoring with it
- [ ] Error analysis: names, Latin/Cyrillic, loanwords

## License

Code: MIT. Test data: [FLEURS](https://huggingface.co/datasets/google/fleurs), CC-BY 4.0 (not stored in
this repo, downloaded by the commands above).
