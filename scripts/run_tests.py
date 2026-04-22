"""
gpt-image-2 배치 테스트 실행기
================================

`test_matrix.py`에 정의된 테스트를 순차 실행하고 결과를 로깅한다.

출력:
- `images/<id>.<ext>`         — 원본 저장
- `<obsidian-assets>/<id>.<ext>` — Obsidian 임베딩용 복사
- `results.csv`               — prompt/params/usage/cost/status/latency 로그
- `results.json`              — 상세 JSON 로그

사용법:
    python3 run_tests.py --ids 01_photo_low                    # 1건만 실행
    python3 run_tests.py                                        # 전체 실행
    python3 run_tests.py --skip-existing                        # 이미 있는 이미지 스킵
"""
from __future__ import annotations

import argparse
import base64
import csv
import json
import os
import shutil
import sys
import time
from datetime import datetime
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).parent))
from test_matrix import ALL_TESTS, TestCase  # noqa: E402

# -----------------------------------------------------------------------------

PROJECT_ROOT = Path("/Users/joon/Desktop/10_프로젝트/날짜별/2026/20260422_gpt-image-2_tutorial")
IMAGES_DIR = PROJECT_ROOT / "images"
OBSIDIAN_ASSETS = Path(
    "/Users/joon/Library/Mobile Documents/iCloud~md~obsidian/Documents/joonlab-default/Inbox/assets/gpt-image-2"
)
LOGS_DIR = PROJECT_ROOT / "docs"
CSV_PATH = LOGS_DIR / "results.csv"
JSON_PATH = LOGS_DIR / "results.json"

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    print("[FATAL] OPENAI_API_KEY 환경변수가 없습니다.", file=sys.stderr)
    sys.exit(1)

BASE_URL = "https://api.openai.com/v1"
MODEL_ID = "gpt-image-2"

# 공식 가격 (per 1M tokens)
PRICE_TEXT_INPUT_PER_M = 5.0
PRICE_IMAGE_INPUT_PER_M = 8.0
PRICE_IMAGE_OUTPUT_PER_M = 30.0

# Rate limit 안전 간격(초). Tier 1 기준 5 IPM = 12초/장. 여유있게 13초.
INTER_REQUEST_SLEEP = 13

# -----------------------------------------------------------------------------


def call_gpt_image_2(test: TestCase) -> dict:
    """단일 테스트 케이스를 실행. 반환값은 응답 JSON + meta."""
    payload = {
        "model": MODEL_ID,
        "prompt": test["prompt"],
        "size": test["size"],
        "quality": test["quality"],
        "n": 1,
        "output_format": "png",
        "background": "auto",
        "moderation": "auto",
    }
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }

    t0 = time.time()
    resp = requests.post(
        f"{BASE_URL}/images/generations",
        headers=headers,
        data=json.dumps(payload),
        timeout=240,
    )
    dt = time.time() - t0

    if resp.status_code != 200:
        return {
            "ok": False,
            "status_code": resp.status_code,
            "error_body": resp.text[:2000],
            "latency_s": dt,
        }
    body = resp.json()
    return {"ok": True, "status_code": 200, "body": body, "latency_s": dt}


def compute_cost_usd(usage: dict) -> float:
    """usage dict에서 실제 비용 계산 (USD)."""
    itd = usage.get("input_tokens_details", {}) or {}
    otd = usage.get("output_tokens_details", {}) or {}
    text_in = itd.get("text_tokens", 0) or 0
    image_in = itd.get("image_tokens", 0) or 0
    image_out = otd.get("image_tokens", 0) or usage.get("output_tokens", 0) or 0

    cost = (
        (text_in / 1_000_000) * PRICE_TEXT_INPUT_PER_M
        + (image_in / 1_000_000) * PRICE_IMAGE_INPUT_PER_M
        + (image_out / 1_000_000) * PRICE_IMAGE_OUTPUT_PER_M
    )
    return round(cost, 4)


def save_image(b64_png: str, test_id: str) -> tuple[Path, Path]:
    """원본 경로와 Obsidian 복사본 경로를 반환."""
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    OBSIDIAN_ASSETS.mkdir(parents=True, exist_ok=True)
    src = IMAGES_DIR / f"{test_id}.png"
    src.write_bytes(base64.b64decode(b64_png))
    dst = OBSIDIAN_ASSETS / f"{test_id}.png"
    shutil.copyfile(src, dst)
    return src, dst


# -----------------------------------------------------------------------------


def run(selected_ids: list[str] | None, skip_existing: bool) -> None:
    LOGS_DIR.mkdir(parents=True, exist_ok=True)

    tests = ALL_TESTS if not selected_ids else [t for t in ALL_TESTS if t["id"] in selected_ids]
    if not tests:
        print("[WARN] 해당 id 테스트 없음.", file=sys.stderr)
        return

    est_total = sum(t["est_cost_usd"] for t in tests)
    print(f"실행할 테스트: {len(tests)}장, 예상 비용: ${est_total:.3f}")
    print(f"Model: {MODEL_ID}")
    print(f"이미지 저장: {IMAGES_DIR}")
    print(f"Obsidian assets: {OBSIDIAN_ASSETS}")
    print()

    all_results: list[dict] = []
    if JSON_PATH.exists():
        try:
            all_results = json.loads(JSON_PATH.read_text(encoding="utf-8"))
        except Exception:
            all_results = []

    for i, test in enumerate(tests, 1):
        tid = test["id"]
        if skip_existing and (IMAGES_DIR / f"{tid}.png").exists():
            print(f"[{i}/{len(tests)}] {tid} — skip (이미 존재)")
            continue

        print(f"[{i}/{len(tests)}] {tid} ({test['quality']}, {test['size']}) 호출 중...")
        res = call_gpt_image_2(test)
        ts = datetime.now().isoformat(timespec="seconds")

        if not res["ok"]:
            print(f"  ✗ FAILED ({res['status_code']}): {res.get('error_body', '')[:200]}")
            all_results.append(
                {
                    "id": tid,
                    "timestamp": ts,
                    "ok": False,
                    "status_code": res["status_code"],
                    "error": res.get("error_body", "")[:2000],
                    "latency_s": res["latency_s"],
                    "category": test["category"],
                    "style": test["style"],
                    "prompt": test["prompt"],
                    "size": test["size"],
                    "quality": test["quality"],
                    "est_cost_usd": test["est_cost_usd"],
                }
            )
            JSON_PATH.write_text(json.dumps(all_results, ensure_ascii=False, indent=2), encoding="utf-8")
            time.sleep(5)
            continue

        body = res["body"]
        item = body["data"][0]
        usage = body.get("usage", {})
        revised_prompt = item.get("revised_prompt", "")

        src, dst = save_image(item["b64_json"], tid)
        actual_cost = compute_cost_usd(usage)
        print(
            f"  ✓ OK ({res['latency_s']:.1f}s) "
            f"out_tokens={usage.get('output_tokens', 0)} "
            f"cost=${actual_cost:.4f} "
            f"→ {src.name}"
        )

        all_results.append(
            {
                "id": tid,
                "timestamp": ts,
                "ok": True,
                "status_code": 200,
                "latency_s": round(res["latency_s"], 2),
                "category": test["category"],
                "style": test["style"],
                "prompt": test["prompt"],
                "revised_prompt": revised_prompt,
                "size": test["size"],
                "quality": test["quality"],
                "output_format": body.get("output_format", "png"),
                "background": body.get("background"),
                "usage": usage,
                "actual_cost_usd": actual_cost,
                "est_cost_usd": test["est_cost_usd"],
                "image_path": str(src.relative_to(PROJECT_ROOT)),
                "obsidian_rel_path": f"assets/gpt-image-2/{tid}.png",
            }
        )
        JSON_PATH.write_text(json.dumps(all_results, ensure_ascii=False, indent=2), encoding="utf-8")

        if i < len(tests):
            time.sleep(INTER_REQUEST_SLEEP)

    write_csv(all_results)
    summarize(all_results)


def write_csv(results: list[dict]) -> None:
    cols = [
        "id", "timestamp", "ok", "category", "style",
        "size", "quality", "latency_s",
        "input_tokens", "output_tokens", "total_tokens",
        "actual_cost_usd", "est_cost_usd",
        "image_path", "obsidian_rel_path", "revised_prompt",
    ]
    with open(CSV_PATH, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in results:
            usage = r.get("usage", {}) or {}
            w.writerow(
                {
                    "id": r.get("id"),
                    "timestamp": r.get("timestamp"),
                    "ok": r.get("ok"),
                    "category": r.get("category"),
                    "style": r.get("style"),
                    "size": r.get("size"),
                    "quality": r.get("quality"),
                    "latency_s": r.get("latency_s"),
                    "input_tokens": usage.get("input_tokens"),
                    "output_tokens": usage.get("output_tokens"),
                    "total_tokens": usage.get("total_tokens"),
                    "actual_cost_usd": r.get("actual_cost_usd"),
                    "est_cost_usd": r.get("est_cost_usd"),
                    "image_path": r.get("image_path"),
                    "obsidian_rel_path": r.get("obsidian_rel_path"),
                    "revised_prompt": (r.get("revised_prompt") or "")[:500],
                }
            )
    print(f"\nCSV 저장: {CSV_PATH}")


def summarize(results: list[dict]) -> None:
    ok = [r for r in results if r.get("ok")]
    fail = [r for r in results if not r.get("ok")]
    total_cost = sum(r.get("actual_cost_usd", 0) or 0 for r in ok)
    print(f"\n===== 요약 =====")
    print(f"성공: {len(ok)}장 / 실패: {len(fail)}장")
    print(f"실제 누적 비용: ${total_cost:.4f}")


# -----------------------------------------------------------------------------

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", nargs="*", help="특정 test id만 실행")
    ap.add_argument("--skip-existing", action="store_true")
    args = ap.parse_args()
    run(args.ids, args.skip_existing)
