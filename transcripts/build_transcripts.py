"""Build transcript_full.txt and transcript_timestamped.md from transcript_raw.json."""
import json
from pathlib import Path

HERE = Path(__file__).parent
raw = json.loads((HERE / "transcript_raw.json").read_text(encoding="utf-8"))

# 1. transcript_full.txt — raw text as returned (already cleaned), add basic wrapping
text = raw["text"].strip()
(HERE / "transcript_full.txt").write_text(text + "\n", encoding="utf-8")

# 2. transcript_timestamped.md — minute-bucketed segments
words = raw["words"]


def fmt(t: float) -> str:
    m = int(t // 60)
    s = int(t % 60)
    return f"{m:02d}:{s:02d}"


# Group into ~1-minute buckets using word-level timestamps.
buckets: dict[int, list[dict]] = {}
for w in words:
    start = w.get("start")
    if start is None:
        continue
    minute = int(start // 60)
    buckets.setdefault(minute, []).append(w)

lines = [
    "# gpt-image-2 Live — Timestamped Transcript",
    "",
    f"- Source: YouTube live `sWkGomJ3TLI` (Introducing ChatGPT Images 2.0)",
    f"- Duration: {fmt(raw['audio_duration_secs'])} ({raw['audio_duration_secs']:.1f}s)",
    f"- Language: {raw['language_code']} (prob {raw['language_probability']})",
    f"- Transcription id: {raw['transcription_id']}",
    "",
]

for minute in sorted(buckets):
    chunk_words = buckets[minute]
    if not chunk_words:
        continue
    start_ts = chunk_words[0]["start"]
    # Rebuild a clean sentence-ish string.
    pieces: list[str] = []
    for w in chunk_words:
        t = w.get("text", "")
        if not t:
            continue
        if w.get("type") == "spacing":
            # Spacing tokens already contain a space; don't double up.
            if pieces and pieces[-1].endswith(" "):
                continue
            pieces.append(" ")
        else:
            pieces.append(t)
    body = "".join(pieces).strip()
    # Collapse multiple spaces
    body = " ".join(body.split())
    lines.append(f"## [{fmt(start_ts)}]")
    lines.append("")
    lines.append(body)
    lines.append("")

(HERE / "transcript_timestamped.md").write_text("\n".join(lines), encoding="utf-8")
print("Wrote transcript_full.txt and transcript_timestamped.md")
print("Full text chars:", len(text))
print("Buckets:", len(buckets))
