const BULLETS: { title: string; body: string }[] = [
  {
    title: "모델 ID",
    body: "gpt-image-2 (스냅샷 gpt-image-2-2026-04-21). 엔드포인트는 /v1/images/generations, /v1/images/edits, Responses API image_generation tool.",
  },
  {
    title: "가장 큰 변화",
    body: "① 임의 해상도 (max edge 3840, 16 배수, 3:1 비율 내, 총 픽셀 655,360~8,294,400) — 이전은 3종 고정. ② input_fidelity 항상 high로 고정 (파라미터 삭제). ③ background: \"transparent\" 미지원 (gpt-image-1.5 유지).",
  },
  {
    title: "킬러 기능",
    body: "다중 이미지 1프롬프트 생성, 2K + 1:3/3:1 극단 종횡비, 다국어 텍스트 렌더링 (한/일/중/힌디), Thinking Mode + 웹 검색 통합.",
  },
  {
    title: "비용 체감",
    body: "Low 1024² $0.006 · Medium 1024² $0.053 · High 1024² $0.211 · 2K Square(2048²) High ≈ $0.43 (실측). 프로토타입 단계는 Low로 거의 부담 없이 가능.",
  },
  {
    title: "텍스트 렌더링",
    body: "영문 단문/헤드라인은 매우 정확. 한글 간판(브러시 캘리그라피 + 연도 텍스트)도 완벽 수준. 대량 영문 본문은 일부 오탈자 가능.",
  },
  {
    title: "결론",
    body: '"1프롬프트 → 쓸 만한 포스터/일러스트/사진/인포그래픽 대부분 한 방에" 수준. 프로토타입·콘텐츠·교육자료 제작에 즉시 실무 투입 가능.',
  },
];

export function TLDR() {
  return (
    <section id="tldr" className="border-b border-surface-border bg-surface-subtle">
      <div className="mx-auto max-w-content px-6 py-20 md:py-24">
        <SectionHeader eyebrow="Summary" title="TL;DR" />
        <div className="mt-12 grid gap-10 md:grid-cols-2">
          {BULLETS.map((b, i) => (
            <div key={b.title} className="grid grid-cols-[auto_1fr] gap-5">
              <div className="flex h-10 w-10 items-center justify-center rounded-full border border-surface-border bg-white font-serif text-sm text-brand-gold">
                {String(i + 1).padStart(2, "0")}
              </div>
              <div>
                <h3 className="text-[15px] font-semibold tracking-tight text-neutral-900">
                  {b.title}
                </h3>
                <p className="mt-2 text-[14px] leading-[1.75] text-brand-gray">{b.body}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

export function SectionHeader({
  eyebrow,
  title,
  description,
}: {
  eyebrow: string;
  title: string;
  description?: string;
}) {
  return (
    <div className="max-w-3xl">
      <div className="text-[11px] uppercase tracking-[0.2em] text-brand-gold">{eyebrow}</div>
      <h2 className="mt-3 font-serif text-[32px] font-light leading-tight tracking-tightest text-neutral-900 md:text-[40px]">
        {title}
      </h2>
      {description ? (
        <p className="mt-4 text-[15px] leading-[1.8] text-brand-gray">{description}</p>
      ) : null}
    </div>
  );
}
