import { SectionHeader } from "./TLDR";

const FEATURES = [
  {
    tag: "Multi-image",
    title: "1프롬프트 → 여러 장",
    body: "잡지 표지 + 내부 페이지 레이아웃, 3페이지 만화의 캐릭터·스토리 연속성, 방 전체 리노베이션 플랜이 한 번의 요청으로.",
  },
  {
    tag: "Resolution",
    title: "2K + 극단 종횡비",
    body: "max edge 3840까지, 1:3 / 3:1 비율 지원. 실험적 4K API로 쌀 한 톨에 \"GPT Image 2.0\" 새긴 데모까지 시연.",
  },
  {
    tag: "Typography",
    title: "다국어 텍스트 렌더링",
    body: "한·일·중·힌디 잡지 한 페이지 분량 텍스트도 오타 거의 없음. 붓글씨 캘리그라피 + 정확한 연도 렌더링 실측 확인.",
  },
  {
    tag: "Thinking",
    title: "Thinking Mode + 웹 검색",
    body: "유료 전용. 프롬프트 숙고 + 웹 검색으로 최신 정보/QR 코드 삽입, 다중 이미지 일관성 자기 점검.",
  },
];

export function KeyFeatures() {
  return (
    <section id="features" className="border-b border-surface-border">
      <div className="mx-auto max-w-content px-6 py-20 md:py-24">
        <SectionHeader
          eyebrow="What's new"
          title="세대 교체를 이끈 네 가지 변화"
          description="라이브스트림(“Introducing ChatGPT Images 2.0”)에서 직접 강조되고, 공식 문서에 반영된 핵심 변화입니다."
        />
        <div className="mt-12 grid gap-px overflow-hidden rounded-sm border border-surface-border bg-surface-border md:grid-cols-2">
          {FEATURES.map((f) => (
            <div
              key={f.title}
              className="flex flex-col gap-4 bg-white p-8 transition hover:bg-surface-subtle md:p-10"
            >
              <div className="flex items-center justify-between">
                <span className="text-[11px] uppercase tracking-[0.18em] text-brand-silver">
                  {f.tag}
                </span>
                <span className="block h-px w-10 bg-brand-gold" />
              </div>
              <h3 className="font-serif text-2xl font-light tracking-tight text-neutral-900">
                {f.title}
              </h3>
              <p className="text-[14px] leading-[1.8] text-brand-gray">{f.body}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
