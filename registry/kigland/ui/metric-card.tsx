import * as React from "react";
import { cn } from "@/lib/utils";

export interface MetricCardProps extends React.HTMLAttributes<HTMLDivElement> {
  label: string;
  value: string | number;
  unit?: string;
  note?: string;
  /** Highlight at most ONE focal metric card per view with the brand magenta top rule. */
  focal?: boolean;
}

function MetricCard({
  label,
  value,
  unit,
  note,
  focal = false,
  className,
  ...props
}: MetricCardProps) {
  return (
    <div
      data-slot="metric-card"
      className={cn(
        "rounded-none bg-[var(--kig-bg-surface)] p-6",
        "border border-[var(--kig-line-subtle)]",
        focal && "border-t-2 border-t-[var(--kig-accent-fill)]",
        className
      )}
      {...props}
    >
      <p className="text-xs font-medium uppercase tracking-[var(--kig-tracking-label,0.12em)] text-[var(--kig-text-muted)]">
        {label}
      </p>
      <div className="mt-3 flex items-baseline gap-1.5 tabular-nums">
        <span
          className={cn(
            "text-4xl font-bold leading-none tracking-[-0.02em]",
            focal ? "text-[var(--kig-accent-text)]" : "text-[var(--kig-text-primary)]"
          )}
        >
          {value}
        </span>
        {unit && (
          <span className="text-base font-medium text-[var(--kig-text-secondary)]">
            {unit}
          </span>
        )}
      </div>
      {note && (
        <p className="mt-3 text-xs leading-relaxed text-[var(--kig-text-secondary)]">
          {note}
        </p>
      )}
    </div>
  );
}

export { MetricCard };
