"""
gpt-image-2 샘플 코드
======================

OpenAI의 gpt-image-2 API를 Python + requests로 호출하는 동작 가능한 예시.
(실제 실행하려면 OPENAI_API_KEY 환경변수 필요. Organization Verification 필요.)

Docs:
- https://platform.openai.com/docs/models/gpt-image-2
- https://platform.openai.com/docs/guides/image-generation
- https://developers.openai.com/api/reference/resources/images/methods/generate

조사 일자: 2026-04-22
"""

from __future__ import annotations

import base64
import json
import os
from pathlib import Path
from typing import Iterable, Literal, Optional

import requests

# -----------------------------------------------------------------------------
# 설정
# -----------------------------------------------------------------------------

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    print("[WARN] OPENAI_API_KEY 환경변수가 설정되지 않았습니다.")

BASE_URL = "https://api.openai.com/v1"
MODEL_ID = "gpt-image-2"  # 고정 스냅샷: "gpt-image-2-2026-04-21"

Quality = Literal["low", "medium", "high", "auto"]
OutputFormat = Literal["png", "jpeg", "webp"]
Background = Literal["opaque", "auto"]  # gpt-image-2는 transparent 미지원
Moderation = Literal["low", "auto"]


# -----------------------------------------------------------------------------
# 헬퍼
# -----------------------------------------------------------------------------

def _auth_headers() -> dict:
    return {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }


def _save_b64_image(b64_data: str, out_path: str | Path) -> Path:
    """base64 PNG/JPEG/WEBP 데이터를 파일로 저장."""
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(base64.b64decode(b64_data))
    return out


def _validate_gpt_image_2_size(size: str) -> None:
    """
    gpt-image-2 해상도 제약조건 검증:
    - Max edge <= 3840
    - 두 변 모두 16의 배수
    - 장변:단변 비율 <= 3:1
    - 총 픽셀 655,360 ~ 8,294,400
    """
    if size == "auto":
        return
    w, h = (int(x) for x in size.lower().split("x"))
    if max(w, h) > 3840:
        raise ValueError(f"max edge must be <= 3840 (got {max(w, h)})")
    if w % 16 or h % 16:
        raise ValueError(f"both edges must be multiples of 16 (got {w}x{h})")
    ratio = max(w, h) / min(w, h)
    if ratio > 3:
        raise ValueError(f"long:short ratio must be <= 3:1 (got {ratio:.2f})")
    total = w * h
    if not (655_360 <= total <= 8_294_400):
        raise ValueError(
            f"total pixels must be in [655,360, 8,294,400] (got {total:,})"
        )


# -----------------------------------------------------------------------------
# 1) 텍스트 → 이미지 생성 (/v1/images/generations)
# -----------------------------------------------------------------------------

def generate_image(
    prompt: str,
    *,
    size: str = "1024x1024",
    quality: Quality = "high",
    n: int = 1,
    output_format: OutputFormat = "png",
    output_compression: Optional[int] = None,  # jpeg/webp일 때만 0-100
    background: Background = "auto",
    moderation: Moderation = "auto",
    user: Optional[str] = None,
    out_dir: str = "./outputs",
) -> list[Path]:
    """
    gpt-image-2로 이미지를 생성하고 로컬 디스크에 저장.
    반환: 저장된 파일 경로 리스트.
    """
    _validate_gpt_image_2_size(size)

    payload: dict = {
        "model": MODEL_ID,
        "prompt": prompt,
        "size": size,
        "quality": quality,
        "n": n,
        "output_format": output_format,
        "background": background,
        "moderation": moderation,
    }
    if output_compression is not None and output_format in ("jpeg", "webp"):
        payload["output_compression"] = output_compression
    if user:
        payload["user"] = user

    resp = requests.post(
        f"{BASE_URL}/images/generations",
        headers=_auth_headers(),
        data=json.dumps(payload),
        timeout=180,  # 복잡한 프롬프트는 최대 2분
    )
    resp.raise_for_status()
    body = resp.json()

    saved: list[Path] = []
    for i, item in enumerate(body["data"]):
        fname = f"gpt-image-2_{i:02d}.{output_format}"
        saved.append(_save_b64_image(item["b64_json"], Path(out_dir) / fname))

    usage = body.get("usage", {})
    print(
        f"[OK] {len(saved)}장 생성 완료. "
        f"input_tokens={usage.get('input_tokens')}, "
        f"output_tokens={usage.get('output_tokens')}"
    )
    return saved


# -----------------------------------------------------------------------------
# 2) 이미지 편집 (/v1/images/edits) — multipart/form-data
# -----------------------------------------------------------------------------

def edit_image(
    prompt: str,
    image_paths: Iterable[str | Path],
    *,
    mask_path: Optional[str | Path] = None,
    size: str = "1024x1024",
    quality: Quality = "high",
    n: int = 1,
    output_format: OutputFormat = "png",
    out_dir: str = "./outputs",
) -> list[Path]:
    """
    하나 이상의 입력 이미지(최대 16장)와 프롬프트로 편집 수행.
    gpt-image-2는 input_fidelity가 항상 high (파라미터 전달 불가).
    """
    _validate_gpt_image_2_size(size)

    data = {
        "model": (None, MODEL_ID),
        "prompt": (None, prompt),
        "size": (None, size),
        "quality": (None, quality),
        "n": (None, str(n)),
        "output_format": (None, output_format),
    }
    files = []
    for p in image_paths:
        path = Path(p)
        files.append(("image[]", (path.name, path.read_bytes(), "image/png")))
    if mask_path:
        mp = Path(mask_path)
        files.append(("mask", (mp.name, mp.read_bytes(), "image/png")))

    multipart = list(data.items()) + files

    resp = requests.post(
        f"{BASE_URL}/images/edits",
        headers={"Authorization": f"Bearer {OPENAI_API_KEY}"},
        files=multipart,
        timeout=180,
    )
    resp.raise_for_status()
    body = resp.json()

    saved: list[Path] = []
    for i, item in enumerate(body["data"]):
        fname = f"gpt-image-2_edit_{i:02d}.{output_format}"
        saved.append(_save_b64_image(item["b64_json"], Path(out_dir) / fname))
    return saved


# -----------------------------------------------------------------------------
# 3) 스트리밍 (partial_images) — SSE 라인 파싱
# -----------------------------------------------------------------------------

def generate_image_stream(
    prompt: str,
    *,
    size: str = "1024x1024",
    quality: Quality = "high",
    partial_images: int = 2,
    output_format: OutputFormat = "png",
    out_dir: str = "./outputs",
) -> list[Path]:
    """
    스트리밍 모드로 partial 이미지를 수신하며 저장.
    partial_images는 0-3. 각 partial당 +100 image output tokens 추가 과금.
    """
    _validate_gpt_image_2_size(size)

    payload = {
        "model": MODEL_ID,
        "prompt": prompt,
        "size": size,
        "quality": quality,
        "stream": True,
        "partial_images": partial_images,
        "output_format": output_format,
    }

    with requests.post(
        f"{BASE_URL}/images/generations",
        headers=_auth_headers(),
        data=json.dumps(payload),
        stream=True,
        timeout=300,
    ) as resp:
        resp.raise_for_status()
        saved: list[Path] = []
        for line in resp.iter_lines(decode_unicode=True):
            if not line or not line.startswith("data:"):
                continue
            chunk = line[len("data:"):].strip()
            if chunk == "[DONE]":
                break
            try:
                event = json.loads(chunk)
            except json.JSONDecodeError:
                continue

            etype = event.get("type", "")
            if etype.endswith("partial_image"):
                idx = event.get("partial_image_index", len(saved))
                b64 = event.get("b64_json") or event.get("partial_image_b64")
                if b64:
                    saved.append(
                        _save_b64_image(
                            b64,
                            Path(out_dir) / f"stream_partial_{idx}.{output_format}",
                        )
                    )
            elif etype.endswith("completed") or etype.endswith("image.generated"):
                b64 = event.get("b64_json")
                if b64:
                    saved.append(
                        _save_b64_image(
                            b64,
                            Path(out_dir) / f"stream_final.{output_format}",
                        )
                    )
        return saved


# -----------------------------------------------------------------------------
# 4) Responses API (고수준 도구 호출)
# -----------------------------------------------------------------------------

def generate_via_responses_api(
    prompt: str,
    *,
    model: str = "gpt-5.4",
    out_path: str | Path = "./outputs/responses_image.png",
) -> Path:
    """
    Responses API의 image_generation 도구로 생성.
    이 경로는 자동 prompt revision과 멀티턴 편집(previous_response_id)을 지원한다.
    내부적으로 mainline 모델이 gpt-image-2 계열을 호출.
    """
    payload = {
        "model": model,
        "input": prompt,
        "tools": [{"type": "image_generation"}],
    }
    resp = requests.post(
        f"{BASE_URL}/responses",
        headers=_auth_headers(),
        data=json.dumps(payload),
        timeout=180,
    )
    resp.raise_for_status()
    body = resp.json()

    for output in body.get("output", []):
        if output.get("type") == "image_generation_call":
            return _save_b64_image(output["result"], out_path)
    raise RuntimeError("image_generation_call not found in response.output")


# -----------------------------------------------------------------------------
# 엔트리 포인트 (참조용; 실제 실행 시 API 키 + 비용 필요)
# -----------------------------------------------------------------------------

if __name__ == "__main__":
    # --- 1) 기본 생성
    generate_image(
        prompt=(
            "Photorealistic candid shot of an elderly sailor on a small fishing boat, "
            "35mm film look, shallow depth of field, weathered skin, soft coastal daylight"
        ),
        size="1024x1536",
        quality="high",
        output_format="png",
    )

    # --- 2) 편집 (참조 이미지 → 합성)
    # edit_image(
    #     prompt="Combine these four items into a cohesive gift basket on a white background.",
    #     image_paths=["./body-lotion.png", "./soap.png", "./incense-kit.png", "./bath-bomb.png"],
    #     size="1024x1024",
    #     quality="high",
    # )

    # --- 3) 스트리밍
    # generate_image_stream(
    #     prompt="A river of white owl feathers winding through a serene winter landscape",
    #     size="1536x1024",
    #     quality="medium",
    #     partial_images=2,
    # )

    # --- 4) Responses API
    # generate_via_responses_api("A gray tabby cat hugging an otter with an orange scarf")
