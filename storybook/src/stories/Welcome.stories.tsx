import * as React from "react";
import type { Meta, StoryObj } from "@storybook/react-vite";
import { InstallBar } from "../components/InstallBar";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardDescription, CardEyebrow, CardHeader, CardTitle } from "@/components/ui/card";

const meta: Meta = {
  title: "Welcome/Quick Start",
  parameters: { layout: "padded" },
};
export default meta;

export const Overview: StoryObj = {
  render: () => (
    <div className="mx-auto max-w-4xl space-y-8">
      <div className="border border-[var(--kig-line-subtle)] bg-[#08080A] p-8 text-[#FAFAFA]">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <img src="./logos/logo-mark-white.svg" alt="KIGLAND" className="h-10 w-auto" />
          <Badge variant="solid">v1.3.0 · shadcn Registry</Badge>
        </div>
        <h1 className="mt-6 text-3xl font-bold tracking-[-0.02em] md:text-4xl">
          KIGLAND Design System — Tokens &amp; UI Registry
        </h1>
        <p className="mt-3 max-w-2xl text-base leading-relaxed text-[#B6B6C1]">
          W3C DTCG design tokens paired with copy-paste shadcn/ui React + Tailwind CSS v4 components.
          Zero runtime lock-in, sharp 0 px geometry, dual WCAG AA themes, and brand magenta restraint.
        </p>
      </div>

      <section className="space-y-3">
        <h2 className="text-xl font-bold">1. Install Everything in One Command</h2>
        <InstallBar item="all" />
        <p className="text-sm text-[var(--kig-text-secondary)]">
          Or install only the KIGLAND theme bridge so every standard shadcn component inherits KIGLAND tokens:
        </p>
        <InstallBar item="theme" />
      </section>

      <section className="grid grid-cols-1 gap-6 md:grid-cols-2">
        <Card>
          <CardHeader>
            <CardEyebrow>components.json</CardEyebrow>
            <CardTitle>Register @kigland Namespace</CardTitle>
            <CardDescription>
              Add the KIGLAND registry once, then install any item with <code className="font-mono">@kigland/&lt;name&gt;</code>.
            </CardDescription>
          </CardHeader>
          <CardContent>
            <pre tabIndex={0} className="overflow-x-auto border border-[var(--kig-line-subtle)] bg-[var(--kig-bg-inset)] p-4 font-mono text-xs leading-relaxed focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[var(--kig-focus-ring)]">
{`{
  "registries": {
    "@kigland": "https://kigland.github.io/kigland-design-system/r/{name}.json"
  }
}`}
            </pre>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardEyebrow>Framework-Agnostic Tokens</CardEyebrow>
            <CardTitle>@kigland/design-tokens</CardTitle>
            <CardDescription>
              Zero runtime dependencies — import CSS, Tailwind v4, shadcn bridge, or typed ESM directly.
            </CardDescription>
          </CardHeader>
          <CardContent>
            <pre tabIndex={0} className="overflow-x-auto border border-[var(--kig-line-subtle)] bg-[var(--kig-bg-inset)] p-4 font-mono text-xs leading-relaxed focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[var(--kig-focus-ring)]">
{`npm install github:kigland/kigland-design-system#v1.3.0

// CSS / Tailwind v4
@import "@kigland/design-tokens/css";
@import "@kigland/design-tokens/shadcn";`}
            </pre>
          </CardContent>
        </Card>
      </section>
    </div>
  ),
};
