import * as React from "react";
import { Check, Copy, Terminal } from "lucide-react";

const REGISTRY_BASE = "https://kigland.github.io/kigland-design-system/r";

export function InstallBar({ item }: { item: string }) {
  const [copied, setCopied] = React.useState(false);
  const cmd = `npx shadcn@latest add ${REGISTRY_BASE}/${item}.json`;

  const copy = () => {
    navigator.clipboard?.writeText(cmd);
    setCopied(true);
    setTimeout(() => setCopied(false), 1600);
  };

  return (
    <div className="mb-6 flex flex-wrap items-center justify-between gap-3 border border-[var(--kig-line-default)] bg-[var(--kig-bg-surface)] px-4 py-2.5 text-xs">
      <div className="flex min-w-0 items-center gap-2.5 font-mono text-[var(--kig-text-primary)]">
        <Terminal className="size-3.5 shrink-0 text-[var(--kig-accent-text)]" aria-hidden="true" />
        <code className="truncate">{cmd}</code>
      </div>
      <button
        type="button"
        onClick={copy}
        className="inline-flex shrink-0 cursor-pointer items-center gap-1.5 border border-[var(--kig-line-default)] bg-[var(--kig-bg-inset)] px-2.5 py-1 text-xs font-medium text-[var(--kig-text-primary)] hover:border-[var(--kig-line-strong)] focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[var(--kig-focus-ring)]"
      >
        {copied ? <Check className="size-3.5 text-[var(--kig-state-success-text)]" /> : <Copy className="size-3.5" />}
        {copied ? "Copied" : "Copy"}
      </button>
    </div>
  );
}
