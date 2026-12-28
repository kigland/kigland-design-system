import * as React from "react";
import { cva, type VariantProps } from "class-variance-authority";
import { cn } from "@/lib/utils";

const buttonVariants = cva(
  [
    "inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-none",
    "font-medium tracking-[0.02em] select-none cursor-pointer",
    "transition-colors duration-[var(--kig-duration-fast,120ms)] ease-[var(--kig-easing-standard)]",
    "focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[var(--kig-focus-ring)]",
    "disabled:pointer-events-none disabled:cursor-not-allowed",
    "disabled:bg-[var(--kig-interactive-disabled-bg)] disabled:text-[var(--kig-interactive-disabled-text)] disabled:border-[var(--kig-interactive-disabled-border)]",
    "[&_svg]:pointer-events-none [&_svg]:size-4 [&_svg]:shrink-0",
  ],
  {
    variants: {
      variant: {
        /** Primary brand magenta CTA — limit to at most ONE primary focal CTA per view (magenta <= 8% area). */
        primary: [
          "bg-[var(--kig-interactive-primary-bg)] text-[var(--kig-interactive-primary-text)]",
          "hover:bg-[var(--kig-interactive-primary-bg-hover)]",
          "active:bg-[var(--kig-interactive-primary-bg-active)]",
        ],
        secondary: [
          "border border-[var(--kig-interactive-secondary-border)]",
          "bg-[var(--kig-interactive-secondary-bg)] text-[var(--kig-interactive-secondary-text)]",
          "hover:bg-[var(--kig-interactive-secondary-bg-hover)] hover:border-[var(--kig-line-strong)]",
          "active:bg-[var(--kig-interactive-secondary-bg-active)]",
        ],
        outline: [
          "border border-[var(--kig-line-default)] bg-transparent text-[var(--kig-text-primary)]",
          "hover:bg-[var(--kig-interactive-ghost-bg-hover)] hover:border-[var(--kig-line-strong)]",
          "active:bg-[var(--kig-interactive-secondary-bg-active)]",
        ],
        ghost: [
          "bg-transparent text-[var(--kig-text-primary)]",
          "hover:bg-[var(--kig-interactive-ghost-bg-hover)]",
          "active:bg-[var(--kig-interactive-secondary-bg-active)]",
        ],
        destructive: [
          "bg-[var(--destructive,#9D202A)] text-[var(--destructive-foreground,#FFFFFF)]",
          "hover:opacity-90 active:opacity-80",
        ],
        link: [
          "bg-transparent text-[var(--kig-accent-text)] underline-offset-4 hover:underline px-0 h-auto",
        ],
      },
      size: {
        sm: "h-8 px-3 text-xs",
        md: "h-10 px-4 text-sm",
        lg: "h-12 px-6 text-base",
        icon: "size-10 p-0",
      },
    },
    defaultVariants: {
      variant: "primary",
      size: "md",
    },
  }
);

export interface ButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement>,
    VariantProps<typeof buttonVariants> {}

function Button({ className, variant, size, type = "button", ...props }: ButtonProps) {
  return (
    <button
      type={type}
      data-slot="button"
      className={cn(buttonVariants({ variant, size }), className)}
      {...props}
    />
  );
}

export { Button, buttonVariants };
