import * as React from "react";
import type { Meta, StoryObj } from "@storybook/react-vite";
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
import { InstallBar } from "../components/InstallBar";

const meta: Meta<typeof Alert> = {
  title: "UI/Alert",
  component: Alert,
  tags: ["autodocs"],
  argTypes: {
    variant: {
      control: "select",
      options: ["info", "success", "warning", "error"],
    },
    hideIcon: { control: "boolean" },
  },
  decorators: [
    (Story) => (
      <div>
        <InstallBar item="alert" />
        <Story />
      </div>
    ),
  ],
};
export default meta;

export const AllSemanticStates: StoryObj<typeof Alert> = {
  render: () => (
    <div className="max-w-2xl space-y-4">
      <Alert variant="info">
        <AlertTitle>Reference Specification</AlertTitle>
        <AlertDescription>
          Product page and booth dimensions defer to partner or fabricator drawings when provided.
        </AlertDescription>
      </Alert>
      <Alert variant="success">
        <AlertTitle>Contrast Audit Passed</AlertTitle>
        <AlertDescription>
          All 42 dark and light semantic tokens satisfy WCAG AA (&gt;= 4.5:1 text, &gt;= 3:1 UI borders).
        </AlertDescription>
      </Alert>
      <Alert variant="warning">
        <AlertTitle>CMYK &amp; Pantone Pending Press Sign-Off</AlertTitle>
        <AlertDescription>
          Run a 100% physical proof from KIGLAND-print-test.pdf on final paper stock before mass print.
        </AlertDescription>
      </Alert>
      <Alert variant="error">
        <AlertTitle>Do Not Cover Character Faces</AlertTitle>
        <AlertDescription>
          Keep titles, marks, and dark scrims away from the upper third where character eyes are framed.
        </AlertDescription>
      </Alert>
    </div>
  ),
};
