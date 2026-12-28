import path from "node:path";
import { fileURLToPath } from "node:url";
import tailwindcss from "@tailwindcss/vite";
import type { StorybookConfig } from "@storybook/react-vite";

const dirname = path.dirname(fileURLToPath(import.meta.url));
const storybookRoot = path.resolve(dirname, "..");
const repoRoot = path.resolve(dirname, "../..");

const config: StorybookConfig = {
  stories: ["../src/stories/**/*.stories.@(ts|tsx)"],
  addons: ["@storybook/addon-docs", "@storybook/addon-a11y"],
  framework: {
    name: "@storybook/react-vite",
    options: {},
  },
  staticDirs: [
    { from: "../../logos", to: "/logos" },
    { from: "../../art", to: "/art" },
    { from: "../static", to: "/" },
    { from: "../../public", to: "/" },
  ],
  viteFinal: async (viteConfig) => {
    viteConfig.plugins = [...(viteConfig.plugins ?? []), tailwindcss()];
    const nm = (pkg: string) => path.join(storybookRoot, "node_modules", pkg);
    viteConfig.resolve = {
      ...(viteConfig.resolve ?? {}),
      alias: {
        ...(viteConfig.resolve?.alias ?? {}),
        "@/components/ui": path.join(repoRoot, "registry/kigland/ui"),
        "@/components/blocks": path.join(repoRoot, "registry/kigland/blocks"),
        "@/lib": path.join(repoRoot, "registry/kigland/lib"),
        "@kigland/design-tokens": path.join(repoRoot, "tokens/kigland.tokens.mjs"),
        "class-variance-authority": nm("class-variance-authority"),
        "clsx": nm("clsx"),
        "tailwind-merge": nm("tailwind-merge"),
        "lucide-react": nm("lucide-react"),
      },
    };
    viteConfig.server = {
      ...(viteConfig.server ?? {}),
      fs: {
        allow: [repoRoot],
      },
    };
    return viteConfig;
  },
};

export default config;
