# Contributing & Feedback

Thank you for helping keep the **KIGLAND Design System** accurate and useful.

## What You Can Report or Propose

- **Specification discrepancies**: Typos, broken links, contrast bugs, or token mismatches between `src/tokens/`, `tokens/*`, `README.md`, and `README.zh-CN.md`.
- **Token & tooling integrations**: Improvements to W3C DTCG schemas, `scripts/build_tokens.py`, CSS, Tailwind CSS v4, TypeScript exports, or `scripts/verify.py`.
- **New scenario requests**: Additional print die-lines, co-branding edge cases, or media templates.

Please open an issue on [GitHub Issues](https://github.com/kigland/kigland-design-system/issues) with a clear description and reproduction or example.

## Editing Design Tokens & UI Registry

Never edit compiled files in `tokens/` or `public/r/` directly. All outputs are compiled from `src/tokens/` and `registry/kigland/`:

```bash
# 1. Edit layered DTCG sources in src/tokens/*.tokens.json or UI sources in registry/kigland/
# 2. Rebuild all 9 token artifacts + 13 shadcn registry files
npm run build

# 3. Verify zero-drift build, WCAG AA contrast, JS/TS exports, registry schema, SVGs, ZIP, and doc parity
npm run check

# 4. Preview interactively in Storybook (runs in isolated storybook/ workspace)
npm --prefix storybook install && npm run storybook

# 5. Inspect token additions/changes/removals against main
python3 scripts/diff_tokens.py --base origin/main --fail-on-breaking
```

## Trademark, Official Press Kit & Commercial Licensing

GitHub issues and pull requests do **not** grant trademark permissions. For brand mark authorization, monochrome custom lockups, official Remi high-resolution press photography, or commercial partnerships, email **[service@kig.land](mailto:service@kig.land)**.

## Local Verification Before Opening a Pull Request

Every pull request must pass the zero-dependency verification suite (`npm run check` or `python3 scripts/verify.py`), which validates:
1. Deterministic zero-drift compilation from `src/tokens/` into all 8 `tokens/` artifacts, schema validity, and full `{alias}` resolution.
2. WCAG AA contrast ratios across both dark and light themes (`>= 4.5:1` text, `4.72:1`+ magenta interactive ramp, `>= 3:1` focus rings, strong borders, and chart axes).
3. CSS syntax, ESM/CommonJS runtime import smoke tests, and TypeScript declaration presence.
4. SVG geometry, brand color palette, `0.5` back-mask opacity on layered marks, and zero opacity on all `*-mono-*.svg` marks.
5. Byte-for-byte parity between `logos/` and `dist/KIGLAND-logos.zip`.
6. Cross-document numerical parity across `tokens/kigland.tokens.json`, `README.md`, and `README.zh-CN.md`, plus 21 EN/ZH figures, link integrity, and privacy sanitization.
