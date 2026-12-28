import * as React from "react";
import type { Meta, StoryObj } from "@storybook/react-vite";
import { tokens } from "@kigland/design-tokens";

const meta: Meta = {
  title: "Foundations/Typography",
  parameters: { layout: "padded" },
};
export default meta;

export const TypeScale: StoryObj = {
  render: () => (
    <div className="mx-auto max-w-4xl space-y-10">
      <section className="space-y-4">
        <p className="text-xs font-medium uppercase tracking-[0.12em] text-[var(--kig-accent-text)]">
          FONT FAMILIES · SIL OFL
        </p>
        <div className="grid grid-cols-1 gap-4 md:grid-cols-3">
          <div className="border border-[var(--kig-line-subtle)] bg-[var(--kig-bg-surface)] p-5">
            <p className="font-mono text-xs text-[var(--kig-text-muted)]">--kig-font-cn</p>
            <p className="mt-2 text-2xl font-bold">重现角色，成就愉悦</p>
            <p className="mt-1 text-xs text-[var(--kig-text-secondary)]">Noto Sans SC · Max weight 700</p>
          </div>
          <div className="border border-[var(--kig-line-subtle)] bg-[var(--kig-bg-surface)] p-5">
            <p className="font-mono text-xs text-[var(--kig-text-muted)]">--kig-font-latin</p>
            <p className="mt-2 text-2xl font-bold tabular-nums">KIGLAND 4.72:1</p>
            <p className="mt-1 text-xs text-[var(--kig-text-secondary)]">Outfit · Latin &amp; tabular numerals</p>
          </div>
          <div className="border border-[var(--kig-line-subtle)] bg-[var(--kig-bg-surface)] p-5">
            <p className="font-mono text-xs text-[var(--kig-text-muted)]">--kig-font-mono</p>
            <p className="mt-2 font-mono text-lg font-medium">KL-MASK-01</p>
            <p className="mt-1 text-xs text-[var(--kig-text-secondary)]">Monospace · SKUs, tokens, code</p>
          </div>
        </div>
      </section>

      <section className="space-y-4">
        <p className="text-xs font-medium uppercase tracking-[0.12em] text-[var(--kig-text-muted)]">
          WEB / REPORT COMPOSITE ROLES (W3C DTCG $type: &quot;typography&quot;)
        </p>
        <div className="divide-y divide-[var(--kig-line-subtle)] border border-[var(--kig-line-subtle)] bg-[var(--kig-bg-surface)]">
          {Object.entries(tokens.typography.web).map(([role, spec]) => (
            <div key={role} className="flex flex-col gap-2 p-5 md:flex-row md:items-baseline md:justify-between">
              <div className="md:max-w-[680px]">
                <p
                  style={{
                    fontSize: spec.fontSize,
                    fontWeight: spec.fontWeight,
                    lineHeight: spec.lineHeight,
                    letterSpacing: spec.letterSpacing,
                  }}
                >
                  {role === "h1" && "偶域 KIGLAND — Editorial Heading 1"}
                  {role === "h2" && "Section Subheading — 主题与配色"}
                  {role === "body" &&
                    "Long-form web body copy uses 17 px at 1.65 line-height with a maximum measure of 680 px for sustained readability."}
                  {role === "footnote" && "Source: KIGLAND Design System v1.3.0 · Caption & metadata role (14 px)."}
                </p>
              </div>
              <code className="shrink-0 font-mono text-xs text-[var(--kig-text-muted)]">
                web.{role} · {spec.fontSize} / {spec.fontWeight} / lh {spec.lineHeight}
              </code>
            </div>
          ))}
        </div>
      </section>
    </div>
  ),
};
