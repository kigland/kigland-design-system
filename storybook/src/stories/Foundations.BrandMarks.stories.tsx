import * as React from "react";
import type { Meta, StoryObj } from "@storybook/react-vite";
import { Badge } from "@/components/ui/badge";

const meta: Meta = {
  title: "Foundations/Brand Marks",
  parameters: { layout: "padded" },
};
export default meta;

const MARKS = [
  { file: "logo-mark-white.svg", label: "Icon Mark (Dark)", surface: "dark", mono: false },
  { file: "logo-mark-black.svg", label: "Icon Mark (Light)", surface: "light", mono: false },
  { file: "logo-mark-mono-white.svg", label: "Icon Mono (White)", surface: "dark", mono: true },
  { file: "logo-mark-mono-black.svg", label: "Icon Mono (Black)", surface: "light", mono: true },
  { file: "logo-lockup.svg", label: "Product Lockup (Dark)", surface: "dark", mono: false },
  { file: "logo-lockup-dark.svg", label: "Product Lockup (Light)", surface: "light", mono: false },
  { file: "KIGLAND-fold-white.svg", label: "Horizontal Lockup (Dark)", surface: "dark", mono: false },
  { file: "KIGLAND-card-dark.svg", label: "Horizontal Lockup (Light)", surface: "light", mono: false },
  { file: "KIGLAND-fold-mono-white.svg", label: "Horizontal Mono (White)", surface: "dark", mono: true },
  { file: "KIGLAND-card-mono-black.svg", label: "Horizontal Mono (Black)", surface: "light", mono: true },
  { file: "OPENDOLL-white.svg", label: "Company Endorsement (Dark)", surface: "dark", mono: false },
  { file: "OPENDOLL-ink.svg", label: "Company Endorsement (Light)", surface: "light", mono: false },
  { file: "OPENDOLL-mono-white.svg", label: "Company Mono (White)", surface: "dark", mono: true },
  { file: "OPENDOLL-mono-black.svg", label: "Company Mono (Black)", surface: "light", mono: true },
  { file: "favicon.svg", label: "Web Favicon (512x512)", surface: "light", mono: false },
];

export const OfficialInventory: StoryObj = {
  render: () => {
    const [showClearSpace, setShowClearSpace] = React.useState(false);
    return (
      <div className="mx-auto max-w-5xl space-y-6">
        <div className="flex flex-wrap items-center justify-between gap-4 border border-[var(--kig-line-subtle)] bg-[var(--kig-bg-surface)] p-4">
          <p className="text-sm text-[var(--kig-text-secondary)]">
            All official SVG marks use outlined paths. Single-color crafts (foil, laser, silkscreen, embroidery) must use <code>*-mono-*.svg</code> (zero opacity).
          </p>
          <label className="inline-flex cursor-pointer items-center gap-2 text-xs font-medium">
            <input
              type="checkbox"
              checked={showClearSpace}
              onChange={(e) => setShowClearSpace(e.target.checked)}
              className="accent-[var(--kig-accent-fill)]"
            />
            Show H/4 Clear-Space Guide
          </label>
        </div>

        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {MARKS.map((m) => (
            <div key={m.file} className="border border-[var(--kig-line-subtle)] bg-[var(--kig-bg-surface)]">
              <div
                className="flex h-32 items-center justify-center p-6"
                style={{ backgroundColor: m.surface === "dark" ? "#08080A" : "#FFFFFF" }}
              >
                <div
                  className="inline-flex items-center justify-center"
                  style={
                    showClearSpace
                      ? {
                          padding: "12px",
                          outline: "1px dashed #E0106A",
                          backgroundColor: "rgba(224,16,106,0.08)",
                        }
                      : undefined
                  }
                >
                  <img src={`./logos/${m.file}`} alt={m.label} className="max-h-12 w-auto" />
                </div>
              </div>
              <div className="flex items-center justify-between gap-2 border-t border-[var(--kig-line-subtle)] px-4 py-3">
                <div className="min-w-0">
                  <p className="truncate text-xs font-bold">{m.label}</p>
                  <p className="truncate font-mono text-[11px] text-[var(--kig-text-muted)]">{m.file}</p>
                </div>
                {m.mono && <Badge variant="accent">0% alpha</Badge>}
              </div>
            </div>
          ))}
        </div>
      </div>
    );
  },
};
