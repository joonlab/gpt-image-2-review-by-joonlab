# gpt-image-2 리뷰 & API 가이드

> OpenAI가 2026-04-21 공개한 이미지 생성 모델 **`gpt-image-2`** (ChatGPT Images 2.0) 실측 리뷰와 API 가이드.
> **라이브:** [https://gpt-image-2-review-by-joonlab.vercel.app](https://gpt-image-2-review-by-joonlab.vercel.app)

## 구성

- **`web/`** — Next.js 15 + Tailwind CSS 정적 사이트 (Vercel 호스팅)
- **`research/`** — 공식 문서 정리, 샘플 코드, 참조 URL
- **`transcripts/`** — YouTube 라이브 전사 (ElevenLabs Scribe, `.mp3` 원본은 제외)
- **`scripts/`** — 테스트 매트릭스, API 배치 러너, WebP 변환, MD/데이터 생성
- **`images/`** — 16장 원본 PNG (Git 제외, `web/public/gallery/`의 WebP만 커밋)
- **`docs/`** — `results.csv`, `results.json` (실측 로그)

## 로컬 실행

```bash
cd web
npm install
npm run dev    # http://localhost:3000
```

## 16장 테스트 재실행

```bash
export OPENAI_API_KEY="sk-..."
python3 scripts/run_tests.py
python3 scripts/convert_to_webp.py
python3 scripts/generate_gallery_data.py
```

## 크레딧

- **JoonLab** · AI 강의 · 컨설팅 · 개발
- 공식 소스: [OpenAI Blog](https://openai.com/index/introducing-chatgpt-images-2-0/) · [Live Stream](https://www.youtube.com/live/sWkGomJ3TLI)
