import * as React from "react";
import type { Meta, StoryObj } from "@storybook/react-vite";
import { Badge } from "@/components/ui/badge";
import {
  Table,
  TableBody,
  TableCaption,
  TableCell,
  TableHead,
  TableHeader,
  TableNumberCell,
  TableRow,
} from "@/components/ui/table";
import { InstallBar } from "../components/InstallBar";

const meta: Meta<typeof Table> = {
  title: "UI/Table",
  component: Table,
  tags: ["autodocs"],
  decorators: [
    (Story) => (
      <div>
        <InstallBar item="table" />
        <Story />
      </div>
    ),
  ],
};
export default meta;

export const TabularReportTable: StoryObj<typeof Table> = {
  render: () => (
    <div className="max-w-3xl">
      <Table>
        <TableHeader>
          <TableRow>
            <TableHead>Deliverable</TableHead>
            <TableHead>Color Space</TableHead>
            <TableHead align="right">Bleed (mm)</TableHead>
            <TableHead align="right">Safety Margin (mm)</TableHead>
            <TableHead>Status</TableHead>
          </TableRow>
        </TableHeader>
        <TableBody>
          <TableRow>
            <TableCell>Business Card (90 × 54 mm)</TableCell>
            <TableCell>CMYK · FOGRA39</TableCell>
            <TableNumberCell value={3} />
            <TableNumberCell value={4} />
            <TableCell><Badge variant="success">Standard</Badge></TableCell>
          </TableRow>
          <TableRow>
            <TableCell>4-Panel Brochure (285 × 210 mm)</TableCell>
            <TableCell>CMYK · Per Printer</TableCell>
            <TableNumberCell value={3} />
            <TableNumberCell value={4} />
            <TableCell><Badge variant="success">Standard</Badge></TableCell>
          </TableRow>
          <TableRow>
            <TableCell>Presentation Deck (1920 × 1080 px)</TableCell>
            <TableCell>sRGB</TableCell>
            <TableNumberCell value={null} />
            <TableNumberCell value={0} accent />
            <TableCell><Badge variant="info">Digital</Badge></TableCell>
          </TableRow>
        </TableBody>
        <TableCaption>
          Left-aligned text, right-aligned tabular numerals, &ldquo;—&rdquo; for N/A, &ldquo;0&rdquo; for actual zero.
        </TableCaption>
      </Table>
    </div>
  ),
};
