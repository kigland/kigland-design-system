import * as React from "react";
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { MetricCard } from "@/components/ui/metric-card";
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

export interface ReportRow {
  sku: string;
  finish: string;
  leadDays: number | null;
  units: number;
  status: "ready" | "proof" | "hold";
}

const DEFAULT_ROWS: ReportRow[] = [
  { sku: "KL-MASK-01", finish: "Matte UV Shell", leadDays: 14, units: 128, status: "ready" },
  { sku: "KL-MASK-02", finish: "Pearl Gloss", leadDays: 21, units: 64, status: "proof" },
  { sku: "KL-WIG-09", finish: "Hand-styled Fiber", leadDays: null, units: 0, status: "hold" },
];

export function ReportLayout({ rows = DEFAULT_ROWS }: { rows?: ReportRow[] }) {
  return (
    <article className="mx-auto max-w-4xl space-y-8 bg-[var(--kig-bg-canvas)] p-6 md:p-10 text-[var(--kig-text-primary)]">
      <header className="flex flex-col gap-4 border-b border-[var(--kig-line-subtle)] pb-6 md:flex-row md:items-end md:justify-between">
        <div className="max-w-[680px] space-y-2">
          <p className="text-xs font-medium uppercase tracking-[var(--kig-tracking-label,0.12em)] text-[var(--kig-accent-text)]">
            KIGLAND / PRODUCTION REPORT
          </p>
          <h1 className="text-[var(--kig-text-h1,32px)] font-bold leading-[var(--kig-leading-heading,1.35)]">
            Q4 Mask Craft &amp; Delivery Audit
          </h1>
          <p className="text-[var(--kig-text-body,17px)] leading-[var(--kig-leading-body,1.65)] text-[var(--kig-text-secondary)]">
            Reading-first layout built with KIGLAND sharp 0 px geometry, tabular numerals, and single-anchor magenta restraint.
          </p>
        </div>
        <div className="flex shrink-0 items-center gap-3">
          <Button variant="secondary" size="md">Export CSV</Button>
          <Button variant="primary" size="md">Approve Batch</Button>
        </div>
      </header>

      <section aria-label="Key metrics" className="grid grid-cols-1 gap-6 md:grid-cols-3">
        <MetricCard
          focal
          label="On-Time Delivery"
          value="98.4"
          unit="%"
          note="Single magenta focal point on the page."
        />
        <MetricCard
          label="Completed Masks"
          value="192"
          unit="pcs"
          note="Verified on physical light-box inspection."
        />
        <MetricCard
          label="Avg. Turnaround"
          value="16.5"
          unit="days"
          note="Excludes pending custom wig approvals."
        />
      </section>

      <Alert variant="info">
        <AlertTitle>Press Proof Reminder</AlertTitle>
        <AlertDescription>
          Confirm brand magenta saturation on final coated stock using KIGLAND-print-test.pdf before releasing mass packaging.
        </AlertDescription>
      </Alert>

      <section aria-label="Batch breakdown" className="space-y-3">
        <h2 className="text-[var(--kig-text-h2,22px)] font-bold leading-[var(--kig-leading-heading,1.35)]">
          Batch Status Breakdown
        </h2>
        <Table>
          <TableHeader>
            <TableRow>
              <TableHead>SKU</TableHead>
              <TableHead>Surface Finish</TableHead>
              <TableHead align="right">Lead Time (days)</TableHead>
              <TableHead align="right">Units (pcs)</TableHead>
              <TableHead>Status</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {rows.map((r) => (
              <TableRow key={r.sku}>
                <TableCell className="font-mono text-xs">{r.sku}</TableCell>
                <TableCell>{r.finish}</TableCell>
                <TableNumberCell value={r.leadDays} />
                <TableNumberCell value={r.units} accent={r.units > 100} />
                <TableCell>
                  {r.status === "ready" && <Badge variant="success">Ready</Badge>}
                  {r.status === "proof" && <Badge variant="warning">Proofing</Badge>}
                  {r.status === "hold" && <Badge variant="error">On Hold</Badge>}
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
          <TableCaption>
            &ldquo;—&rdquo; indicates lead time pending confirmation; &ldquo;0&rdquo; indicates zero completed units.
          </TableCaption>
        </Table>
      </section>
    </article>
  );
}
