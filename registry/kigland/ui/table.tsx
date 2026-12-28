import * as React from "react";
import { cn } from "@/lib/utils";

function Table({ className, ...props }: React.TableHTMLAttributes<HTMLTableElement>) {
  return (
    <div
      data-slot="table-container"
      className="relative w-full overflow-x-auto border border-[var(--kig-line-subtle)] bg-[var(--kig-bg-surface)]"
    >
      <table
        data-slot="table"
        className={cn("w-full caption-bottom border-collapse text-sm", className)}
        {...props}
      />
    </div>
  );
}

function TableHeader({ className, ...props }: React.HTMLAttributes<HTMLTableSectionElement>) {
  return (
    <thead
      data-slot="table-header"
      className={cn(
        "bg-[var(--kig-bg-inset)] border-b border-[var(--kig-line-default)]",
        className
      )}
      {...props}
    />
  );
}

function TableBody({ className, ...props }: React.HTMLAttributes<HTMLTableSectionElement>) {
  return (
    <tbody
      data-slot="table-body"
      className={cn("[&_tr:last-child]:border-b-0", className)}
      {...props}
    />
  );
}

function TableFooter({ className, ...props }: React.HTMLAttributes<HTMLTableSectionElement>) {
  return (
    <tfoot
      data-slot="table-footer"
      className={cn(
        "border-t border-[var(--kig-line-default)] bg-[var(--kig-bg-inset)] font-medium",
        className
      )}
      {...props}
    />
  );
}

function TableRow({ className, ...props }: React.HTMLAttributes<HTMLTableRowElement>) {
  return (
    <tr
      data-slot="table-row"
      className={cn(
        "border-b border-[var(--kig-line-subtle)] transition-colors",
        "hover:bg-[var(--kig-interactive-ghost-bg-hover)]",
        className
      )}
      {...props}
    />
  );
}

function TableHead({
  className,
  align = "left",
  ...props
}: React.ThHTMLAttributes<HTMLTableCellElement> & { align?: "left" | "right" }) {
  return (
    <th
      data-slot="table-head"
      className={cn(
        "h-10 px-4 text-xs font-bold uppercase tracking-[0.06em]",
        "text-[var(--kig-text-secondary)] whitespace-nowrap",
        align === "right" ? "text-right" : "text-left",
        className
      )}
      {...props}
    />
  );
}

function TableCell({ className, ...props }: React.TdHTMLAttributes<HTMLTableCellElement>) {
  return (
    <td
      data-slot="table-cell"
      className={cn(
        "px-4 py-3 text-left align-middle text-[var(--kig-text-primary)]",
        className
      )}
      {...props}
    />
  );
}

export interface TableNumberCellProps
  extends Omit<React.TdHTMLAttributes<HTMLTableCellElement>, "children"> {
  /** Pass null/undefined for missing/N/A (renders "—"); pass 0 for actual zero (renders "0"). */
  value: number | string | null | undefined;
  unit?: string;
  accent?: boolean;
}

function TableNumberCell({
  value,
  unit,
  accent = false,
  className,
  ...props
}: TableNumberCellProps) {
  const isMissing = value === null || value === undefined || value === "";
  return (
    <td
      data-slot="table-number-cell"
      className={cn(
        "px-4 py-3 text-right align-middle whitespace-nowrap tabular-nums",
        "font-[var(--kig-font-latin)]",
        isMissing
          ? "text-[var(--kig-text-muted)]"
          : accent
            ? "font-bold text-[var(--kig-accent-text)]"
            : "text-[var(--kig-text-primary)]",
        className
      )}
      {...props}
    >
      {isMissing ? "—" : unit ? `${value} ${unit}` : String(value)}
    </td>
  );
}

function TableCaption({ className, ...props }: React.HTMLAttributes<HTMLTableCaptionElement>) {
  return (
    <caption
      data-slot="table-caption"
      className={cn(
        "px-4 py-2.5 text-left text-xs text-[var(--kig-text-muted)] border-t border-[var(--kig-line-subtle)]",
        className
      )}
      {...props}
    />
  );
}

export {
  Table,
  TableHeader,
  TableBody,
  TableFooter,
  TableRow,
  TableHead,
  TableCell,
  TableNumberCell,
  TableCaption,
};
