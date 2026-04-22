import type { Metadata, Viewport } from "next";
import "./globals.css";

export const metadata: Metadata = {
  metadataBase: new URL("https://gpt-image-2-review-by-joonlab.vercel.app"),
  title: "gpt-image-2 리뷰 & API 가이드 · JoonLab",
  description:
    "OpenAI가 2026-04-21 공개한 gpt-image-2 (ChatGPT Images 2.0)를 API로 직접 호출해 16장 실사·일러스트·포스터·타이포그래피 테스트. 공식 문서·라이브 전사·실측 비용을 한 페이지에 정리한 리뷰와 API 가이드.",
  keywords: [
    "gpt-image-2",
    "ChatGPT Images 2.0",
    "OpenAI",
    "이미지 생성",
    "Image Generation API",
    "JoonLab",
    "튜토리얼",
  ],
  authors: [{ name: "JoonLab" }],
  openGraph: {
    title: "gpt-image-2 리뷰 & API 가이드",
    description:
      "16장 실측 테스트로 본 OpenAI gpt-image-2. 공식 문서·라이브·비용·프롬프트를 한 페이지에.",
    url: "https://gpt-image-2-review-by-joonlab.vercel.app",
    siteName: "JoonLab",
    locale: "ko_KR",
    type: "article",
    images: [
      {
        url: "/gallery/12_poster_2k_square.webp",
        width: 2048,
        height: 2048,
        alt: "gpt-image-2로 생성한 2K 전시 포스터",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: "gpt-image-2 리뷰 & API 가이드",
    description: "16장 실측 테스트로 본 OpenAI gpt-image-2.",
    images: ["/gallery/12_poster_2k_square.webp"],
  },
  robots: { index: true, follow: true },
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  themeColor: "#ffffff",
};

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="ko">
      <body className="font-sans text-[15px] leading-[1.7] text-neutral-900">
        {children}
      </body>
    </html>
  );
}
