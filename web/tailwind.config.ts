import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{ts,tsx}",
    "./components/**/*.{ts,tsx}",
    "./lib/**/*.{ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        brand: {
          red: "#A50034",
          gray: "#6B6B6B",
          silver: "#8A8D8F",
          gold: "#85714D",
        },
        surface: {
          DEFAULT: "#FFFFFF",
          subtle: "#FAFAFA",
          muted: "#F4F4F5",
          border: "#EAEAEA",
        },
      },
      fontFamily: {
        sans: [
          "Pretendard Variable",
          "Pretendard",
          "-apple-system",
          "BlinkMacSystemFont",
          "system-ui",
          "Roboto",
          "Helvetica Neue",
          "Segoe UI",
          "sans-serif",
        ],
        serif: [
          "'Noto Serif KR'",
          "Georgia",
          "'Times New Roman'",
          "serif",
        ],
        mono: [
          "'JetBrains Mono'",
          "Menlo",
          "Monaco",
          "Consolas",
          "'Liberation Mono'",
          "monospace",
        ],
      },
      letterSpacing: {
        tightest: "-0.04em",
      },
      maxWidth: {
        content: "72rem",
      },
      boxShadow: {
        card: "0 1px 2px rgba(16,24,40,0.04), 0 4px 16px rgba(16,24,40,0.04)",
        "card-hover":
          "0 2px 4px rgba(16,24,40,0.06), 0 12px 28px rgba(16,24,40,0.10)",
      },
    },
  },
  plugins: [],
};

export default config;
