import type { Config } from "tailwindcss";

export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      // === iOS Editorial Typography ===
      fontFamily: {
        // Serif for headlines - editorial authority
        serif: [
          "'New York'",
          "Georgia",
          "'Times New Roman'",
          "'Source Han Serif SC'",
          "'Noto Serif CJK SC'",
          "'Songti SC'",
          "serif",
        ],
        // Sans-serif for body - clarity
        sans: [
          "'SF Pro Text'",
          "-apple-system",
          "BlinkMacSystemFont",
          "'MiSans'",
          "'HarmonyOS Sans'",
          "'PingFang SC'",
          "'Microsoft YaHei'",
          "sans-serif",
        ],
        // Display for UI labels
        display: [
          "'SF Pro Display'",
          "-apple-system",
          "BlinkMacSystemFont",
          "'MiSans'",
          "sans-serif",
        ],
        // Monospace for code/phonetics
        mono: [
          "'SF Mono'",
          "'Menlo'",
          "'Monaco'",
          "'Courier New'",
          "monospace",
        ],
      },

      // === iOS Dynamic Type Scale ===
      fontSize: {
        "ios-large-title": ["34px", { lineHeight: "1.2", letterSpacing: "0" }],
        "ios-title-1": ["28px", { lineHeight: "1.25", letterSpacing: "0" }],
        "ios-title-2": ["22px", { lineHeight: "1.3", letterSpacing: "0" }],
        "ios-title-3": ["20px", { lineHeight: "1.3", letterSpacing: "0" }],
        "ios-body": ["17px", { lineHeight: "1.6", letterSpacing: "0" }],
        "ios-callout": ["16px", { lineHeight: "1.5", letterSpacing: "0" }],
        "ios-subhead": ["15px", { lineHeight: "1.4", letterSpacing: "0" }],
        "ios-footnote": ["13px", { lineHeight: "1.4", letterSpacing: "0" }],
        "ios-caption": ["12px", { lineHeight: "1.3", letterSpacing: "0" }],
      },

      fontWeight: {
        regular: "400",
        medium: "500",
        semibold: "600",
        bold: "700",
      },

      // === iOS Color Palette ===
      colors: {
        // Backgrounds
        "ios-bg": {
          primary: "#FFFFFF",
          secondary: "#F8F8F8",
          tertiary: "#EEEEEC",
        },
        // Text
        "ios-text": {
          primary: "#1C1C1E",
          secondary: "#3A3A3C",
          tertiary: "#8E8E93",
          quaternary: "#C7C7CC",
        },
        // Accents (restrained)
        "ios-accent": {
          DEFAULT: "#007AFF",
          secondary: "#5856D6",
        },
        // Separators
        "ios-separator": {
          DEFAULT: "#E5E5EA",
          strong: "#C6C6C8",
        },
        // Semantic
        "ios-overlay": "rgba(0,0,0,0.04)",
        "ios-highlight": "#FFF3CD",
      },

      // === Spacing ===
      spacing: {
        "ios-xs": "8px",
        "ios-sm": "16px",
        "ios-md": "24px",
        "ios-lg": "40px",
        "ios-xl": "64px",
      },

      // === Max Widths ===
      maxWidth: {
        "reading": "680px",
        "content": "960px",
      },

      // === Line Heights ===
      lineHeight: {
        "ios-tight": "1.2",
        "ios-normal": "1.5",
        "ios-relaxed": "1.6",
        "ios-reading": "1.75",
      },

      // === Border Radius ===
      borderRadius: {
        "ios": "4px",
        "ios-none": "0px",
      },

      // === Letter Spacing ===
      letterSpacing: {
        "ios-tight": "0",
        "ios-normal": "0",
        "ios-label": "0.08em",
        "ios-upper": "0.1em",
      },
    },
  },
  plugins: [],
} satisfies Config;
