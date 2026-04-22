"""results.json → web/lib/gallery-data.ts"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "docs" / "results.json"
DST = ROOT / "web" / "lib" / "gallery-data.ts"


def js_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def main() -> None:
    data = json.loads(SRC.read_text(encoding="utf-8"))
    ok = [r for r in data if r.get("ok")]
    ok.sort(key=lambda r: r["id"])

    lines = [
        "// Auto-generated from docs/results.json — do not edit by hand.",
        "// Run: python3 scripts/generate_gallery_data.py",
        "",
        "export type GalleryItem = {",
        "  id: string;",
        "  category: string;",
        "  style: string;",
        "  size: string;",
        "  quality: 'low' | 'medium' | 'high' | 'auto';",
        "  prompt: string;",
        "  revisedPrompt: string;",
        "  latencyS: number;",
        "  inputTokens: number;",
        "  outputTokens: number;",
        "  costUsd: number;",
        "  image: string;",
        "  width: number;",
        "  height: number;",
        "};",
        "",
        "export const GALLERY: GalleryItem[] = [",
    ]
    for r in ok:
        w, h = r["size"].split("x")
        usage = r.get("usage") or {}
        lines.append("  {")
        lines.append(f"    id: {js_str(r['id'])},")
        lines.append(f"    category: {js_str(r['category'])},")
        lines.append(f"    style: {js_str(r.get('style',''))},")
        lines.append(f"    size: {js_str(r['size'])},")
        lines.append(f"    quality: {js_str(r['quality'])},")
        lines.append(f"    prompt: {js_str(r.get('prompt',''))},")
        lines.append(f"    revisedPrompt: {js_str(r.get('revised_prompt',''))},")
        lines.append(f"    latencyS: {r.get('latency_s', 0)},")
        lines.append(f"    inputTokens: {usage.get('input_tokens', 0)},")
        lines.append(f"    outputTokens: {usage.get('output_tokens', 0)},")
        lines.append(f"    costUsd: {r.get('actual_cost_usd', 0)},")
        lines.append(f"    image: {js_str('/gallery/' + r['id'] + '.webp')},")
        lines.append(f"    width: {int(w)},")
        lines.append(f"    height: {int(h)},")
        lines.append("  },")
    lines.append("];")
    lines.append("")

    # 집계 상수
    total_cost = sum(r.get("actual_cost_usd", 0) or 0 for r in ok)
    total_lat = sum(r.get("latency_s", 0) or 0 for r in ok)
    total_out = sum((r.get("usage") or {}).get("output_tokens", 0) or 0 for r in ok)
    total_in = sum((r.get("usage") or {}).get("input_tokens", 0) or 0 for r in ok)
    lines += [
        "export const STATS = {",
        f"  count: {len(ok)},",
        f"  totalCostUsd: {total_cost:.4f},",
        f"  avgLatencyS: {total_lat/len(ok):.2f},",
        f"  totalOutputTokens: {total_out},",
        f"  totalInputTokens: {total_in},",
        "};",
        "",
    ]

    DST.parent.mkdir(parents=True, exist_ok=True)
    DST.write_text("\n".join(lines), encoding="utf-8")
    print(f"✓ {DST} ({len(ok)} items)")


if __name__ == "__main__":
    main()
