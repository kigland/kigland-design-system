import * as React from "react";
import type { Meta, StoryObj } from "@storybook/react-vite";
import { MetricCard } from "@/components/ui/metric-card";
import { InstallBar } from "../components/InstallBar";

const meta: Meta<typeof MetricCard> = {
  title: "UI/MetricCard",
  component: MetricCard,
  tags: ["autodocs"],
  args: {
    label: "Magenta Fill Contrast",
    value: "4.72",
    unit: ": 1",
    note: "White #FFFFFF on brand magenta #E0106A (WCAG AA).",
    focal: true,
  },
  decorators: [
    (Story) => (
      <div>
        <InstallBar item="metric-card" />
        <Story />
      </div>
    ),
  ],
};
export default meta;

export const Playground: StoryObj<typeof MetricCard> = {};

export const ThreeUpRow: StoryObj<typeof MetricCard> = {
  render: () => (
    <div className="grid max-w-4xl grid-cols-1 gap-6 md:grid-cols-3">
      <MetricCard
        focal
        label="Primary Contrast"
        value="4.72"
        unit=":1"
        note="Only one card carries the magenta focal top rule."
      />
      <MetricCard
        label="Compiled Artifacts"
        value="9"
        unit="files"
        note="CSS, Tailwind v4, shadcn, DTCG, ESM/CJS/TS, Pen, JSON."
      />
      <MetricCard
        label="Outlined Marks"
        value="18"
        unit="SVGs"
        note="Includes 6 zero-opacity monochrome craft marks."
      />
    </div>
  ),
};
