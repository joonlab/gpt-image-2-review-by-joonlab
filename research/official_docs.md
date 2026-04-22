# GPT Image 2 — 공식 문서 정리

조사 일자: 2026-04-22
조사 방법: cmux browser (공식 OpenAI 문서 및 developers.openai.com, openai.com 블로그)

---

## 1. 모델 개요

- **모델 공식 이름**: GPT Image 2
- **API 모델 ID**: `gpt-image-2`
- **가장 최근 스냅샷**: `gpt-image-2-2026-04-21`
- **공식 발표일**: 2026년 4월 21일 (블로그: "Introducing ChatGPT Images 2.0")
- **포지셔닝**: OpenAI의 state-of-the-art 이미지 생성 모델. 이전 세대(gpt-image-1, gpt-image-1-mini, gpt-image-1.5) 대비 품질 향상 및 해상도 유연성 대폭 확대.
- **API Organization Verification** 필요 (gpt-image-1 시리즈와 동일 정책).

### 모달리티
| 타입 | 지원 |
|---|---|
| Text | Input only |
| Image | Input & Output |
| Audio / Video | Not supported |

### 비지원 기능 (GPT Image 2 한정)
- Function calling
- Structured outputs
- Fine-tuning
- Distillation
- Predicted outputs
- (주의) 모델 카드에는 "Streaming: Not supported"로 적혀 있으나, Image Generation 가이드와 API 레퍼런스에서는 `partial_images` 파라미터를 통한 스트리밍이 지원됨 → **이미지 생성 전용 스트리밍은 지원**. 텍스트/토큰 레벨 스트리밍은 미지원.

---

## 2. 지원 엔드포인트

| 엔드포인트 | 경로 | 비고 |
|---|---|---|
| Image generation | `POST /v1/images/generations` | 텍스트 프롬프트 → 이미지 |
| Image edit | `POST /v1/images/edits` | 입력 이미지 + 프롬프트 → 편집 이미지 (최대 16장 입력) |
| Responses API | `POST /v1/responses` (with `tools=[{"type":"image_generation"}]`) | 대화형 멀티턴 이미지 생성/편집 |

**Image variations** (`/v1/images/variations`) 는 GPT Image 계열에서는 미지원 (DALL·E 2만 지원).

---

## 3. 파라미터 (생성 엔드포인트)

`POST /v1/images/generations` 요청 바디:

| 파라미터 | 타입 / 값 | 설명 |
|---|---|---|
| `model` | string | `"gpt-image-2"` |
| `prompt` | string | GPT Image 계열: 최대 **32,000자** |
| `size` | string | 아래 "해상도" 섹션 참조. 기본값 `"auto"`. |
| `quality` | `"low"` / `"medium"` / `"high"` / `"auto"` | 기본값 `"auto"` |
| `n` | 1–10 | 생성할 이미지 개수 |
| `background` | `"transparent"` / `"opaque"` / `"auto"` | **gpt-image-2는 `"transparent"` 미지원**. `opaque` 또는 `auto`만 사용. |
| `output_format` | `"png"` / `"jpeg"` / `"webp"` | 기본 `png`. jpeg가 지연 시간이 더 짧음. |
| `output_compression` | 0–100 | jpeg/webp에서만 적용. |
| `moderation` | `"auto"` / `"low"` | 콘텐츠 필터 강도. |
| `partial_images` | 0–3 | 스트리밍 시 중간 이미지 개수. |
| `stream` | boolean | `true`면 스트리밍. |
| `response_format` | — | **GPT Image 계열은 항상 base64 반환 (이 파라미터 지원 안 함)**. |
| `style` | `"vivid"` / `"natural"` | **DALL·E 3 전용** — GPT Image 계열 미지원. |
| `user` | string | End-user 식별자(남용 방지 용). |

### 편집 엔드포인트 추가 파라미터 (`/v1/images/edits`)
- `images` (array): 최대 16장의 입력 이미지 (file_id 또는 image_url).
- `mask`: 편집 영역 지정용 마스크 (alpha channel 필수).
- `input_fidelity`: **gpt-image-2에서는 비활성** — 모델이 입력 이미지를 항상 high fidelity로 처리하므로 이 파라미터를 전달할 수 없음.

---

## 4. 해상도 (size)

### gpt-image-2의 size 제약조건 (이전 세대 대비 대폭 유연화)
- **Maximum edge ≤ 3840px**
- **두 변 모두 16의 배수**
- **장변:단변 비율 ≤ 3:1**
- **총 픽셀 수**: 최소 **655,360** ~ 최대 **8,294,400**
- 2,560×1,440 (3,686,400 pixel, "2K")를 초과하면 **실험적(experimental)** 으로 간주.

### 인기 프리셋
| 레이블 | 해상도 | 비고 |
|---|---|---|
| Square | 1024×1024 | 범용 기본값 |
| HD Portrait | 1024×1536 | |
| HD Landscape | 1536×1024 | |
| 2K Square | 2048×2048 | |
| 2K Landscape | 2048×1152 | |
| 2K / QHD | 2560×1440 | 권장 상한 |
| 4K Landscape | 3840×2160 | 실험적 (max-edge를 "< 3840"로 엄격 해석 시 3824×2144로 라운드다운) |
| 4K Portrait | 2160×3840 | |
| `auto` | — | 모델이 결정 |

비교: gpt-image-1.5 / 1 / 1-mini는 `1024×1024`, `1024×1536`, `1536×1024`, `auto` 만 지원.

---

## 5. 가격 (Pricing)

### 5.1 토큰 단가 (공식 Pricing 페이지)

GPT-image-2 (per 1M tokens):

| 구분 | 가격 |
|---|---|
| Image input | $8.00 |
| Cached image input | $2.00 |
| Image output | $30.00 |
| Text input | $5.00 |
| Cached text input | $1.25 |
| Text output | $10.00 |

### 5.2 해상도/품질별 이미지당 가격 (1024 계열 기준)

| 품질 | 1024×1024 | 1024×1536 | 1536×1024 |
|---|---:|---:|---:|
| Low | $0.006 | $0.005 | $0.005 |
| Medium | $0.053 | $0.041 | $0.041 |
| High | $0.211 | $0.165 | $0.165 |

참고: gpt-image-2는 수천 가지 해상도를 지원하므로 위 표는 이전 세대와 비교 목적의 대표값. 큰 비정방형 해상도가 작은 정방형보다 더 적은 output token을 사용하는 경우도 있음.

### 5.3 스트리밍 추가 비용
- `partial_images` 를 사용해 스트리밍할 경우 각 partial image당 **+100 image output tokens** 추가 과금.

### 5.4 (레거시 비교) 이전 GPT Image 모델 이미지당 가격

| 모델 | Low 1024² | Med 1024² | High 1024² |
|---|---:|---:|---:|
| GPT Image 1.5 | $0.009 | $0.034 | $0.133 |
| GPT Image 1 | $0.011 | $0.042 | $0.167 |
| GPT Image 1 Mini | $0.005 | $0.011 | $0.036 |

---

## 6. Rate Limits (Tier별)

| Tier | TPM (Tokens Per Minute) | IPM (Images Per Minute) |
|---|---:|---:|
| Free | 미지원 | — |
| Tier 1 | 100,000 | 5 |
| Tier 2 | 250,000 | 20 |
| Tier 3 | 800,000 | 50 |
| Tier 4 | 3,000,000 | 150 |
| Tier 5 | 8,000,000 | 250 |

---

## 7. gpt-image-1.5 대비 주요 변화

| 항목 | gpt-image-1.5 (Dec 2025) | gpt-image-2 (Apr 2026) |
|---|---|---|
| 지원 해상도 | 고정 3종 (1024², 1024×1536, 1536×1024) | **임의 해상도** (제약조건 충족 시) |
| `input_fidelity` | low / high 선택 가능 | **항상 high (파라미터 고정/비활성)** |
| `background: "transparent"` | 지원 | **미지원** |
| 최대 해상도 | 1536 | **3840 edge, 총 ~8.3MP** |
| 품질 | ChatGPT Images 1.5 수준 | SOTA, 텍스트 렌더링/명령 이행 개선 |
| 가격 (High 1024²) | $0.133 | $0.211 (high 기준, output 토큰 단가↑) |
| Low 품질 가격 | $0.009 | $0.006 (대폭 인하) |
| 편집 참조 이미지 최대 | 16장 (동일) | 16장 (동일) |

핵심 변화 포인트:
1. **임의 해상도**: 16의 배수 조건만 맞추면 3:1 비율까지 자유롭게 설정 가능. 4K 실험 지원.
2. **High fidelity 기본 내장**: `input_fidelity` 파라미터를 조정할 필요 없어짐. 편집·참조 이미지 워크플로우에서 token 비용은 증가할 수 있음.
3. **텍스트 렌더링**: 작은/조밀한 텍스트 처리 개선.
4. **Low quality의 실용성 증가**: 속도/비용 민감 워크플로우에 적합.
5. **투명 배경 불가**: 투명 배경이 필요하면 gpt-image-1.5 유지 또는 후처리.

---

## 8. 주요 제약사항

- **Latency**: 복잡한 프롬프트는 최대 2분까지 소요될 수 있음.
- **Text Rendering**: 개선되었으나 정밀한 텍스트 배치/명확성에 여전히 한계.
- **Consistency**: 반복 생성 시 캐릭터/브랜드 일관성이 완벽하지 않을 수 있음.
- **Composition Control**: 구조적/레이아웃 민감 구성에서 어려움.
- **Transparent background**: 미지원 (위 참조).
- 콘텐츠 정책에 따라 프롬프트/이미지 모두 필터링됨.

---

## 9. 요청/응답 JSON 예시

### 9.1 생성 요청 (cURL)

```bash
curl https://api.openai.com/v1/images/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -d '{
    "model": "gpt-image-2",
    "prompt": "A cute baby sea otter floating in a crystal blue bay",
    "n": 1,
    "size": "1024x1024",
    "quality": "high",
    "output_format": "png"
  }'
```

### 9.2 편집 요청 (multipart cURL)

```bash
curl -X POST "https://api.openai.com/v1/images/edits" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -F "model=gpt-image-2" \
  -F "image[]=@body-lotion.png" \
  -F "image[]=@bath-bomb.png" \
  -F "image[]=@incense-kit.png" \
  -F "image[]=@soap.png" \
  -F 'prompt=Create a lovely gift basket with these four items in it' \
  -F "size=1024x1024" \
  -F "quality=high"
```

### 9.3 200 응답 예시

```json
{
  "created": 1713788000,
  "background": "opaque",
  "data": [
    {
      "b64_json": "iVBORw0KGgoAAAANS...",
      "revised_prompt": "A cute baby sea otter floating in a crystal blue bay, natural lighting, photorealistic"
    }
  ],
  "output_format": "png",
  "quality": "high",
  "size": "1024x1024",
  "usage": {
    "input_tokens": 25,
    "input_tokens_details": {
      "image_tokens": 0,
      "text_tokens": 25
    },
    "output_tokens": 4160,
    "total_tokens": 4185,
    "output_tokens_details": {
      "image_tokens": 4160,
      "text_tokens": 0
    }
  }
}
```

### 9.4 Responses API (이미지 생성 도구) 예시

```python
from openai import OpenAI
import base64

client = OpenAI()

response = client.responses.create(
    model="gpt-5.4",
    input="Generate an image of gray tabby cat hugging an otter with an orange scarf",
    tools=[{"type": "image_generation"}],
)

image_data = [
    output.result
    for output in response.output
    if output.type == "image_generation_call"
]
if image_data:
    with open("otter.png", "wb") as f:
        f.write(base64.b64decode(image_data[0]))
```

멀티턴 편집은 `previous_response_id` 또는 이미지 ID 체이닝으로 구현. `tools=[{"type":"image_generation","action":"generate|edit|auto"}]` 로 동작 제어.

### 9.5 스트리밍 예시 (Responses API)

```python
stream = client.responses.create(
    model="gpt-5.4",
    input="Draw a river of white owl feathers through a winter landscape",
    stream=True,
    tools=[{"type": "image_generation", "partial_images": 2}],
)

for event in stream:
    if event.type == "response.image_generation_call.partial_image":
        idx = event.partial_image_index
        image_bytes = base64.b64decode(event.partial_image_b64)
        with open(f"river{idx}.png", "wb") as f:
            f.write(image_bytes)
```

---

## 10. 모델 선택 가이드 (공식 Cookbook 기준)

- **기본 추천**: `gpt-image-2` — 신규 프로젝트에는 기본값으로 채택.
- **저비용/고속**: `gpt-image-2` + `quality: "low"` (또는 `gpt-image-1-mini`).
- **투명 배경 필요**: `gpt-image-1.5` (레거시 호환성으로 유지 권장).
- **마이그레이션**: 기존 gpt-image-1/1.5 프롬프트를 거의 그대로 유지하면서 모델만 교체 → 품질/지연/재시도율 비교 후 튜닝.

---

## 11. 프롬프트 팁 요약 (공식 Cookbook)

- 구조: 배경 → 주체 → 세부 → 제약 순서, 용도 명시(ad, UI mock, infographic).
- 포토리얼리즘: "photorealistic" 키워드 + 렌즈/조명/프레이밍 명시, 실제 질감(모공/주름) 요구.
- 텍스트: 따옴표 또는 ALL CAPS로 리터럴 지정, 까다로운 단어는 letter-by-letter.
- 편집: "change only X" + "keep everything else" + invariant 리스트를 매 이터레이션마다 반복.
- 멀티 이미지: "Image 1: ... / Image 2: ..." 인덱스로 참조, 상호작용 명시.
- Low quality를 먼저 시도 → 품질 부족 시 medium/high로 승격.

