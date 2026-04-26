import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}", "./lib/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#17201a",
        moss: "#52644f",
        clay: "#b45f3c",
        mint: "#dbe8dc",
        paper: "#f7f5ef"
      },
      boxShadow: {
        soft: "0 16px 40px rgba(23, 32, 26, 0.08)"
      }
    }
  },
  plugins: [],
};

export default config;

