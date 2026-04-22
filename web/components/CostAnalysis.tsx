import { GALLERY, STATS } from "@/lib/gallery-data";
import { SectionHeader } from "./TLDR";

function avg(arr: number[]) {
  return arr.length ? arr.reduce((a, b) => a + b, 0) / arr.length : 0;
}

const QUALITY_ORDER: ("low" | "medium" | "high")[] = ["low", "medium", "high"];

export function CostAnalysis() {
  const byQuality = QUALITY_ORDER.map((q) => {
    const items = GALLERY.filter((g) => g.quality === q);
    return {
      q,
      count: items.length,
      avgCost: avg(items.map((i) => i.costUsd)),
      avgOut: avg(items.map((i) => i.outputTokens)),
      avgLat: avg(items.map((i) => i.latencyS)),
    };
  });

  const PRICES = [
    { quality: "Low", c1024: 0.006, c1024x1536: 0.005, c1536x1024: 0.005 },
    { quality: "Medium", c1024: 0.053, c1024x1536: 0.041, c1536x1024: 0.041 },
    { quality: "High", c1024: 0.211, c1024x1536: 0.165, c1536x1024: 0.165 },
  ];

  const comparison = ["01_photo_low", "02_photo_medium", "03_photo_high"]
    .map((id) => GALLERY.find((g) => g.id === id))
    .filter((x): x is NonNullable<typeof x> => Boolean(x));

  return (
    <section id="cost" className="border-b border-surface-border bg-surface-subtle">
      <div className="mx-auto max-w-content px-6 py-20 md:py-24">
        <SectionHeader
          eyebrow="Cost & performance"
          title="비용 · 지연 — 실측 집계"
          description="동일 프롬프트에서 Low / Medium / High만 바꾼 직접 비교와, 16장 실행의 품질·해상도별 평균."
        />

        <div className="mt-12 grid gap-10 lg:grid-cols-[1.2fr_1fr]">
          <div>
            <h3 className="text-[13px] font-semibold uppercase tracking-[0.14em] text-brand-gold">
              동일 프롬프트 품질 비교
            </h3>
            <p className="mt-2 text-[13px] text-brand-gray">
              "한국 어부 포트레이트 at sunrise, 35mm film look" — quality만 변경.
            </p>
            <div className="mt-5 grid grid-cols-3 gap-4">
              {comparison.map((g) => (
                <div key={g.id} className="rounded-sm border border-surface-border bg-white p-3">
                  <div
                    className="relative overflow-hidden rounded-sm bg-neutral-100"
                    style={{ aspectRatio: `${g.width} / ${g.height}` }}
                  >
                    {/* eslint-disable-next-line @next/next/no-img-element */}
                    <img
                      src={g.image}
                      alt={g.style}
                      className="h-full w-full object-cover"
                      loading="lazy"
                    />
                  </div>
                  <div className="mt-3 flex items-center justify-between text-[11px]">
                    <span className="font-mono uppercase tracking-widest text-brand-silver">
                      {g.quality}
                    </span>
                    <span className="font-mono text-brand-red">${g.costUsd.toFixed(4)}</span>
                  </div>
                  <div className="mt-1 font-mono text-[10px] text-brand-silver">
                    {g.outputTokens.toLocaleString()} tok · {g.latencyS.toFixed(1)}s
                  </div>
                </div>
              ))}
            </div>

            <h3 className="mt-10 text-[13px] font-semibold uppercase tracking-[0.14em] text-brand-gold">
              Quality별 평균 (실측)
            </h3>
            <div className="mt-4 overflow-hidden rounded-sm border border-surface-border bg-white">
              <table className="w-full text-left text-[13px]">
                <thead className="bg-surface-subtle text-[11px] uppercase tracking-[0.16em] text-brand-silver">
                  <tr>
                    <th className="px-4 py-3 font-medium">Quality</th>
                    <th className="px-4 py-3 text-right font-medium">장수</th>
                    <th className="px-4 py-3 text-right font-medium">평균 비용</th>
                    <th className="px-4 py-3 text-right font-medium">Out tokens</th>
                    <th className="px-4 py-3 text-right font-medium">지연</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-surface-border">
                  {byQuality.map((row) => (
                    <tr key={row.q} className="hover:bg-surface-subtle">
                      <td className="px-4 py-3 font-mono uppercase tracking-widest text-neutral-900">
                        {row.q}
                      </td>
                      <td className="px-4 py-3 text-right">{row.count}</td>
                      <td className="px-4 py-3 text-right font-mono text-brand-red">
                        ${row.avgCost.toFixed(4)}
                      </td>
                      <td className="px-4 py-3 text-right font-mono text-brand-gray">
                        {Math.round(row.avgOut).toLocaleString()}
                      </td>
                      <td className="px-4 py-3 text-right font-mono text-brand-gray">
                        {row.avgLat.toFixed(1)}s
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <div className="mt-6 rounded-sm border border-surface-border bg-white p-5 font-mono text-[12px] text-brand-gray">
              누적 input: {STATS.totalInputTokens.toLocaleString()} tok · output:{" "}
              {STATS.totalOutputTokens.toLocaleString()} tok · <span className="text-brand-red">총 비용 ${STATS.totalCostUsd.toFixed(4)}</span>
            </div>
          </div>

          <div>
            <h3 className="text-[13px] font-semibold uppercase tracking-[0.14em] text-brand-gold">
              공식 가격 — 이미지당 대표 (USD)
            </h3>
            <div className="mt-4 overflow-hidden rounded-sm border border-surface-border bg-white">
              <table className="w-full text-left text-[13px]">
                <thead className="bg-surface-subtle text-[11px] uppercase tracking-[0.16em] text-brand-silver">
                  <tr>
                    <th className="px-4 py-3 font-medium">Quality</th>
                    <th className="px-4 py-3 text-right font-medium">1024²</th>
                    <th className="px-4 py-3 text-right font-medium">1024×1536</th>
                    <th className="px-4 py-3 text-right font-medium">1536×1024</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-surface-border">
                  {PRICES.map((p) => (
                    <tr key={p.quality}>
                      <td className="px-4 py-3 font-semibold">{p.quality}</td>
                      <td className="px-4 py-3 text-right font-mono">${p.c1024.toFixed(3)}</td>
                      <td className="px-4 py-3 text-right font-mono">${p.c1024x1536.toFixed(3)}</td>
                      <td className="px-4 py-3 text-right font-mono">${p.c1536x1024.toFixed(3)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            <p className="mt-3 text-[12px] leading-relaxed text-brand-gray">
              2K 이상(2048²+)은 픽셀 수에 비례해 증가. 이번 실측: <strong>2048×2048 High ≈ $0.43</strong>, <strong>2048×1024 High ≈ $0.14</strong>.
            </p>

            <h3 className="mt-10 text-[13px] font-semibold uppercase tracking-[0.14em] text-brand-gold">
              토큰 단가 (USD / 1M tokens)
            </h3>
            <ul className="mt-4 divide-y divide-surface-border rounded-sm border border-surface-border bg-white text-[13px]">
              {[
                { k: "Text input", v: "$5.00" },
                { k: "Cached text input", v: "$1.25" },
                { k: "Text output", v: "$10.00" },
                { k: "Image input", v: "$8.00" },
                { k: "Cached image input", v: "$2.00" },
                { k: "Image output", v: "$30.00", highlight: true },
              ].map((r) => (
                <li key={r.k} className="flex items-center justify-between px-4 py-3">
                  <span className="text-brand-gray">{r.k}</span>
                  <span
                    className={`font-mono ${r.highlight ? "text-brand-red" : "text-neutral-900"}`}
                  >
                    {r.v}
                  </span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </div>
    </section>
  );
}
