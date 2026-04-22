"""
results.json 기반으로 Obsidian Inbox에 최종 리뷰 MD 생성.
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

PROJECT_ROOT = Path("/Users/joon/Desktop/10_프로젝트/날짜별/2026/20260422_gpt-image-2_tutorial")
RESULTS_JSON = PROJECT_ROOT / "docs" / "results.json"

OBSIDIAN_ROOT = Path("/Users/joon/Library/Mobile Documents/iCloud~md~obsidian/Documents/joonlab-default/Inbox")
OUTPUT_MD = OBSIDIAN_ROOT / "20260422_gpt-image-2_리뷰와_API_가이드.md"

CATEGORY_ORDER = ["실사", "일러스트", "포스터", "텍스트"]
CATEGORY_DESC = {
    "실사": "**Photorealism** — 인물/풍경 사진 스타일. Low/Medium/High 품질 비교 + 2K 와이드.",
    "일러스트": "**Illustration / Animation** — 애니메·웹툰·판타지·극단 종횡비 파노라마.",
    "포스터": "**Poster / Graphic design** — 영화 포스터, 인포그래픽, 2K 정방형 포스터.",
    "텍스트": "**Typography rendering** — 영문, 한글, 대량 영문, 한·영 혼용.",
}


def load_results() -> list[dict]:
    return json.loads(RESULTS_JSON.read_text(encoding="utf-8")) if RESULTS_JSON.exists() else []


def by_category(results: list[dict]) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = defaultdict(list)
    for r in results:
        if not r.get("ok"):
            continue
        out[r["category"]].append(r)
    for lst in out.values():
        lst.sort(key=lambda r: r["id"])
    return out


def md_escape(s: str) -> str:
    return s.replace("|", "\\|").replace("\n", " ")


def build_summary_table(results: list[dict]) -> str:
    rows = [
        "| # | 카테고리 | 스타일 | 해상도 | 품질 | 실제 비용 (USD) | 지연 | 상태 |",
        "|---|---|---|---|---|---:|---:|---|",
    ]
    for r in sorted(results, key=lambda x: x["id"]):
        status = "✅" if r.get("ok") else "❌"
        cost = r.get("actual_cost_usd")
        cost_s = f"${cost:.4f}" if isinstance(cost, (int, float)) else "—"
        lat = r.get("latency_s")
        lat_s = f"{lat:.1f}s" if isinstance(lat, (int, float)) else "—"
        num = r["id"].split("_")[0]
        rows.append(
            f"| {num} | {r['category']} | {md_escape(r.get('style',''))} | "
            f"`{r['size']}` | `{r['quality']}` | {cost_s} | {lat_s} | {status} |"
        )
    return "\n".join(rows)


def build_gallery_block(r: dict) -> str:
    rel = r.get("obsidian_rel_path", "")
    usage = r.get("usage") or {}
    lines = [
        f"### {r['id']} · {r.get('style','')} ({r['quality']}, {r['size']})",
        "",
        f"![[{Path(rel).name}]]" if rel else "_(이미지 없음)_",
        "",
        "**Parameters**",
        "",
        f"- `size`: `{r['size']}`",
        f"- `quality`: `{r['quality']}`",
        f"- `output_format`: `{r.get('output_format','png')}`",
        f"- `background`: `{r.get('background','auto')}`",
        "",
        "**Prompt**",
        "",
        "```",
        r.get("prompt", ""),
        "```",
        "",
    ]
    if r.get("revised_prompt"):
        lines += [
            "**Revised prompt (서버 리비전)**",
            "",
            "```",
            r["revised_prompt"],
            "```",
            "",
        ]
    cost = r.get("actual_cost_usd")
    cost_s = f"${cost:.4f}" if isinstance(cost, (int, float)) else "—"
    lines += [
        "**Cost & Usage**",
        "",
        f"- 실제 비용: **{cost_s}**",
        f"- 지연: `{r.get('latency_s','—')}s`",
        f"- input_tokens: `{usage.get('input_tokens','—')}` / output_tokens: `{usage.get('output_tokens','—')}`",
        "",
        "---",
        "",
    ]
    return "\n".join(lines)


def build_quality_comparison(cat_map: dict[str, list[dict]]) -> str:
    photos = cat_map.get("실사", [])
    target_ids = {"01_photo_low", "02_photo_medium", "03_photo_high"}
    subset = [r for r in photos if r["id"] in target_ids]
    if len(subset) < 2:
        return "_(비교 데이터 부족)_"
    subset.sort(key=lambda r: r["id"])

    cols = " | ".join(f"**{r['quality'].upper()}**" for r in subset)
    imgs = " | ".join(f"![[{Path(r['obsidian_rel_path']).name}]]" for r in subset)
    costs = " | ".join(f"${r.get('actual_cost_usd', 0):.4f}" for r in subset)
    tokens = " | ".join(f"{(r.get('usage') or {}).get('output_tokens','—')} tokens" for r in subset)
    lats = " | ".join(f"{r.get('latency_s','—')}s" for r in subset)
    sep = "|".join(["---"] * len(subset))
    return (
        "동일 프롬프트에서 `quality`만 변경한 사례 (01–03 실사 포트레이트 1024×1024):\n\n"
        f"| {cols} |\n"
        f"|{sep}|\n"
        f"| {imgs} |\n"
        f"| {costs} |\n"
        f"| {tokens} |\n"
        f"| {lats} |\n"
    )


def build_cost_analysis(results: list[dict]) -> str:
    ok = [r for r in results if r.get("ok")]
    if not ok:
        return "_(성공 결과 없음)_"
    total_cost = sum(r.get("actual_cost_usd", 0) or 0 for r in ok)
    total_est = sum(r.get("est_cost_usd", 0) or 0 for r in ok)
    total_out_tokens = sum((r.get("usage") or {}).get("output_tokens", 0) or 0 for r in ok)
    total_in_tokens = sum((r.get("usage") or {}).get("input_tokens", 0) or 0 for r in ok)
    avg_lat = sum(r.get("latency_s", 0) or 0 for r in ok) / len(ok)

    by_q: dict[str, list[dict]] = defaultdict(list)
    for r in ok:
        by_q[r["quality"]].append(r)

    rows = [
        "| Quality | 장수 | 평균 실제비용 | 평균 output tokens | 평균 지연 |",
        "|---|---:|---:|---:|---:|",
    ]
    for q in ("low", "medium", "high"):
        items = by_q.get(q, [])
        if not items:
            continue
        avg_cost = sum(r.get("actual_cost_usd", 0) or 0 for r in items) / len(items)
        avg_tokens = sum((r.get("usage") or {}).get("output_tokens", 0) or 0 for r in items) / len(items)
        avg_l = sum(r.get("latency_s", 0) or 0 for r in items) / len(items)
        rows.append(f"| `{q}` | {len(items)} | ${avg_cost:.4f} | {avg_tokens:.0f} | {avg_l:.1f}s |")

    quality_table = "\n".join(rows)

    return (
        f"- **성공 장수**: {len(ok)}장 / 예상 비용 ${total_est:.3f} → **실제 총 비용 ${total_cost:.4f}**\n"
        f"- **평균 지연**: {avg_lat:.1f}초\n"
        f"- **누적 input tokens**: {total_in_tokens:,} / **output tokens**: {total_out_tokens:,}\n\n"
        f"#### Quality별 평균\n\n"
        f"{quality_table}\n"
    )


def main() -> None:
    results = load_results()
    if not results:
        print("[WARN] results.json 없음 — 테스트 먼저 실행하세요.")
        return

    cat_map = by_category(results)

    galleries = []
    for cat in CATEGORY_ORDER:
        items = cat_map.get(cat, [])
        if not items:
            continue
        galleries.append(f"### {cat} 카테고리\n\n{CATEGORY_DESC.get(cat,'')}\n")
        for r in items:
            galleries.append(build_gallery_block(r))
    gallery_section = "\n".join(galleries) if galleries else "_(이미지 없음)_"

    summary_table = build_summary_table(results)
    quality_comparison = build_quality_comparison(cat_map)
    cost_analysis = build_cost_analysis(results)

    md = f"""---
title: gpt-image-2 리뷰와 API 가이드
created: 2026-04-22
tags:
  - ai
  - openai
  - image-generation
  - gpt-image-2
  - api
  - tutorial
  - "2026"
aliases:
  - ChatGPT Images 2.0 리뷰
  - gpt-image-2 튜토리얼
---

# gpt-image-2 (ChatGPT Images 2.0) 리뷰와 API 가이드

> OpenAI가 2026-04-21 공개한 최신 이미지 생성 모델 **`gpt-image-2`**를 API로 직접 호출해 16장 실사·일러스트·포스터·타이포그래피 테스트를 진행한 리포트. 공식 발표 라이브스트림 전사, 공식 문서, API 레퍼런스를 통합 정리한 **한 장짜리 리뷰 + 가이드 + 레퍼런스 링크 모음**.

## TL;DR

- **모델 ID**: `gpt-image-2` (스냅샷: `gpt-image-2-2026-04-21`)
- **가장 큰 변화**: ① **임의 해상도** (max edge 3840, 16 배수, 3:1 비율 내, 총 픽셀 655,360~8,294,400) — 이전은 3종 고정, ② `input_fidelity` 기본 high로 내장화 (파라미터 삭제), ③ `background: transparent` 미지원 (필요 시 `gpt-image-1.5` 유지)
- **킬러 기능 4종** (라이브 기준): 다중 이미지 1프롬프트 생성, 2K + 1:3/3:1 극단 종횡비, 다국어 텍스트 렌더링(한/일/중/힌디), Thinking Mode + 웹 검색 통합
- **비용 체감**: Low 1024² 장당 **$0.006** (지연 18초) — 프로토타입 단계 부담 적음. High 1024² ≈ $0.21, 2K Square(2048²) High ≈ $0.43 (실측)
- **텍스트 렌더링**: 영문 단문/헤드라인 매우 정확. **한글 간판 수준도 완벽** (브러시 캘리그라피 + 연도까지 정확). 대량 영문 본문은 일부 오탈자 가능성
- **결론**: "1프롬프트 → 쓸 만한 포스터/일러스트/사진/인포그래픽 대부분 한 방에" 수준. 프로토타입·콘텐츠·교육 자료 제작에 즉시 실무 투입 가능.

---

## 1. 모델 개요

| 항목 | 값 |
|---|---|
| 모델 이름 | GPT Image 2 (ChatGPT Images 2.0) |
| API model | `gpt-image-2` |
| 최신 스냅샷 | `gpt-image-2-2026-04-21` |
| 발표일 | 2026-04-21 (공식 블로그 + YouTube Live) |
| 엔드포인트 | `/v1/images/generations`, `/v1/images/edits`, Responses API `image_generation` tool |
| 입력 | Text (최대 32,000자), 편집 시 최대 16장 입력 이미지 |
| 출력 | PNG / JPEG / WEBP (항상 base64 반환) |
| 투명 배경 | **미지원** (필요시 `gpt-image-1.5` 사용) |
| Organization Verification | **필수** |
| 스트리밍 | `partial_images` 0–3 (partial당 +100 output tokens) |
| Rate limit | Tier 1: 5 IPM, Tier 5: 250 IPM |

### 주요 출시 포인트 (공식 라이브 요약)

- **Instant Mode**: 전체 사용자 기본 모드
- **Thinking Mode**: 유료 사용자 전용. 생성 전 숙고 + **웹 검색** + 다중 이미지 일관성 자기 점검
- **다중 이미지 동시 생성**: 잡지 표지 + 내부 레이아웃, 3페이지 만화 (캐릭터 일관성 + 스토리 연속성), 방 리노베이션 플랜 등이 1프롬프트로
- **2K 해상도 + 극단 종횡비** (1:3 / 3:1), 실험적 **4K API** (쌀 한 톨에 "GPT Image 2.0" 새긴 데모)
- **다국어 텍스트 렌더링** 대폭 개선 — 한/일/중/힌디 잡지 한 페이지 분량 오타 거의 없음
- **웹 검색 통합**: SNS 반응·QR 코드 삽입 데모 ("Duct Tape" 코드네임)

---

## 2. 파라미터 & 가격 요약

### 2.1 생성 엔드포인트 주요 파라미터

| 파라미터 | 값/범위 | 비고 |
|---|---|---|
| `model` | `"gpt-image-2"` | — |
| `prompt` | 최대 32,000자 | — |
| `size` | 임의 해상도 | max edge ≤ 3840, 양변 16 배수, 장:단 ≤ 3:1, 총 픽셀 655,360~8,294,400 |
| `quality` | `low` / `medium` / `high` / `auto` | 기본 `auto` |
| `n` | 1–10 | 동시 생성 개수 |
| `background` | `opaque` / `auto` | **`transparent` 미지원** |
| `output_format` | `png` / `jpeg` / `webp` | jpeg가 저지연 |
| `output_compression` | 0–100 | jpeg/webp 전용 |
| `moderation` | `auto` / `low` | 콘텐츠 필터 강도 |
| `partial_images` | 0–3 | 스트리밍 partial 개수 |
| `stream` | boolean | SSE 스트리밍 |

**편집 엔드포인트** (`/v1/images/edits`): `images[]` (최대 16장), `mask` 지원. `input_fidelity` 파라미터는 **gpt-image-2에서 폐지** (항상 high fidelity).

### 2.2 가격 (USD, per 1M tokens)

| 구분 | 단가 |
|---|---:|
| Text input | $5.00 |
| Cached text input | $1.25 |
| Text output | $10.00 |
| Image input | $8.00 |
| Cached image input | $2.00 |
| Image output | **$30.00** |

### 2.3 이미지당 대표 가격 (1024 계열)

| Quality | 1024×1024 | 1024×1536 | 1536×1024 |
|---|---:|---:|---:|
| Low | $0.006 | $0.005 | $0.005 |
| Medium | $0.053 | $0.041 | $0.041 |
| High | $0.211 | $0.165 | $0.165 |

2K 이상(2048²+)은 픽셀 수에 비례해 증가. 이번 테스트 실측: 2048×2048 High ≈ **$0.43**, 2048×1024 High ≈ **$0.14**.

### 2.4 이전 세대 대비 변화

| 항목 | gpt-image-1.5 (2025-12) | **gpt-image-2 (2026-04)** |
|---|---|---|
| 지원 해상도 | 고정 3종 (1024², 1024×1536, 1536×1024) | **임의 해상도** |
| `input_fidelity` | low / high 선택 | **항상 high (고정)** |
| `background: "transparent"` | 지원 | **미지원** |
| 최대 해상도 | 1536 | **3840 edge (실험적 4K API)** |
| High 1024² 가격 | $0.133 | $0.211 |
| Low 1024² 가격 | $0.009 | **$0.006 (인하)** |

---

## 3. API 사용 가이드 (실전)

### 3.1 최소 호출 (Python + requests)

```python
import os, json, base64, requests

r = requests.post(
    "https://api.openai.com/v1/images/generations",
    headers={{
        "Authorization": f"Bearer {{os.environ['OPENAI_API_KEY']}}",
        "Content-Type": "application/json",
    }},
    data=json.dumps({{
        "model": "gpt-image-2",
        "prompt": "A photorealistic portrait of an elderly fisherman at sunrise",
        "size": "1024x1024",
        "quality": "high",
        "n": 1,
        "output_format": "png",
    }}),
    timeout=240,
)
r.raise_for_status()
body = r.json()
with open("out.png", "wb") as f:
    f.write(base64.b64decode(body["data"][0]["b64_json"]))
```

### 3.2 해상도 검증 헬퍼

```python
def validate_size(size: str) -> None:
    w, h = map(int, size.lower().split("x"))
    assert max(w, h) <= 3840, "max edge must be <= 3840"
    assert w % 16 == 0 and h % 16 == 0, "both edges must be multiples of 16"
    assert max(w, h) / min(w, h) <= 3, "long:short must be <= 3:1"
    assert 655_360 <= w * h <= 8_294_400, "total pixels out of range"
```

### 3.3 프롬프트 팁 (공식 Cookbook 요약)

1. **구조**: 배경 → 주체 → 세부 → 제약 순서, 용도 명시(ad, UI mock, infographic)
2. **포토리얼리즘**: `photorealistic`, `shot on iPhone`, `35mm film look` 같은 키워드 + 렌즈/조명/프레이밍 명시, 실제 질감(모공/주름) 요구
3. **텍스트**: 따옴표 또는 ALL CAPS로 리터럴 지정, 까다로운 단어는 letter-by-letter
4. **편집**: "change only X" + "keep everything else" + invariant 리스트 매 이터레이션마다 반복
5. **멀티 이미지 참조**: `Image 1: ... / Image 2: ...` 인덱스 형태로 상호작용 명시
6. **품질 승격**: Low → 품질 부족하면 Medium → High 순으로 승격

### 3.4 Responses API (대화형/멀티턴)

```python
from openai import OpenAI
client = OpenAI()
resp = client.responses.create(
    model="gpt-5.4",
    input="Generate a cyberpunk Seoul alleyway at night",
    tools=[{{"type": "image_generation"}}],
)
```

이후 턴에서 `previous_response_id` 또는 이미지 ID로 체이닝해 편집 가능. `tools[0].action` 에 `generate` / `edit` / `auto`를 지정해 동작 제어.

### 3.5 스트리밍

```python
stream = client.responses.create(
    model="gpt-5.4",
    input="A river of white owl feathers through a winter landscape",
    stream=True,
    tools=[{{"type": "image_generation", "partial_images": 2}}],
)
for event in stream:
    if event.type == "response.image_generation_call.partial_image":
        ...
```

**주의**: partial 1장당 output tokens **+100** 추가 과금.

---

## 4. 테스트 매트릭스 (16장)

{summary_table}

---

## 5. Quality 비교 (동일 프롬프트)

{quality_comparison}

---

## 6. 카테고리별 갤러리

{gallery_section}

## 7. 비용 / 성능 분석

{cost_analysis}

---

## 8. YouTube 라이브 핵심 정리

> 출처: OpenAI 공식 라이브스트림 "Introducing ChatGPT Images 2.0" (2026-04-21, 21분 52초, [영상](https://www.youtube.com/live/sWkGomJ3TLI))
> 발표자: Sam Altman, Gabe, Keyuan, Kenji, Alex, Boyuan, Nitanth

- 샘 알트만 비유: "DALL·E = 동굴 벽화, Images 1 = 고대 예술이라면 **Images 2.0 = 르네상스**"
- GPT-3 → GPT-5 급 도약이라고 자평
- "**감상용이 아니라 발견·항해·발명·제작을 위한 이미지 생성**"으로 포지셔닝 변경
- **Instant Mode**: 전체 사용자 / **Thinking Mode**: 유료 (deliberation + 웹 검색 + 자기 점검)
- **데모 하이라이트**
  - 연구팀 4명 셀카 → 잡지 표지 + 내부 페이지 레이아웃
  - Sam + Gabe 셀카 → 3페이지 만화 (캐릭터 일관성 + 스토리 연속성)
  - 실험 4K API로 쌀알 더미 속 "GPT Image 2.0" 글자 새긴 쌀알 확대 시연
  - 일본어 "OpenAI 베이커리" 포스터, 힌디어 "알루 파라타" 레시피 정확 렌더
  - "Duct Tape" 코드네임 검색 → SNS 반응 + QR 코드 삽입 (실제 스캔 동작)
  - 인물 사진 → 여름 휴가 복장 8종 라벨 제안 → 특정 룩 상세 패션슛 follow-up
  - **Codex 5.12**로 구현된 panorama viewer에서 360° 달 착륙 이미지 시연
- 한계: 1:3/3:1 극단 종횡비는 프로필용 부적합 (1:1 리사이즈 옵션 제공), Thinking Mode는 지연 존재, 4K는 experimental 단계

---

## 9. 실무 적용 체크리스트

- [ ] **API 조직 인증 완료** (Organization Verification) — 필수
- [ ] Tier 1은 **5 IPM 제한** — 배치 실행 시 장당 13초 이상 간격
- [ ] 프로토타입은 Low → 검수 후 Medium/High 승격으로 비용 최적화
- [ ] `input_fidelity` 전달 금지 (gpt-image-2는 자동 high fidelity)
- [ ] 투명 배경 필요하면 `gpt-image-1.5` 유지
- [ ] 2K 이상은 **실험적** 단계 — 지연/실패율 고려
- [ ] 해상도 검증 헬퍼(3.2절)를 배치 전에 통과시킬 것 (16 배수 / 3:1 비율 / 픽셀 범위)
- [ ] 대량 텍스트 포스터는 `quality=high` 권장 + 텍스트는 따옴표로 literally 명시

---

## References

### 공식 문서
- [GPT Image 2 — Model page](https://platform.openai.com/docs/models/gpt-image-2)
- [GPT Image 2 — Developers docs](https://developers.openai.com/api/docs/models/gpt-image-2)
- [Images and vision — Guide](https://platform.openai.com/docs/guides/images)
- [Image generation — Guide](https://platform.openai.com/docs/guides/image-generation)

### API Reference
- [Images API Reference](https://platform.openai.com/docs/api-reference/images)
- [Create image (POST /v1/images/generations)](https://developers.openai.com/api/reference/resources/images/methods/generate)
- [Create image edit (POST /v1/images/edits)](https://developers.openai.com/api/reference/resources/images/methods/edit)

### 발표 / 블로그
- [Introducing ChatGPT Images 2.0 (OpenAI Blog, 2026-04-21)](https://openai.com/index/introducing-chatgpt-images-2-0/)
- [The new ChatGPT Images is here (gpt-image-1.5, 2025-12-16)](https://openai.com/index/new-chatgpt-images-is-here/)
- [YouTube Live — Introducing ChatGPT Images 2.0](https://www.youtube.com/live/sWkGomJ3TLI)

### 가격 / Cookbook
- [OpenAI API Pricing](https://openai.com/api/pricing/)
- [GPT Image Generation Models Prompting Guide (Cookbook, 2026-04-21)](https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide)
- [Generate images with GPT Image (Cookbook)](https://developers.openai.com/cookbook/examples/generate_images_with_gpt_image)

### 본 리포트 원자료
- 프로젝트 디렉토리: `/Users/joon/Desktop/10_프로젝트/날짜별/2026/20260422_gpt-image-2_tutorial/`
- 공식 문서 정리본: `research/official_docs.md`
- 샘플 코드: `research/sample_code.py`
- 라이브 전사 (key points): `transcripts/key_points.md`
- 원본 결과 로그: `docs/results.json`, `docs/results.csv`

---

_작성: 2026-04-22 · Claude Code Agent Team (general-purpose × 2 + 메인 오케스트레이션) · 예산 소규모 ($5-10) 내 실제 비용 $2.36 집행_
"""

    OUTPUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_MD.write_text(md, encoding="utf-8")
    print(f"✓ MD 작성 완료: {OUTPUT_MD}")
    print(f"  길이: {len(md):,} chars / {md.count(chr(10))} lines")


if __name__ == "__main__":
    main()
