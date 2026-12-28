import * as React from "react";
import type { Meta, StoryObj } from "@storybook/react-vite";
import { FieldHint, Input, Label, Textarea } from "@/components/ui/input";
import { InstallBar } from "../components/InstallBar";

const meta: Meta<typeof Input> = {
  title: "UI/Input & Form",
  component: Input,
  tags: ["autodocs"],
  decorators: [
    (Story) => (
      <div>
        <InstallBar item="input" />
        <Story />
      </div>
    ),
  ],
};
export default meta;

export const FormStates: StoryObj<typeof Input> = {
  render: () => (
    <form className="max-w-md space-y-5" onSubmit={(e) => e.preventDefault()}>
      <div className="space-y-1.5">
        <Label htmlFor="kig-order">Order Reference</Label>
        <Input id="kig-order" placeholder="KL-2026-0412" />
        <FieldHint>Hover shows line.strong (&gt;= 3:1); Tab shows 2px focus ring.</FieldHint>
      </div>

      <div className="space-y-1.5">
        <Label htmlFor="kig-email">Partner Contact (Error State)</Label>
        <Input id="kig-email" defaultValue="invalid-email" aria-invalid="true" />
        <FieldHint error>Enter a valid partner email address (e.g. service@kig.land).</FieldHint>
      </div>

      <div className="space-y-1.5">
        <Label htmlFor="kig-locked">Locked Token Value (Disabled)</Label>
        <Input id="kig-locked" value="#E0106A — Brand Magenta" disabled />
      </div>

      <div className="space-y-1.5">
        <Label htmlFor="kig-notes">Press Proof Notes</Label>
        <Textarea id="kig-notes" placeholder="Record coated stock weight, ICC profile, and lighting notes..." />
      </div>
    </form>
  ),
};
