"use client";

import Image from "next/image";
import { useCallback, useEffect, useMemo, useState } from "react";
import { GALLERY, type GalleryItem } from "@/lib/gallery-data";
import { SectionHeader } from "./TLDR";

const CATEGORIES = ["전체", "실사", "일러스트", "포스터", "텍스트"] as const;
type Cat = (typeof CATEGORIES)[number];

const CAT_BADGE: Record<string, string> = {
  실사: "bg-brand-red/10 text-brand-red",
  일러스트: "bg-brand-gold/10 text-brand-gold",
  포스터: "bg-neutral-900/5 text-neutral-900",
  텍스트: "bg-brand-silver/10 text-brand-silver",
};

function formatUsd(n: number) {
  return `$${n.toFixed(4)}`;
}

export function Gallery() {
  const [cat, setCat] = useState<Cat>("전체");
  const [openIdx, setOpenIdx] = useState<number | null>(null);

  const items = useMemo(() => {
    if (cat === "전체") return GALLERY;
    return GALLERY.filter((g) => g.category === cat);
  }, [cat]);

  const open = useCallback((g: GalleryItem) => {
    const i = GALLERY.findIndex((x) => x.id === g.id);
    setOpenIdx(i >= 0 ? i : null);
  }, []);

  const close = useCallback(() => setOpenIdx(null), []);
  const prev = useCallback(
    () => setOpenIdx((i) => (i === null ? null : (i - 1 + GALLERY.length) % GALLERY.length)),
    [],
  );
  const next = useCallback(
    () => setOpenIdx((i) => (i === null ? null : (i + 1) % GALLERY.length)),
    [],
  );

  useEffect(() => {
    if (openIdx === null) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") close();
      if (e.key === "ArrowLeft") prev();
      if (e.key === "ArrowRight") next();
    };
    window.addEventListener("keydown", onKey);
    document.body.style.overflow = "hidden";
    return () => {
      window.removeEventListener("keydown", onKey);
      document.body.style.overflow = "";
    };
  }, [openIdx, close, prev, next]);

  return (
    <section id="gallery" className="border-b border-surface-border bg-surface-subtle">
      <div className="mx-auto max-w-content px-6 py-20 md:py-24">
        <SectionHeader
          eyebrow="Gallery · 16 tests"
          title="카테고리별 실측 결과"
          description="모든 이미지는 gpt-image-2 API로 직접 생성했습니다. 각 카드를 클릭하면 프롬프트·파라미터·실측 비용을 확인할 수 있습니다."
        />

        <div className="mt-10 flex flex-wrap items-center gap-2">
          {CATEGORIES.map((c) => (
            <button
              key={c}
              onClick={() => setCat(c)}
              className={`rounded-full border px-4 py-1.5 text-[12px] font-medium transition ${
                cat === c
                  ? "border-neutral-900 bg-neutral-900 text-white"
                  : "border-surface-border bg-white text-brand-gray hover:border-brand-red hover:text-brand-red"
              }`}
            >
              {c}
              {c !== "전체" ? (
                <span className="ml-1.5 text-[11px] opacity-60">
                  {GALLERY.filter((g) => g.category === c).length}
                </span>
              ) : (
                <span className="ml-1.5 text-[11px] opacity-60">{GALLERY.length}</span>
              )}
            </button>
          ))}
        </div>

        <div className="mt-8 grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {items.map((g) => (
            <button
              key={g.id}
              onClick={() => open(g)}
              className="group flex flex-col overflow-hidden rounded-sm border border-surface-border bg-white text-left shadow-card transition hover:-translate-y-0.5 hover:shadow-card-hover"
            >
              <div
                className="relative w-full overflow-hidden bg-neutral-100"
                style={{ aspectRatio: `${g.width} / ${g.height}` }}
              >
                <Image
                  src={g.image}
                  alt={g.style}
                  fill
                  sizes="(min-width: 1024px) 340px, (min-width: 640px) 50vw, 100vw"
                  className="object-cover transition duration-500 group-hover:scale-[1.02]"
                />
              </div>
              <div className="flex flex-1 flex-col gap-3 p-5">
                <div className="flex items-center justify-between">
                  <span
                    className={`rounded-full px-2.5 py-1 text-[11px] font-medium ${CAT_BADGE[g.category] ?? ""}`}
                  >
                    {g.category}
                  </span>
                  <span className="font-mono text-[11px] text-brand-silver">
                    {g.size} · {g.quality}
                  </span>
                </div>
                <h3 className="text-[15px] font-semibold tracking-tight text-neutral-900">
                  {g.style}
                </h3>
                <div className="mt-auto flex items-center justify-between pt-3 text-[12px] text-brand-gray">
                  <span className="font-mono text-brand-gold">{formatUsd(g.costUsd)}</span>
                  <span>{g.latencyS.toFixed(1)}s</span>
                </div>
              </div>
            </button>
          ))}
        </div>
      </div>

      {openIdx !== null ? (
        <Lightbox
          item={GALLERY[openIdx]}
          onClose={close}
          onPrev={prev}
          onNext={next}
          index={openIdx}
          total={GALLERY.length}
        />
      ) : null}
    </section>
  );
}

function Lightbox({
  item,
  onClose,
  onPrev,
  onNext,
  index,
  total,
}: {
  item: GalleryItem;
  onClose: () => void;
  onPrev: () => void;
  onNext: () => void;
  index: number;
  total: number;
}) {
  return (
    <div
      role="dialog"
      aria-modal="true"
      className="fixed inset-0 z-50 flex items-center justify-center bg-black/85 p-4 backdrop-blur"
      onClick={onClose}
    >
      <button
        onClick={onClose}
        aria-label="닫기"
        className="absolute right-4 top-4 rounded-full bg-white/10 p-2 text-white/80 transition hover:bg-white/20"
      >
        <svg width="18" height="18" viewBox="0 0 18 18" fill="none" aria-hidden>
          <path d="M4 4l10 10M14 4L4 14" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" />
        </svg>
      </button>
      <button
        onClick={(e) => {
          e.stopPropagation();
          onPrev();
        }}
        aria-label="이전"
        className="absolute left-2 top-1/2 -translate-y-1/2 rounded-full bg-white/10 p-3 text-white/80 transition hover:bg-white/20 md:left-4"
      >
        <svg width="18" height="18" viewBox="0 0 18 18" fill="none" aria-hidden>
          <path d="M12 2L4 9l8 7" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round" />
        </svg>
      </button>
      <button
        onClick={(e) => {
          e.stopPropagation();
          onNext();
        }}
        aria-label="다음"
        className="absolute right-2 top-1/2 -translate-y-1/2 rounded-full bg-white/10 p-3 text-white/80 transition hover:bg-white/20 md:right-4"
      >
        <svg width="18" height="18" viewBox="0 0 18 18" fill="none" aria-hidden>
          <path d="M6 2l8 7-8 7" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round" />
        </svg>
      </button>

      <div
        className="flex h-full max-h-[92vh] w-full max-w-6xl flex-col overflow-hidden rounded-sm bg-white md:flex-row"
        onClick={(e) => e.stopPropagation()}
      >
        <div
          className="relative flex-1 bg-black"
          style={{ minHeight: "40vh" }}
        >
          <Image
            src={item.image}
            alt={item.style}
            fill
            sizes="(min-width: 768px) 66vw, 100vw"
            className="object-contain"
            priority
          />
          <div className="absolute bottom-2 left-2 rounded bg-black/50 px-2 py-1 font-mono text-[11px] text-white/80">
            {index + 1} / {total}
          </div>
        </div>
        <div className="w-full overflow-y-auto bg-white p-6 md:w-[360px] md:p-7">
          <div className="text-[11px] uppercase tracking-[0.16em] text-brand-gold">
            {item.category}
          </div>
          <h3 className="mt-1 font-serif text-2xl font-light tracking-tight text-neutral-900">
            {item.style}
          </h3>
          <dl className="mt-5 grid grid-cols-2 gap-3 text-[12px]">
            <Meta k="ID" v={item.id} mono />
            <Meta k="Size" v={item.size} mono />
            <Meta k="Quality" v={item.quality} mono />
            <Meta k="Latency" v={`${item.latencyS.toFixed(1)}s`} mono />
            <Meta k="Cost" v={formatUsd(item.costUsd)} mono highlight />
            <Meta k="Out tokens" v={item.outputTokens.toLocaleString()} mono />
          </dl>
          <div className="mt-6">
            <div className="text-[11px] uppercase tracking-[0.16em] text-brand-silver">Prompt</div>
            <p className="mt-2 whitespace-pre-wrap rounded-sm bg-surface-muted p-3 font-mono text-[12px] leading-[1.6] text-neutral-800">
              {item.prompt}
            </p>
          </div>
          {item.revisedPrompt ? (
            <details className="mt-4 rounded-sm border border-surface-border">
              <summary className="cursor-pointer p-3 text-[11px] uppercase tracking-[0.16em] text-brand-silver">
                Revised prompt (서버 리비전)
              </summary>
              <p className="whitespace-pre-wrap p-3 pt-0 font-mono text-[12px] leading-[1.6] text-brand-gray">
                {item.revisedPrompt}
              </p>
            </details>
          ) : null}
        </div>
      </div>
    </div>
  );
}

function Meta({
  k,
  v,
  mono,
  highlight,
}: {
  k: string;
  v: string;
  mono?: boolean;
  highlight?: boolean;
}) {
  return (
    <div>
      <dt className="text-[10px] uppercase tracking-[0.14em] text-brand-silver">{k}</dt>
      <dd
        className={`mt-1 ${mono ? "font-mono" : ""} ${highlight ? "text-brand-red" : "text-neutral-900"}`}
      >
        {v}
      </dd>
    </div>
  );
}
