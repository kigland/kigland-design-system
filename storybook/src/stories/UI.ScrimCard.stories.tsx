import * as React from "react";
import type { Meta, StoryObj } from "@storybook/react-vite";
import { ScrimCard } from "@/components/ui/scrim-card";
import { InstallBar } from "../components/InstallBar";

const meta: Meta<typeof ScrimCard> = {
  title: "UI/ScrimCard",
  component: ScrimCard,
  tags: ["autodocs"],
  decorators: [
    (Story) => (
      <div>
        <InstallBar item="scrim-card" />
        <Story />
      </div>
    ),
  ],
};
export default meta;

export const RealPhotographyScrims: StoryObj<typeof ScrimCard> = {
  render: () => (
    <div className="grid max-w-2xl grid-cols-1 gap-6 md:grid-cols-2">
      <ScrimCard
        className="aspect-[4/4.6]"
        src="./photos/remi-banner.jpg"
        alt="Remi official stage portrait"
        scrim="bottom"
        imagePosition="center top"
        eyebrow="BOTTOM SCRIM · >= 4.5:1"
        title="Character First"
        caption="Bottom gradient keeps eyes in the upper half completely clear."
      />
      <ScrimCard
        className="aspect-[4/4.6]"
        src="./photos/remi-talk.jpg"
        alt="Remi live presentation portrait"
        scrim="bottom"
        imagePosition="center top"
        eyebrow="REAL PHOTOGRAPHY · 0 PX"
        title="Physical Craft"
        caption="Sharp 0 px framing with natural ambient light — zero synthetic edits."
      />
    </div>
  ),
};
