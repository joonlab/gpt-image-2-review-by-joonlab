"""
gpt-image-2 테스트 매트릭스 정의
================================

4개 카테고리 × 4장 = 총 16장 테스트. 예산: $5-10 내 예상 $2.5~3.5.

가격 레퍼런스 (이미지당, 1장 기준):
  - Low  1024×1024: $0.006
  - Med  1024×1024: $0.053
  - High 1024×1024: $0.211
  - Med  1024×1536: $0.041
  - High 1024×1536: $0.165
  - High 1536×1024: $0.165
  - High 2048×2048: ~$0.844 (4x pixels)
  - High 2048×1024: ~$0.33  (2x pixels)
"""
from __future__ import annotations

from typing import Literal, TypedDict

Quality = Literal["low", "medium", "high", "auto"]


class TestCase(TypedDict):
    id: str
    category: str
    style: str
    prompt: str
    size: str
    quality: Quality
    est_cost_usd: float
    notes: str


# ===== 카테고리 1: 실사 / Photorealism (4장) =====
PHOTOREALISM: list[TestCase] = [
    {
        "id": "01_photo_low",
        "category": "실사",
        "style": "인물 포트레이트",
        "prompt": (
            "Photorealistic portrait of an elderly Korean fisherman at sunrise, "
            "weathered face with deep wrinkles, salt-sprayed gray beard, wearing a worn yellow raincoat, "
            "35mm film look, shallow depth of field, soft golden backlight from the ocean horizon, "
            "visible skin pores and texture, natural film grain"
        ),
        "size": "1024x1024",
        "quality": "low",
        "est_cost_usd": 0.006,
        "notes": "Low 품질 저비용 baseline",
    },
    {
        "id": "02_photo_medium",
        "category": "실사",
        "style": "인물 포트레이트",
        "prompt": (
            "Photorealistic portrait of an elderly Korean fisherman at sunrise, "
            "weathered face with deep wrinkles, salt-sprayed gray beard, wearing a worn yellow raincoat, "
            "35mm film look, shallow depth of field, soft golden backlight from the ocean horizon, "
            "visible skin pores and texture, natural film grain"
        ),
        "size": "1024x1024",
        "quality": "medium",
        "est_cost_usd": 0.053,
        "notes": "Low/Medium/High 동일 프롬프트 품질 비교용",
    },
    {
        "id": "03_photo_high",
        "category": "실사",
        "style": "인물 포트레이트",
        "prompt": (
            "Photorealistic portrait of an elderly Korean fisherman at sunrise, "
            "weathered face with deep wrinkles, salt-sprayed gray beard, wearing a worn yellow raincoat, "
            "35mm film look, shallow depth of field, soft golden backlight from the ocean horizon, "
            "visible skin pores and texture, natural film grain"
        ),
        "size": "1024x1024",
        "quality": "high",
        "est_cost_usd": 0.211,
        "notes": "High 품질 reference",
    },
    {
        "id": "04_photo_landscape_2k",
        "category": "실사",
        "style": "풍경 실사",
        "prompt": (
            "Photorealistic wide landscape of Jeju Island coast at dawn, "
            "volcanic black rocks meeting crashing teal waves, low-lying mist, "
            "a lone haenyeo (female free-diver) in wetsuit walking along the shore carrying a yellow float, "
            "shot on Sony A7R V with 24-70mm lens, f/11, rich dynamic range, subtle lens flare"
        ),
        "size": "1536x1024",
        "quality": "high",
        "est_cost_usd": 0.165,
        "notes": "가로 와이드 고품질 실사",
    },
]

# ===== 카테고리 2: 일러스트/애니메이션 (4장) =====
ILLUSTRATION: list[TestCase] = [
    {
        "id": "05_anime_medium",
        "category": "일러스트",
        "style": "일본 애니메",
        "prompt": (
            "Anime illustration in Studio Ghibli style, a young girl with short black hair wearing a red "
            "summer yukata stands in a sunflower field under a clear blue sky, soft watercolor textures, "
            "gentle breeze lifting her hair, warm afternoon light, hand-drawn linework"
        ),
        "size": "1024x1024",
        "quality": "medium",
        "est_cost_usd": 0.053,
        "notes": "일반 애니메 스타일 medium",
    },
    {
        "id": "06_anime_portrait_high",
        "category": "일러스트",
        "style": "캐릭터 포트레이트",
        "prompt": (
            "Stylized anime character portrait, a cyberpunk Korean heroine with neon-lit silver hair, "
            "glowing cyan eye implants, holographic earrings, wearing a matte-black tactical jacket, "
            "standing in front of a neon-lit Seoul alleyway at night, rain reflections, "
            "cel-shaded, crisp ink outlines"
        ),
        "size": "1024x1536",
        "quality": "high",
        "est_cost_usd": 0.165,
        "notes": "세로 포트레이트 고품질",
    },
    {
        "id": "07_illust_wide_high",
        "category": "일러스트",
        "style": "2D 판타지 씬",
        "prompt": (
            "A lush fantasy 2D illustration panorama — a floating sky island with a cherry-blossom shrine, "
            "waterfalls pouring into clouds, tiny airships, a red torii gate in the center, "
            "a dragon coiled around the island's underside. Painted in a modern Korean webtoon style, "
            "cinematic composition, warm golden-hour lighting"
        ),
        "size": "1536x1024",
        "quality": "high",
        "est_cost_usd": 0.165,
        "notes": "와이드 판타지 고품질",
    },
    {
        "id": "08_illust_ultrawide",
        "category": "일러스트",
        "style": "극단 와이드 파노라마",
        "prompt": (
            "Ultra-wide panoramic illustration of a medieval Korean palace courtyard during a royal festival, "
            "hundreds of characters in hanbok, lanterns strung across the sky, fireworks above, "
            "detailed architectural woodwork of Gyeongbokgung palace, epic webtoon-style flat colors with "
            "intricate detailing, left-to-right storytelling composition"
        ),
        "size": "2048x1024",
        "quality": "high",
        "est_cost_usd": 0.33,
        "notes": "극단 종횡비 2:1 (gpt-image-2 신규 지원 범위)",
    },
]

# ===== 카테고리 3: 포스터/그래픽 디자인 (4장) =====
POSTER: list[TestCase] = [
    {
        "id": "09_poster_movie_medium",
        "category": "포스터",
        "style": "영화 포스터",
        "prompt": (
            "Dramatic Korean sci-fi film poster, vertical composition. "
            "Title at top in bold English: 'ECHOES OF NEON'. "
            "A silhouette of a lone figure facing a massive floating geometric shape against a purple-and-magenta "
            "dusk sky, brutalist concrete skyline. Subtitle bottom: 'IN THEATERS APRIL 2026'. "
            "Minimalist typography, high contrast, cinematic lighting"
        ),
        "size": "1024x1536",
        "quality": "medium",
        "est_cost_usd": 0.041,
        "notes": "포스터 Medium — 텍스트 + 디자인 조합",
    },
    {
        "id": "10_poster_movie_high",
        "category": "포스터",
        "style": "영화 포스터",
        "prompt": (
            "Dramatic Korean sci-fi film poster, vertical composition. "
            "Title at top in bold English: 'ECHOES OF NEON'. "
            "A silhouette of a lone figure facing a massive floating geometric shape against a purple-and-magenta "
            "dusk sky, brutalist concrete skyline. Subtitle bottom: 'IN THEATERS APRIL 2026'. "
            "Minimalist typography, high contrast, cinematic lighting"
        ),
        "size": "1024x1536",
        "quality": "high",
        "est_cost_usd": 0.165,
        "notes": "포스터 High — Medium과 직접 비교",
    },
    {
        "id": "11_infographic",
        "category": "포스터",
        "style": "인포그래픽 (가로)",
        "prompt": (
            "Clean modern infographic (landscape) titled 'How a Transformer Works', sleek isometric design. "
            "Four labeled blocks connected with arrows: 'TOKENIZE', 'EMBED', 'ATTENTION', 'DECODE'. "
            "Soft pastel palette (mint, coral, cream). Small icons per block. "
            "Header bar with OpenAI-style logo mark (not the actual logo). "
            "Subtle grid paper background"
        ),
        "size": "1536x1024",
        "quality": "high",
        "est_cost_usd": 0.165,
        "notes": "인포그래픽 + 레이아웃 구조",
    },
    {
        "id": "12_poster_2k_square",
        "category": "포스터",
        "style": "2K 정방형 포스터",
        "prompt": (
            "High-resolution 2K museum exhibition poster, square format. "
            "Centered bold serif title: 'SILENCE / 沈默'. "
            "Below in smaller English: 'A Retrospective · Seoul Museum of Modern Art · May 2026'. "
            "Background: abstract ink-wash composition evoking mountains and fog, deep blacks bleeding "
            "into warm cream paper. Tiny sponsor logos (fictional) along bottom edge. "
            "Award-winning editorial design aesthetic"
        ),
        "size": "2048x2048",
        "quality": "high",
        "est_cost_usd": 0.844,
        "notes": "2K Square — 해상도 한계 테스트",
    },
]

# ===== 카테고리 4: 텍스트/타이포그래피 렌더링 (4장) =====
TEXT_TYPOGRAPHY: list[TestCase] = [
    {
        "id": "13_text_en_medium",
        "category": "텍스트",
        "style": "영문 타이포그래피",
        "prompt": (
            "A minimalist greeting card design featuring the exact phrase "
            "\"HAPPY BIRTHDAY, JOON!\" in large bold sans-serif, centered, "
            "on a pale cream background with small confetti illustrations scattered around. "
            "Below the main text, a smaller handwritten cursive line reads exactly "
            "\"with love from the team\". Clean, professional stationery look"
        ),
        "size": "1024x1024",
        "quality": "medium",
        "est_cost_usd": 0.053,
        "notes": "영문 정확한 렌더링 Medium",
    },
    {
        "id": "14_text_korean_high",
        "category": "텍스트",
        "style": "한글 간판",
        "prompt": (
            "A photorealistic close-up of a traditional Korean restaurant signboard hanging under wooden eaves. "
            "The signboard displays the Korean text \"우리집 국밥\" in elegant brush calligraphy, "
            "carved into dark wood with gold leaf filling. Smaller line below in hangul: \"1973년 개업\". "
            "Soft lantern light illuminates the sign at dusk, subtle rain on the wood surface"
        ),
        "size": "1024x1024",
        "quality": "high",
        "est_cost_usd": 0.211,
        "notes": "한글 정확한 렌더링 High (라이브에서 강조된 기능)",
    },
    {
        "id": "15_text_dense_poster",
        "category": "텍스트",
        "style": "대량 텍스트 포스터",
        "prompt": (
            "A vintage-style lecture poster (landscape), art-nouveau decorative border. "
            "Top headline in tall condensed serif reading exactly: "
            "\"THE FUTURE OF GENERATIVE AI\". "
            "Middle paragraph, three lines justified, reading exactly: "
            "\"A public lecture series exploring how large models reshape creativity, "
            "education, and the everyday craft of building software. "
            "Hosted by the Institute of Applied Intelligence.\". "
            "Bottom line reading exactly: \"Saturday · May 16, 2026 · 7PM · Lecture Hall B\". "
            "Warm beige paper texture, deep navy ink"
        ),
        "size": "1536x1024",
        "quality": "high",
        "est_cost_usd": 0.165,
        "notes": "대량 정확 영문 텍스트 (여러 문장) 테스트",
    },
    {
        "id": "16_text_bilingual",
        "category": "텍스트",
        "style": "한영 혼용 포스터",
        "prompt": (
            "A modern bilingual poster (portrait) for a coffee shop, cream background. "
            "Top bold Korean phrase: \"오늘의 커피\". "
            "Below it, in smaller English italic: \"Today's Brew — Ethiopia Yirgacheffe\". "
            "A photorealistic illustration of a ceramic pour-over dripper with coffee beans scattered. "
            "Bottom small Korean text: \"매일 오전 7시부터 오픈\". "
            "Bottom small English: \"Open daily from 7AM · LEMUR COFFEE\". "
            "Warm natural morning light, editorial magazine layout"
        ),
        "size": "1024x1536",
        "quality": "high",
        "est_cost_usd": 0.165,
        "notes": "한영 혼용 (모델의 다국어 동시 처리 능력)",
    },
]


ALL_TESTS: list[TestCase] = PHOTOREALISM + ILLUSTRATION + POSTER + TEXT_TYPOGRAPHY


def total_estimated_cost() -> float:
    return sum(t["est_cost_usd"] for t in ALL_TESTS)


if __name__ == "__main__":
    print(f"총 테스트 케이스: {len(ALL_TESTS)}장")
    print(f"예상 총 비용: ${total_estimated_cost():.3f} USD")
    print()
    print(f"{'ID':<30} {'Cat':<8} {'Size':<12} {'Quality':<8} {'Est $':<8}")
    print("-" * 70)
    for t in ALL_TESTS:
        print(
            f"{t['id']:<30} {t['category']:<8} {t['size']:<12} {t['quality']:<8} "
            f"${t['est_cost_usd']:.3f}"
        )
