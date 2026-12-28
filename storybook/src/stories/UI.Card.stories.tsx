import * as React from "react";
import type { Meta, StoryObj } from "@storybook/react-vite";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import {
  Card,
  CardContent,
  CardDescription,
  CardEyebrow,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { InstallBar } from "../components/InstallBar";

const meta: Meta<typeof Card> = {
  title: "UI/Card",
  component: Card,
  tags: ["autodocs"],
  decorators: [
    (Story) => (
      <div>
        <InstallBar item="card" />
        <Story />
      </div>
    ),
  ],
};
export default meta;

export const EditorialSurface: StoryObj<typeof Card> = {
  render: () => (
    <Card className="max-w-md">
      <CardHeader>
        <div className="flex items-center justify-between gap-2">
          <CardEyebrow>PREPRESS SPEC · CARD</CardEyebrow>
          <Badge variant="success">Verified</Badge>
        </div>
        <CardTitle>Business Card Die-Line</CardTitle>
        <CardDescription>
          90 × 54 mm trim with R4.9 mm corner cut and 3 mm bleed on all four sides.
        </CardDescription>
      </CardHeader>
      <CardContent className="text-sm leading-relaxed text-[var(--kig-text-secondary)]">
        Outline all vector paths and QR codes prior to PDF export. Confirm brand magenta saturation on final coated stock.
      </CardContent>
      <CardFooter>
        <span className="font-mono text-xs text-[var(--kig-text-muted)]">Coated FOGRA39</span>
        <Button variant="primary" size="sm">Download Proof</Button>
      </CardFooter>
    </Card>
  ),
};
