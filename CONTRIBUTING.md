# Contributing & Feedback

Thank you for helping keep the **KIGLAND Design System** accurate and useful.

## What You Can Report or Propose

- **Specification discrepancies**: Typos, broken links, contrast bugs, or token mismatches between `README.md`, `README.zh-CN.md`, and `tokens/*`.
- **Tooling integrations**: Improvements to W3C DTCG, CSS, Tailwind CSS v4, or validation checks in `scripts/verify.py`.
- **New scenario requests**: Additional print die-lines, co-branding edge cases, or media templates.

Please open an issue on [GitHub Issues](https://github.com/kigland/kigland-design-system/issues) with a clear description and reproduction or example.

## Trademark, Official Press Kit & Commercial Licensing

GitHub issues and pull requests do **not** grant trademark permissions. For brand mark authorization, monochrome custom lockups, official Remi high-resolution press photography, or commercial partnerships, email **[service@kig.land](mailto:service@kig.land)**.

## Local Verification Before Opening a Pull Request

Every pull request must pass the zero-dependency verification suite:

```bash
python3 scripts/verify.py
```

The script validates:
1. WCAG AA contrast ratios across both dark and light themes (`>= 4.5:1` text, `4.72:1` magenta fill, `>= 3:1` chart axes).
2. SVG geometry, brand color palette, `0.5` back-mask opacity on layered marks, and zero opacity on all `*-mono-*.svg` marks.
3. Byte-for-byte parity between `logos/` and `dist/KIGLAND-logos.zip`.
4. Cross-document numerical parity across `tokens/kigland.tokens.json`, `README.md`, and `README.zh-CN.md`.
5. Local asset link integrity, zero spaces in URLs, and privacy sanitization.
