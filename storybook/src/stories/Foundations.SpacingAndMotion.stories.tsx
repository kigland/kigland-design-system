import * as React from "react";
import type { Meta, StoryObj } from "@storybook/react-vite";
import { tokens } from "@kigland/design-tokens";
import { Button } from "@/components/ui/button";

const meta: Meta = {
  title: "Foundations/Spacing, Borders & Motion",
  parameters: { layout: "padded" },
};
export default meta;

export const ScaleAndMotion: StoryObj = {
  render: () => {
    const [active, setActive] = React.useState(false);
    return (
      <div className="mx-auto max-w-4xl space-y-10">
        <section className="space-y-3">
          <h2 className="text-sm font-bold uppercase tracking-[0.12em] text-[var(--kig-text-secondary)]">
            Unified Spacing Scale (4 / 12 / 24 / 48 / 80 / 128 px)
          </h2>
          <div className="space-y-3 border border-[var(--kig-line-subtle)] bg-[var(--kig-bg-surface)] p-6">
            {Object.entries(tokens.space).map(([step, val]) => (
              <div key={step} className="flex items-center gap-4">
                <code className="w-32 shrink-0 font-mono text-xs text-[var(--kig-text-muted)]">
                  --kig-space-{step}
                </code>
                <div className="h-5 bg-[var(--kig-accent-fill)]" style={{ width: val }} />
                <span className="font-mono text-xs tabular-nums text-[var(--kig-text-secondary)]">{val}</span>
              </div>
            ))}
          </div>
        </section>

        <section className="space-y-3">
          <h2 className="text-sm font-bold uppercase tracking-[0.12em] text-[var(--kig-text-secondary)]">
            Border Hierarchy &amp; 0 px Geometry
          </h2>
          <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
            {[
              ["line.subtle", "var(--kig-line-subtle)", "Card & table hairlines"],
              ["line.default", "var(--kig-line-default)", "Inputs & secondary buttons"],
              ["line.strong", "var(--kig-line-strong)", "Hover borders (>= 3:1)"],
              ["line.accent", "var(--kig-line-accent)", "Selected / focal anchor"],
            ].map(([name, cssVar, desc]) => (
              <div
                key={name}
                className="bg-[var(--kig-bg-surface)] p-4"
                style={{ border: `1px solid ${cssVar}` }}
              >
                <p className="font-mono text-xs font-bold">{name}</p>
                <p className="mt-1 text-xs text-[var(--kig-text-muted)]">{desc}</p>
              </div>
            ))}
          </div>
        </section>

        <section className="space-y-3">
          <div className="flex items-center justify-between">
            <h2 className="text-sm font-bold uppercase tracking-[0.12em] text-[var(--kig-text-secondary)]">
              Motion Tokens (prefers-reduced-motion safe)
            </h2>
            <Button variant="secondary" size="sm" onClick={() => setActive((v) => !v)}>
              Trigger Easing
            </Button>
          </div>
          <div className="space-y-3 border border-[var(--kig-line-subtle)] bg-[var(--kig-bg-surface)] p-6">
            {(["fast", "normal", "slow"] as const).map((k) => (
              <div key={k} className="space-y-1.5">
                <div className="flex justify-between font-mono text-xs text-[var(--kig-text-muted)]">
                  <span>--kig-duration-{k}</span>
                  <span>{tokens.motion.duration[k]} · {tokens.motion.easing.standard}</span>
                </div>
                <div className="h-3 w-full bg-[var(--kig-bg-inset)] p-0.5">
                  <div
                    className="h-full w-16 bg-[var(--kig-accent-fill)]"
                    style={{
                      transform: active ? "translateX(260px)" : "translateX(0px)",
                      transition: `transform ${tokens.motion.duration[k]} ${tokens.motion.easing.standard}`,
                    }}
                  />
                </div>
              </div>
            ))}
          </div>
        </section>
      </div>
    );
  },
};
