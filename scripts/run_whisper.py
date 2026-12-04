"""Transcribe the test set with Whisper via faster-whisper (CPU, int8).

    python scripts/run_whisper.py --model large-v3-turbo --limit 200

Writes predictions/whisper-<model>.jsonl; reruns skip finished clips.
"""
import argparse
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))
from common import PRED_DIR, append, done_files, load_fleurs  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="large-v3-turbo")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--compute-type", default="int8")
    args = ap.parse_args()

    from faster_whisper import WhisperModel

    model = WhisperModel(args.model, device="cpu", compute_type=args.compute_type,
                         cpu_threads=os.cpu_count() or 4)
    path = PRED_DIR / f"whisper-{args.model}.jsonl"
    done = done_files(path)
    rows = load_fleurs(args.limit)
    for i, row in enumerate(rows, 1):
        if row["file"] in done:
            continue
        started = time.monotonic()
        segments, _ = model.transcribe(row["path"], language="uz", beam_size=5,
                                       vad_filter=False, condition_on_previous_text=False)
        hyp = " ".join(s.text.strip() for s in segments).strip()
        append(path, {"file": row["file"], "hyp": hyp, "sec": round(time.monotonic() - started, 2)})
        print(f"[{i}/{len(rows)}] {row['file']}: {hyp[:80]}", flush=True)


if __name__ == "__main__":
    main()
