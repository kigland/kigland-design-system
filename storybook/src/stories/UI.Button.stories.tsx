import * as React from "react";
import type { Meta, StoryObj } from "@storybook/react-vite";
import { ArrowRight, Download } from "lucide-react";
import { Button } from "@/components/ui/button";
import { InstallBar } from "../components/InstallBar";

const meta: Meta<typeof Button> = {
  title: "UI/Button",
  component: Button,
  tags: ["autodocs"],
  argTypes: {
    variant: {
      control: "select",
      options: ["primary", "secondary", "outline", "ghost", "destructive", "link"],
    },
    size: {
      control: "select",
      options: ["sm", "md", "lg", "icon"],
    },
    disabled: { control: "boolean" },
  },
  args: {
    children: "Approve Proof",
    variant: "primary",
    size: "md",
    disabled: false,
  },
  decorators: [
    (Story) => (
      <div>
        <InstallBar item="button" />
        <Story />
      </div>
    ),
  ],
};
export default meta;

type Story = StoryObj<typeof Button>;

export const Playground: Story = {};

export const AllVariants: Story = {
  render: () => (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center gap-3">
        <Button variant="primary">
          Primary CTA <ArrowRight />
        </Button>
        <Button variant="secondary">
          <Download /> Secondary
        </Button>
        <Button variant="outline">Outline</Button>
        <Button variant="ghost">Ghost</Button>
        <Button variant="destructive">Destructive</Button>
        <Button variant="link">Text Link</Button>
        <Button variant="primary" disabled>
          Disabled
        </Button>
      </div>
      <div className="flex flex-wrap items-center gap-3">
        <Button variant="secondary" size="sm">Small (32px)</Button>
        <Button variant="secondary" size="md">Medium (40px)</Button>
        <Button variant="secondary" size="lg">Large (48px)</Button>
        <Button variant="secondary" size="icon" aria-label="Download specification">
          <Download />
        </Button>
      </div>
    </div>
  ),
};
