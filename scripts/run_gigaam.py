"""Transcribe the test set with GigaAM. Run inside a venv that has `gigaam` installed.

    python scripts/run_gigaam.py --model multilingual_v2_rnnt --limit 200

Writes predictions/gigaam-<model>[-<head>].jsonl, one line per clip; reruns skip finished clips.
"""
import argparse
import os
import sys
import time
import warnings

sys.path.insert(0, os.path.dirname(__file__))
from common import PRED_DIR, append, done_files, load_fleurs  # noqa: E402

warnings.filterwarnings("ignore")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="multilingual_v2_rnnt")
    ap.add_argument("--language", default="uz", help="language tag, or 'auto' for detection")
    ap.add_argument("--limit", type=int, default=None)
    args = ap.parse_args()

    import torch
    import gigaam

    torch.set_num_threads(os.cpu_count() or 4)
    model = gigaam.load_model(args.model, fp16_encoder=False, device="cpu")
    language = None if args.language == "auto" else args.language
    kwargs = {"language": language} if language else {}

    rows = load_fleurs(args.limit)
    tag = f"gigaam-{args.model}" + ("" if language else "-auto")
    for i, row in enumerate(rows, 1):
        head_files = list(PRED_DIR.glob(f"{tag}*.jsonl"))
        if head_files and all(row["file"] in done_files(p) for p in head_files):
            continue
        started = time.monotonic()
        result = None
        for head_name, out in _transcribe(model, row["path"], kwargs).items():
            path = PRED_DIR / f"{tag}{'-' + head_name if head_name else ''}.jsonl"
            if row["file"] in done_files(path):
                continue
            result = out
            append(path, {"file": row["file"], "hyp": out, "sec": round(time.monotonic() - started, 2)})
        if result is not None:
            print(f"[{i}/{len(rows)}] {row['file']}: {result[:80]}", flush=True)


def _transcribe(model, path, kwargs):
    result = model.transcribe(path, **kwargs)
    if isinstance(result, dict):  # multi-head models: one prediction per head (e2e = punctuated)
        return {name: (r.text or "").strip() for name, r in result.items()}
    return {"": (getattr(result, "text", result) or "").strip()}


if __name__ == "__main__":
    main()
