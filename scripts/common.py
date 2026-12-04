"""Shared helpers: test set manifest and resumable prediction files."""
import csv
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FLEURS_DIR = ROOT / "data" / "fleurs_uz"
PRED_DIR = ROOT / "predictions"


def load_fleurs(limit=None):
    """FLEURS uz_uz test rows sorted by file name (deterministic subset with --limit)."""
    rows = []
    with open(FLEURS_DIR / "test.tsv", encoding="utf-8") as fh:
        for r in csv.reader(fh, delimiter="\t", quoting=csv.QUOTE_NONE):
            rows.append({"file": r[1], "raw": r[2], "ref": r[3], "seconds": int(r[5]) / 16000})
    rows.sort(key=lambda r: r["file"])
    if limit:
        rows = rows[:limit]
    audio_root = FLEURS_DIR / "audio"
    paths = {p.name: p for p in audio_root.rglob("*.wav")}
    for r in rows:
        r["path"] = str(paths[r["file"]])
    return rows


def done_files(pred_path):
    if not pred_path.exists():
        return set()
    with open(pred_path, encoding="utf-8") as fh:
        return {json.loads(line)["file"] for line in fh if line.strip()}


def append(pred_path, record):
    pred_path.parent.mkdir(parents=True, exist_ok=True)
    with open(pred_path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")
        fh.flush()
        os.fsync(fh.fileno())
