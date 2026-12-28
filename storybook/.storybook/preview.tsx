import * as React from "react";
import type { Preview } from "@storybook/react-vite";
import "../src/styles/storybook.css";

export const parameters = {
  layout: "padded",
  controls: {
    matchers: {
      color: /(background|color)$/i,
      date: /Date$/i,
    },
  },
  a11y: {
    test: "todo",
  },
  options: {
    storySort: {
      order: ["Welcome", "Foundations", "UI", "Blocks"],
    },
  },
};

const preview: Preview = {
  globalTypes: {
    theme: {
      description: "KIGLAND Theme Mode",
      toolbar: {
        title: "Theme",
        icon: "contrast",
        items: [
          { value: "light", title: "Light (#F2F2F4 — Reports / Web)" },
          { value: "dark", title: "Dark (#08080A — Decks / Hero)" },
        ],
        dynamicTitle: true,
      },
    },
  },
  initialGlobals: {
    theme: "light",
  },
  parameters,
  decorators: [
    (Story, context) => {
      const theme = (context.globals.theme as "light" | "dark") || "light";
      React.useEffect(() => {
        const root = document.documentElement;
        root.setAttribute("data-theme", theme);
        root.classList.toggle("dark", theme === "dark");
        root.classList.toggle("light", theme === "light");
      }, [theme]);

      return (
        <div
          data-theme={theme}
          className={`${theme === "dark" ? "dark" : "light"} min-h-[120px] bg-[var(--kig-bg-canvas)] text-[var(--kig-text-primary)] p-6 transition-colors`}
        >
          <Story />
        </div>
      );
    },
  ],
};

export default preview;
