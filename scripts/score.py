"""Score every predictions/*.jsonl against FLEURS references and write results/RESULTS.md.

WER and CER are computed after the same normalization for reference and hypothesis:
lowercase, all apostrophe variants (' ` ʻ ʼ ‘ ’) -> ', hyphens -> space, other punctuation removed,
Cyrillic Uzbek transliterated to Latin (so a model that answers in Cyrillic is not punished for script).
"""
import json
import os
import re
import sys
import unicodedata

import jiwer

sys.path.insert(0, os.path.dirname(__file__))
from common import PRED_DIR, ROOT, load_fleurs  # noqa: E402

APOS = "'`ʻʼ‘’ʹ"
CYR = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "yo", "ж": "j", "з": "z",
    "и": "i", "й": "y", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r",
    "с": "s", "т": "t", "у": "u", "ф": "f", "х": "x", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "sh",
    "ъ": "'", "ь": "", "ы": "i", "э": "e", "ю": "yu", "я": "ya", "ў": "o'", "қ": "q", "ғ": "g'",
    "ҳ": "h",
}


def normalize(text):
    text = unicodedata.normalize("NFC", text).lower()
    text = "".join(CYR.get(ch, ch) for ch in text)
    text = "".join("'" if ch in APOS else ch for ch in text)
    text = text.replace("-", " ")
    text = re.sub(r"[^\w' ]+", " ", text)
    text = re.sub(r"(?<!\w)'|'(?!\w)", " ", text)  # stray quotes, keep o' g' and sa'y
    return re.sub(r"\s+", " ", text).strip()


def main():
    refs = {r["file"]: r for r in load_fleurs()}
    rows = []
    for path in sorted(PRED_DIR.glob("*.jsonl")):
        preds = [json.loads(line) for line in open(path, encoding="utf-8") if line.strip()]
        preds = [p for p in preds if p["file"] in refs]
        if not preds:
            continue
        ref = [normalize(refs[p["file"]]["ref"]) for p in preds]
        hyp = [normalize(p["hyp"]) for p in preds]
        audio_sec = sum(refs[p["file"]]["seconds"] for p in preds)
        cpu_sec = sum(p.get("sec", 0) for p in preds)
        rows.append({
            "system": path.stem,
            "clips": len(preds),
            "wer": jiwer.wer(ref, hyp) * 100,
            "cer": jiwer.cer(ref, hyp) * 100,
            "rtf": cpu_sec / audio_sec if audio_sec else 0,
            "examples": _worst(preds, ref, hyp),
        })
    rows.sort(key=lambda r: r["wer"])
    out = ROOT / "results" / "RESULTS.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text(_render(rows), encoding="utf-8")
    (ROOT / "results" / "results.json").write_text(
        json.dumps([{k: v for k, v in r.items() if k != "examples"} for r in rows], indent=2),
        encoding="utf-8")
    for r in rows:
        print(f"{r['system']:45s} clips={r['clips']:4d} WER={r['wer']:5.1f}% CER={r['cer']:5.1f}% RTF={r['rtf']:.2f}")


def _worst(preds, ref, hyp, n=5):
    scored = [(jiwer.wer(r, h) if r else 0, p["file"], r, h) for p, r, h in zip(preds, ref, hyp)]
    scored.sort(reverse=True)
    return [{"file": f, "wer": w * 100, "ref": r, "hyp": h} for w, f, r, h in scored[:n]]


def _render(rows):
    lines = [
        "# Results: FLEURS Uzbek (uz_uz) test",
        "",
        "Lower is better. WER = word error rate, CER = character error rate, after normalization",
        "(see `scripts/score.py`). RTF = processing time / audio length on a 4-thread Intel i5-4590 CPU.",
        "",
        "| System | Clips | WER % | CER % | RTF (CPU) |",
        "|---|---:|---:|---:|---:|",
    ]
    for r in rows:
        lines.append(f"| {r['system']} | {r['clips']} | {r['wer']:.1f} | {r['cer']:.1f} | {r['rtf']:.2f} |")
    lines += ["", "## Worst clips per system", ""]
    for r in rows:
        lines += [f"### {r['system']}", ""]
        for e in r["examples"]:
            lines += [f"- `{e['file']}` WER {e['wer']:.0f}%",
                      f"  - ref: {e['ref']}", f"  - hyp: {e['hyp']}"]
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    main()
