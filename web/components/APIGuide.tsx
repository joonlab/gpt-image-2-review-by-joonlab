import { SectionHeader } from "./TLDR";

const PARAMS = [
  { k: "model", v: '"gpt-image-2"', note: "스냅샷 gpt-image-2-2026-04-21" },
  { k: "prompt", v: "string (max 32,000자)", note: "—" },
  { k: "size", v: "임의 해상도", note: "max edge ≤ 3840 · 양변 16 배수 · 장:단 ≤ 3:1" },
  { k: "quality", v: "low / medium / high / auto", note: "기본 auto" },
  { k: "n", v: "1–10", note: "동시 생성 개수" },
  { k: "background", v: "opaque / auto", note: "transparent 미지원" },
  { k: "output_format", v: "png / jpeg / webp", note: "jpeg가 저지연" },
  { k: "partial_images", v: "0–3", note: "SSE 스트리밍 partial 개수 (+100 out tokens/장)" },
];

const BASIC_CODE = `import os, json, base64, requests

r = requests.post(
    "https://api.openai.com/v1/images/generations",
    headers={
        "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}",
        "Content-Type": "application/json",
    },
    data=json.dumps({
        "model": "gpt-image-2",
        "prompt": "A photorealistic portrait of an elderly fisherman at sunrise",
        "size": "1024x1024",
        "quality": "high",
        "n": 1,
        "output_format": "png",
    }),
    timeout=240,
)
r.raise_for_status()
body = r.json()
with open("out.png", "wb") as f:
    f.write(base64.b64decode(body["data"][0]["b64_json"]))`;

const VALIDATE_CODE = `def validate_size(size: str) -> None:
    w, h = map(int, size.lower().split("x"))
    assert max(w, h) <= 3840, "max edge must be <= 3840"
    assert w % 16 == 0 and h % 16 == 0, "both edges must be multiples of 16"
    assert max(w, h) / min(w, h) <= 3, "long:short must be <= 3:1"
    assert 655_360 <= w * h <= 8_294_400, "total pixels out of range"`;

const STREAM_CODE = `from openai import OpenAI
client = OpenAI()
stream = client.responses.create(
    model="gpt-5.4",
    input="A river of white owl feathers through a winter landscape",
    stream=True,
    tools=[{"type": "image_generation", "partial_images": 2}],
)
for event in stream:
    if event.type == "response.image_generation_call.partial_image":
        ...  # 중간 이미지 저장`;

export function APIGuide() {
  return (
    <section id="api" className="border-b border-surface-border">
      <div className="mx-auto max-w-content px-6 py-20 md:py-24">
        <SectionHeader
          eyebrow="Developer guide"
          title="API 사용법 — 5분 안에 첫 요청"
          description="Python + requests 최소 스니펫부터 Responses API 스트리밍까지. 요청 전에 해상도 제약만 통과시키면 됩니다."
        />

        <div className="mt-12 grid gap-10 md:grid-cols-[1.1fr_1fr]">
          <div className="flex flex-col gap-8">
            <CodeBlock title="1) 최소 호출 (Python)" lang="python" code={BASIC_CODE} />
            <CodeBlock title="2) 해상도 검증 헬퍼" lang="python" code={VALIDATE_CODE} />
            <CodeBlock title="3) Responses API 스트리밍" lang="python" code={STREAM_CODE} />
          </div>

          <div>
            <div className="rounded-sm border border-surface-border bg-surface-subtle p-6">
              <h3 className="text-[13px] font-semibold uppercase tracking-[0.14em] text-brand-gold">
                주요 파라미터
              </h3>
              <dl className="mt-4 divide-y divide-surface-border">
                {PARAMS.map((p) => (
                  <div key={p.k} className="py-3">
                    <div className="flex items-center justify-between gap-3">
                      <code className="font-mono text-[13px] text-neutral-900">{p.k}</code>
                      <code className="text-right font-mono text-[11px] text-brand-silver">
                        {p.v}
                      </code>
                    </div>
                    <p className="mt-1 text-[12px] text-brand-gray">{p.note}</p>
                  </div>
                ))}
              </dl>
            </div>

            <div className="mt-6 rounded-sm border border-brand-red/40 bg-white p-6">
              <h4 className="flex items-center gap-2 text-[13px] font-semibold text-brand-red">
                <span className="block h-1.5 w-1.5 rounded-full bg-brand-red" /> 실무 주의사항
              </h4>
              <ul className="mt-3 space-y-2 text-[13px] leading-[1.7] text-brand-gray">
                <li>
                  <strong className="text-neutral-900">Organization Verification 필수</strong> —
                  platform.openai.com에서 조직 인증 완료 후 호출.
                </li>
                <li>
                  Tier 1은 <strong>5 IPM</strong> 제한 — 배치 시 장당 <strong>13초 이상</strong> 간격.
                </li>
                <li>
                  <code className="font-mono text-brand-red">input_fidelity</code> 전달 금지 — gpt-image-2는 항상 high fidelity.
                </li>
                <li>
                  투명 배경 필요하면 <code className="font-mono">gpt-image-1.5</code> 유지.
                </li>
                <li>응답은 항상 base64 반환 (response_format 파라미터 없음).</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

function CodeBlock({
  title,
  lang,
  code,
}: {
  title: string;
  lang: string;
  code: string;
}) {
  return (
    <div className="overflow-hidden rounded-sm border border-surface-border bg-white">
      <div className="flex items-center justify-between border-b border-surface-border bg-surface-subtle px-4 py-2.5">
        <span className="text-[12px] font-semibold tracking-tight text-neutral-900">{title}</span>
        <span className="font-mono text-[10px] uppercase tracking-[0.18em] text-brand-silver">
          {lang}
        </span>
      </div>
      <pre className="overflow-x-auto p-5 text-[12.5px] leading-[1.7] text-neutral-800">
        <code>{code}</code>
      </pre>
    </div>
  );
}
