import * as React from "react";
import type { Meta, StoryObj } from "@storybook/react-vite";
import { darkTheme, lightTheme } from "@kigland/design-tokens";
import { InstallBar } from "../components/InstallBar";

const meta: Meta = {
  title: "Foundations/Colors & Contrast",
  parameters: { layout: "padded" },
};
export default meta;

const GROUPS: { title: string; keys: (keyof typeof lightTheme)[] }[] = [
  {
    title: "Surfaces & Text",
    keys: ["bg.canvas", "bg.surface", "bg.inset", "text.primary", "text.secondary", "text.muted"],
  },
  {
    title: "Brand Accent (Magenta <= 8% Area)",
    keys: ["accent.fill", "accent.on-fill", "accent.text", "accent.soft"],
  },
  {
    title: "Interactive States (WCAG AA Hover & Active)",
    keys: [
      "interactive.primary.bg",
      "interactive.primary.bg-hover",
      "interactive.primary.bg-active",
      "interactive.secondary.bg",
      "interactive.secondary.bg-hover",
      "interactive.secondary.bg-active",
      "interactive.disabled.bg",
      "interactive.disabled.text",
    ],
  },
  {
    title: "Borders & Keyboard Focus",
    keys: ["line.subtle", "line.default", "line.strong", "line.accent", "focus.ring"],
  },
  {
    title: "Semantic Status Pairs & Charts",
    keys: [
      "state.success.text",
      "state.success.bg",
      "state.warning.text",
      "state.warning.bg",
      "state.error.text",
      "state.error.bg",
      "state.info.text",
      "state.info.bg",
      "chart.focus",
      "chart.primary",
      "chart.base",
      "chart.axis",
    ],
  },
];

function SwatchGrid({ themeName }: { themeName: "light" | "dark" }) {
  const palette = themeName === "dark" ? darkTheme : lightTheme;
  const [copiedKey, setCopiedKey] = React.useState<string | null>(null);

  const copyVar = (k: string) => {
    const cssVar = `var(--kig-${k.replaceAll(".", "-")})`;
    navigator.clipboard?.writeText(cssVar);
    setCopiedKey(k);
    setTimeout(() => setCopiedKey(null), 1200);
  };

  return (
    <div className="mx-auto max-w-5xl space-y-8">
      <InstallBar item="theme" />
      <p className="text-sm text-[var(--kig-text-secondary)]">
        Switch the top toolbar <strong>Theme</strong> toggle between Light (<code>#F2F2F4</code>) and Dark (<code>#08080A</code>). Click any swatch to copy its CSS variable.
      </p>
      {GROUPS.map((g) => (
        <section key={g.title} className="space-y-3">
          <h2 className="text-sm font-bold uppercase tracking-[0.12em] text-[var(--kig-text-secondary)]">
            {g.title}
          </h2>
          <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">
            {g.keys.map((k) => {
              const hex = palette[k];
              const cssName = `--kig-${k.replaceAll(".", "-")}`;
              return (
                <button
                  key={k}
                  type="button"
                  onClick={() => copyVar(k)}
                  className="group flex cursor-pointer items-center gap-3 border border-[var(--kig-line-subtle)] bg-[var(--kig-bg-surface)] p-3 text-left transition-colors hover:border-[var(--kig-line-strong)] focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[var(--kig-focus-ring)]"
                >
                  <span
                    className="size-10 shrink-0 border border-[var(--kig-line-default)]"
                    style={{ backgroundColor: hex }}
                  />
                  <span className="min-w-0 flex-1">
                    <span className="block truncate font-mono text-xs font-bold text-[var(--kig-text-primary)]">
                      {copiedKey === k ? "Copied!" : k}
                    </span>
                    <span className="block truncate font-mono text-[11px] text-[var(--kig-text-muted)]">
                      {hex} · {cssName}
                    </span>
                  </span>
                </button>
              );
            })}
          </div>
        </section>
      ))}
    </div>
  );
}

export const AllTokens: StoryObj = {
  render: (_args, context) => (
    <SwatchGrid themeName={(context.globals.theme as "light" | "dark") || "light"} />
  ),
};
