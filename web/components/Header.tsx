import Image from "next/image";
import Link from "next/link";

const NAV = [
  { href: "#tldr", label: "TL;DR" },
  { href: "#features", label: "기능" },
  { href: "#gallery", label: "갤러리" },
  { href: "#api", label: "API 가이드" },
  { href: "#cost", label: "비용" },
  { href: "#references", label: "References" },
];

export function Header() {
  return (
    <header className="sticky top-0 z-40 w-full border-b border-surface-border bg-white/80 backdrop-blur">
      <div className="mx-auto flex h-16 max-w-content items-center justify-between px-6">
        <Link href="#top" className="flex items-center gap-3" aria-label="JoonLab 홈으로">
          <Image
            src="/logo.png"
            alt="JoonLab"
            width={32}
            height={32}
            priority
            className="h-8 w-8 object-contain"
          />
          <span className="text-[15px] font-semibold tracking-tight">JoonLab</span>
          <span className="hidden text-xs font-medium text-brand-silver sm:inline">
            · gpt-image-2 리뷰
          </span>
        </Link>
        <nav className="hidden items-center gap-6 md:flex" aria-label="페이지 내비게이션">
          {NAV.map((n) => (
            <a
              key={n.href}
              href={n.href}
              className="text-[13px] text-brand-gray transition hover:text-brand-red"
            >
              {n.label}
            </a>
          ))}
        </nav>
        <a
          href="https://github.com/joonlab/gpt-image-2-review-by-joonlab"
          target="_blank"
          rel="noreferrer"
          className="rounded-full border border-surface-border px-4 py-1.5 text-[12px] font-medium text-brand-gray transition hover:border-brand-red hover:text-brand-red"
        >
          GitHub
        </a>
      </div>
    </header>
  );
}
