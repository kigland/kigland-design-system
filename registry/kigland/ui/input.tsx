import * as React from "react";
import { cn } from "@/lib/utils";

function Label({ className, ...props }: React.LabelHTMLAttributes<HTMLLabelElement>) {
  return (
    <label
      data-slot="label"
      className={cn(
        "block text-xs font-medium uppercase tracking-[var(--kig-tracking-label,0.12em)]",
        "text-[var(--kig-text-secondary)] select-none",
        className
      )}
      {...props}
    />
  );
}

const fieldBase = [
  "w-full rounded-none border border-[var(--kig-line-default)]",
  "bg-[var(--kig-bg-surface)] text-[var(--kig-text-primary)]",
  "placeholder:text-[var(--kig-text-muted)]",
  "transition-colors duration-[var(--kig-duration-fast,120ms)]",
  "hover:border-[var(--kig-line-strong)]",
  "focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[var(--kig-focus-ring)] focus-visible:border-[var(--kig-focus-ring)]",
  "disabled:cursor-not-allowed disabled:bg-[var(--kig-interactive-disabled-bg)] disabled:text-[var(--kig-interactive-disabled-text)] disabled:border-[var(--kig-interactive-disabled-border)]",
  "aria-[invalid=true]:border-[var(--kig-state-error-text)] aria-[invalid=true]:focus-visible:outline-[var(--kig-state-error-text)]",
];

function Input({ className, type = "text", ...props }: React.InputHTMLAttributes<HTMLInputElement>) {
  return (
    <input
      type={type}
      data-slot="input"
      className={cn(fieldBase, "h-10 px-3 text-sm", className)}
      {...props}
    />
  );
}

function Textarea({ className, ...props }: React.TextareaHTMLAttributes<HTMLTextAreaElement>) {
  return (
    <textarea
      data-slot="textarea"
      className={cn(fieldBase, "min-h-24 px-3 py-2.5 text-sm leading-relaxed", className)}
      {...props}
    />
  );
}

function FieldHint({
  className,
  error = false,
  ...props
}: React.HTMLAttributes<HTMLParagraphElement> & { error?: boolean }) {
  return (
    <p
      data-slot="field-hint"
      className={cn(
        "text-xs leading-normal",
        error ? "text-[var(--kig-state-error-text)] font-medium" : "text-[var(--kig-text-muted)]",
        className
      )}
      {...props}
    />
  );
}

export { Input, Textarea, Label, FieldHint };
