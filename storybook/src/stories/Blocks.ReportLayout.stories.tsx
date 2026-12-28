import * as React from "react";
import type { Meta, StoryObj } from "@storybook/react-vite";
import { ReportLayout } from "@/components/blocks/report-layout";
import { InstallBar } from "../components/InstallBar";

const meta: Meta<typeof ReportLayout> = {
  title: "Blocks/Editorial Report",
  component: ReportLayout,
  parameters: { layout: "fullscreen" },
  decorators: [
    (Story) => (
      <div className="p-4">
        <InstallBar item="report-layout" />
        <Story />
      </div>
    ),
  ],
};
export default meta;

export const ProductionReport: StoryObj<typeof ReportLayout> = {};
