import * as React from "react";
import { cva, type VariantProps } from "class-variance-authority";
import { cn } from "@/lib/utils";

const badgeVariants = cva(
  [
    "inline-flex items-center gap-1.5 px-2.5 py-0.5 text-xs font-medium leading-5",
    "tracking-[0.06em] whitespace-nowrap select-none",
    "[&_svg]:size-3.5 [&_svg]:shrink-0",
  ],
  {
    variants: {
      variant: {
        default:
          "bg-[var(--kig-bg-inset)] text-[var(--kig-text-secondary)] border border-[var(--kig-line-subtle)]",
        accent:
          "bg-[var(--kig-accent-soft)] text-[var(--kig-accent-text)] border border-[var(--kig-line-accent)]",
        solid:
          "bg-[var(--kig-accent-fill)] text-[var(--kig-accent-on-fill)]",
        success:
          "bg-[var(--kig-state-success-bg)] text-[var(--kig-state-success-text)]",
        warning:
          "bg-[var(--kig-state-warning-bg)] text-[var(--kig-state-warning-text)]",
        error:
          "bg-[var(--kig-state-error-bg)] text-[var(--kig-state-error-text)]",
        info:
          "bg-[var(--kig-state-info-bg)] text-[var(--kig-state-info-text)]",
      },
      shape: {
        /** Canonical KIGLAND 0px sharp geometry (default for reports, decks, tables). */
        sharp: "rounded-none",
        /** Permitted exception for e-commerce product-page capsule tags only. */
        pill: "rounded-full px-3",
      },
    },
    defaultVariants: {
      variant: "default",
      shape: "sharp",
    },
  }
);

export interface BadgeProps
  extends React.HTMLAttributes<HTMLSpanElement>,
    VariantProps<typeof badgeVariants> {}

function Badge({ className, variant, shape, ...props }: BadgeProps) {
  return (
    <span
      data-slot="badge"
      className={cn(badgeVariants({ variant, shape }), className)}
      {...props}
    />
  );
}

export { Badge, badgeVariants };
