import * as React from "react";
import { cva, type VariantProps } from "class-variance-authority";
import { AlertTriangle, CheckCircle2, Info, XCircle } from "lucide-react";
import { cn } from "@/lib/utils";

const alertVariants = cva(
  [
    "relative flex gap-3 rounded-none px-4 py-3.5 text-sm leading-relaxed",
    "border-l-2",
  ],
  {
    variants: {
      variant: {
        info: "bg-[var(--kig-state-info-bg)] text-[var(--kig-state-info-text)] border-l-[var(--kig-state-info-text)]",
        success: "bg-[var(--kig-state-success-bg)] text-[var(--kig-state-success-text)] border-l-[var(--kig-state-success-text)]",
        warning: "bg-[var(--kig-state-warning-bg)] text-[var(--kig-state-warning-text)] border-l-[var(--kig-state-warning-text)]",
        error: "bg-[var(--kig-state-error-bg)] text-[var(--kig-state-error-text)] border-l-[var(--kig-state-error-text)]",
      },
    },
    defaultVariants: {
      variant: "info",
    },
  }
);

const ICONS = {
  info: Info,
  success: CheckCircle2,
  warning: AlertTriangle,
  error: XCircle,
} as const;

export interface AlertProps
  extends React.HTMLAttributes<HTMLDivElement>,
    VariantProps<typeof alertVariants> {
  /** Non-color icon redundancy is enabled by default for colorblind & grayscale legibility. */
  hideIcon?: boolean;
}

function Alert({ className, variant = "info", hideIcon = false, children, ...props }: AlertProps) {
  const Icon = ICONS[variant ?? "info"];
  return (
    <div
      role={variant === "error" || variant === "warning" ? "alert" : "status"}
      data-slot="alert"
      className={cn(alertVariants({ variant }), className)}
      {...props}
    >
      {!hideIcon && (
        <Icon className="mt-0.5 size-4 shrink-0" strokeWidth={1.75} aria-hidden="true" />
      )}
      <div className="min-w-0 flex-1 space-y-1">{children}</div>
    </div>
  );
}

function AlertTitle({ className, ...props }: React.HTMLAttributes<HTMLDivElement>) {
  return (
    <div
      data-slot="alert-title"
      className={cn("font-bold leading-snug tracking-[0.01em]", className)}
      {...props}
    />
  );
}

function AlertDescription({ className, ...props }: React.HTMLAttributes<HTMLParagraphElement>) {
  return (
    <p
      data-slot="alert-description"
      className={cn("text-sm opacity-95", className)}
      {...props}
    />
  );
}

export { Alert, AlertTitle, AlertDescription, alertVariants };
