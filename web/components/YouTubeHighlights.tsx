import { SectionHeader } from "./TLDR";

const QUOTES = [
  {
    who: "Sam Altman",
    text: "DALL·E가 동굴 벽화, Images 1이 고대 예술이라면 Images 2.0은 르네상스.",
  },
  {
    who: "Sam Altman",
    text: "감상용이 아니라 발견·항해·발명·제작을 위한 이미지 생성으로 포지셔닝을 옮긴다.",
  },
];

const DEMOS = [
  "연구팀 4명 셀카 → 잡지 표지 + 내부 페이지 레이아웃 (다중 이미지, 1프롬프트)",
  "Sam + Gabe 셀카 → 3페이지 만화 (캐릭터 일관성 + 스토리 연속성)",
  "실험적 4K API로 쌀알 더미 속 \"GPT Image 2.0\" 글자 새긴 쌀알 확대 시연",
  "일본어 \"OpenAI 베이커리\" 포스터, 힌디어 \"알루 파라타\" 레시피 정확 렌더",
  "\"Duct Tape\" 코드네임 검색 → SNS 반응 + QR 코드 삽입 (실제 스캔 동작)",
  "인물 사진 → 여름 휴가 복장 8종 라벨 제안 → 특정 룩 상세 패션슛 후속 요청",
  "Codex 5.12로 구현된 panorama viewer에서 360° 달 착륙 이미지 시연",
];

export function YouTubeHighlights() {
  return (
    <section className="border-b border-surface-border">
      <div className="mx-auto max-w-content px-6 py-20 md:py-24">
        <SectionHeader
          eyebrow="Live highlights"
          title="OpenAI 공식 라이브스트림 핵심"
          description={
            "2026-04-21 \"Introducing ChatGPT Images 2.0\" 라이브(21분 52초)를 yt-dlp + ElevenLabs Scribe로 전사·요약."
          }
        />

        <div className="mt-12 grid gap-10 md:grid-cols-[1.1fr_1fr]">
          <div className="overflow-hidden rounded-sm border border-surface-border bg-black">
            <div className="aspect-video">
              <iframe
                src="https://www.youtube-nocookie.com/embed/sWkGomJ3TLI"
                title="Introducing ChatGPT Images 2.0 — OpenAI Live"
                className="h-full w-full"
                allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                allowFullScreen
              />
            </div>
          </div>

          <div className="flex flex-col gap-6">
            <ul className="space-y-3 border-l border-brand-gold/50 pl-5">
              {QUOTES.map((q) => (
                <li key={q.text} className="font-serif text-[18px] leading-[1.55] text-neutral-900">
                  "{q.text}"
                  <span className="mt-2 block font-sans text-[11px] uppercase tracking-[0.18em] text-brand-silver">
                    — {q.who}
                  </span>
                </li>
              ))}
            </ul>

            <div>
              <h3 className="text-[13px] font-semibold uppercase tracking-[0.14em] text-brand-gold">
                데모 하이라이트
              </h3>
              <ul className="mt-4 space-y-2.5 text-[14px] leading-[1.75] text-brand-gray">
                {DEMOS.map((d) => (
                  <li key={d} className="flex gap-3">
                    <span className="mt-2 block h-1 w-1 shrink-0 rounded-full bg-brand-red" />
                    <span>{d}</span>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
