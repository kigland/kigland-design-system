import * as React from "react";
import type { Meta, StoryObj } from "@storybook/react-vite";
import { Badge } from "@/components/ui/badge";
import { InstallBar } from "../components/InstallBar";

const meta: Meta<typeof Badge> = {
  title: "UI/Badge",
  component: Badge,
  tags: ["autodocs"],
  argTypes: {
    variant: {
      control: "select",
      options: ["default", "accent", "solid", "success", "warning", "error", "info"],
    },
    shape: {
      control: "radio",
      options: ["sharp", "pill"],
    },
  },
  args: {
    children: "WCAG AA",
    variant: "accent",
    shape: "sharp",
  },
  decorators: [
    (Story) => (
      <div>
        <InstallBar item="badge" />
        <Story />
      </div>
    ),
  ],
};
export default meta;

type Story = StoryObj<typeof Badge>;

export const Playground: Story = {};

export const StatusAndShapes: Story = {
  render: () => (
    <div className="space-y-5">
      <div className="flex flex-wrap items-center gap-2.5">
        <Badge variant="default">Default</Badge>
        <Badge variant="accent">Accent</Badge>
        <Badge variant="solid">Focal Tag</Badge>
        <Badge variant="success">Ready</Badge>
        <Badge variant="warning">Proofing</Badge>
        <Badge variant="error">On Hold</Badge>
        <Badge variant="info">Reference</Badge>
      </div>
      <div className="flex flex-wrap items-center gap-2.5">
        <Badge variant="accent" shape="pill">Product Page Pill Exception</Badge>
        <Badge variant="default" shape="pill">In Stock · 14 Days</Badge>
      </div>
    </div>
  ),
};
