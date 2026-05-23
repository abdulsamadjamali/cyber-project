/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        void: "#070b12",
        panel: "#0e1522",
        panelSoft: "#121c2b",
        cyber: "#19f6c7",
        amber: "#f7c948",
        danger: "#ff5c7a",
      },
      boxShadow: {
        glow: "0 0 30px rgba(25, 246, 199, 0.16)",
      },
      fontFamily: {
        sans: ["Inter", "ui-sans-serif", "system-ui", "sans-serif"],
        mono: ["JetBrains Mono", "ui-monospace", "SFMono-Regular", "monospace"],
      },
    },
  },
  plugins: [],
};
