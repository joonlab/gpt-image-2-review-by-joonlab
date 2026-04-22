import Image from "next/image";

export function Hero() {
  return (
    <section id="top" className="relative overflow-hidden border-b border-surface-border">
      <div className="mx-auto grid max-w-content gap-10 px-6 py-20 md:grid-cols-[1.1fr_1fr] md:gap-16 md:py-28">
        <div className="flex flex-col justify-center">
          <div className="mb-6 inline-flex items-center gap-2 self-start rounded-full border border-surface-border px-3 py-1 text-[11px] font-medium uppercase tracking-[0.18em] text-brand-gold">
            <span className="block h-1.5 w-1.5 rounded-full bg-brand-red" />
            2026-04-22 Review
          </div>
          <h1 className="font-serif text-[44px] font-light leading-[1.1] tracking-tightest text-neutral-900 md:text-[64px]">
            <span className="block">gpt-image-2</span>
            <span className="block text-brand-red">ChatGPT Images 2.0</span>
            <span className="mt-4 block font-sans text-[18px] font-medium text-brand-gray md:text-[22px]">
              실측 리뷰 &amp; API 가이드
            </span>
          </h1>
          <p className="mt-8 max-w-xl text-[15px] leading-[1.8] text-brand-gray">
            OpenAI가 2026-04-21 공개한 최신 이미지 생성 모델을 API로 직접 호출하여
            <span className="text-neutral-900"> 16장의 실사·일러스트·포스터·타이포그래피</span>를
            생성하고, 공식 문서·발표 라이브스트림 전사·실측 비용을
            <span className="text-neutral-900"> 한 페이지</span>로 정리했습니다.
          </p>
          <div className="mt-10 flex flex-wrap items-center gap-6">
            <a
              href="#gallery"
              className="inline-flex items-center gap-2 rounded-full bg-neutral-900 px-6 py-3 text-[13px] font-medium text-white transition hover:bg-brand-red"
            >
              16장 갤러리 보기
              <svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden>
                <path d="M1 7h12m0 0L8 2m5 5L8 12" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" />
              </svg>
            </a>
            <a href="#api" className="text-[13px] font-medium text-brand-gray underline-offset-4 hover:text-brand-red hover:underline">
              API 가이드로 이동 →
            </a>
          </div>
          <dl className="mt-12 grid grid-cols-3 gap-6 border-t border-surface-border pt-8 text-center">
            <div>
              <dt className="text-[11px] uppercase tracking-[0.16em] text-brand-silver">Tests</dt>
              <dd className="mt-2 font-serif text-3xl font-light">16 / 16</dd>
            </div>
            <div>
              <dt className="text-[11px] uppercase tracking-[0.16em] text-brand-silver">Total cost</dt>
              <dd className="mt-2 font-serif text-3xl font-light text-brand-red">$2.36</dd>
            </div>
            <div>
              <dt className="text-[11px] uppercase tracking-[0.16em] text-brand-silver">Avg latency</dt>
              <dd className="mt-2 font-serif text-3xl font-light">80s</dd>
            </div>
          </dl>
        </div>

        <div className="relative aspect-square w-full overflow-hidden rounded-sm border border-surface-border">
          <Image
            src="/gallery/12_poster_2k_square.webp"
            alt="gpt-image-2로 생성한 2K 전시 포스터 — SILENCE/沈默"
            fill
            sizes="(min-width: 768px) 520px, 100vw"
            className="object-cover"
            priority
          />
          <div className="pointer-events-none absolute inset-x-0 bottom-0 bg-gradient-to-t from-black/30 to-transparent p-5 text-[11px] text-white/90">
            <div className="flex items-center justify-between">
              <span className="font-mono tracking-tight">12_poster_2k_square.webp</span>
              <span className="rounded-full bg-white/15 px-2 py-0.5 backdrop-blur">
                2048×2048 · high · $0.43
              </span>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
