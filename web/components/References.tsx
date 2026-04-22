import { SectionHeader } from "./TLDR";

const GROUPS: { title: string; links: { label: string; href: string }[] }[] = [
  {
    title: "공식 문서",
    links: [
      { label: "GPT Image 2 — Model page", href: "https://platform.openai.com/docs/models/gpt-image-2" },
      { label: "GPT Image 2 — Developers docs", href: "https://developers.openai.com/api/docs/models/gpt-image-2" },
      { label: "Images and vision — Guide", href: "https://platform.openai.com/docs/guides/images" },
      { label: "Image generation — Guide", href: "https://platform.openai.com/docs/guides/image-generation" },
    ],
  },
  {
    title: "API Reference",
    links: [
      { label: "Images API Reference", href: "https://platform.openai.com/docs/api-reference/images" },
      { label: "Create image (POST /v1/images/generations)", href: "https://developers.openai.com/api/reference/resources/images/methods/generate" },
      { label: "Create image edit (POST /v1/images/edits)", href: "https://developers.openai.com/api/reference/resources/images/methods/edit" },
    ],
  },
  {
    title: "발표 / 블로그",
    links: [
      { label: "Introducing ChatGPT Images 2.0 (OpenAI Blog, 2026-04-21)", href: "https://openai.com/index/introducing-chatgpt-images-2-0/" },
      { label: "The new ChatGPT Images is here (gpt-image-1.5, 2025-12-16)", href: "https://openai.com/index/new-chatgpt-images-is-here/" },
      { label: "YouTube Live — Introducing ChatGPT Images 2.0", href: "https://www.youtube.com/live/sWkGomJ3TLI" },
    ],
  },
  {
    title: "가격 / Cookbook",
    links: [
      { label: "OpenAI API Pricing", href: "https://openai.com/api/pricing/" },
      { label: "GPT Image Generation Models Prompting Guide (2026-04-21)", href: "https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide" },
      { label: "Generate images with GPT Image (Cookbook)", href: "https://developers.openai.com/cookbook/examples/generate_images_with_gpt_image" },
    ],
  },
];

export function References() {
  return (
    <section id="references" className="border-b border-surface-border bg-surface-subtle">
      <div className="mx-auto max-w-content px-6 py-20 md:py-24">
        <SectionHeader
          eyebrow="References"
          title="참고 링크 모음"
          description="이 리뷰의 근거가 된 모든 공식 문서·블로그·Cookbook·영상. 하나로 묶어 북마크하기 좋은 레퍼런스 번들."
        />

        <div className="mt-12 grid gap-10 md:grid-cols-2">
          {GROUPS.map((g) => (
            <div key={g.title}>
              <h3 className="text-[13px] font-semibold uppercase tracking-[0.14em] text-brand-gold">
                {g.title}
              </h3>
              <ul className="mt-4 divide-y divide-surface-border rounded-sm border border-surface-border bg-white">
                {g.links.map((l) => (
                  <li key={l.href}>
                    <a
                      href={l.href}
                      target="_blank"
                      rel="noreferrer"
                      className="group flex items-center justify-between gap-4 px-4 py-3 text-[13px] text-brand-gray transition hover:bg-surface-subtle hover:text-brand-red"
                    >
                      <span>{l.label}</span>
                      <svg
                        width="12"
                        height="12"
                        viewBox="0 0 12 12"
                        fill="none"
                        className="shrink-0 opacity-40 transition group-hover:opacity-100"
                        aria-hidden
                      >
                        <path d="M4 2h6v6M10 2L2 10" stroke="currentColor" strokeWidth="1.2" strokeLinecap="round" strokeLinejoin="round" />
                      </svg>
                    </a>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
