import Image from "next/image";

export function Footer() {
  return (
    <footer className="border-t border-surface-border bg-white">
      <div className="mx-auto flex max-w-content flex-col items-start gap-6 px-6 py-10 md:flex-row md:items-center md:justify-between">
        <div className="flex items-center gap-3">
          <Image src="/logo.png" alt="JoonLab" width={28} height={28} className="h-7 w-7 object-contain" />
          <div className="flex flex-col">
            <span className="text-[14px] font-semibold tracking-tight text-neutral-900">JoonLab</span>
            <span className="text-[11px] text-brand-silver">© 2026 · AI 강의 · 컨설팅 · 개발</span>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-6 text-[12px]">
          <a
            href="https://github.com/joonlab/gpt-image-2-review-by-joonlab"
            target="_blank"
            rel="noreferrer"
            className="text-brand-gray transition hover:text-brand-red"
          >
            GitHub 소스
          </a>
          <a
            href="https://platform.openai.com/docs/models/gpt-image-2"
            target="_blank"
            rel="noreferrer"
            className="text-brand-gray transition hover:text-brand-red"
          >
            공식 문서
          </a>
          <span className="text-brand-silver">
            2026-04-22 작성 · 실측 예산 <span className="font-mono text-brand-gold">$2.36</span>
          </span>
        </div>
      </div>
    </footer>
  );
}
