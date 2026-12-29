# KIGLAND Design System

**English** | [简体中文](README.zh-CN.md) · [**Live Storybook**](https://kigland.github.io/kigland-design-system/) · [shadcn Registry](registry.json) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [`llms.txt`](llms.txt)

> Version `v1.3.2` · Updated `2026-12-29` · Official public visual identity, W3C DTCG design tokens, shadcn/ui component registry, Storybook, data visualization, and print delivery specification for KIGLAND (`偶域 KIGLAND`), operated by Suzhou Opendoll Tech Co., Ltd. (`OPENDOLL`, founded 2024).
>
> Quick links: [**Storybook**](https://kigland.github.io/kigland-design-system/) · [`registry.json`](registry.json) · [`src/tokens/`](src/tokens/primitive.tokens.json) · [`kigland.dtcg.tokens.json`](tokens/kigland.dtcg.tokens.json) · [`kigland.tokens.css`](tokens/kigland.tokens.css) · [`kigland.shadcn.css`](tokens/kigland.shadcn.css) · [`kigland.tailwind.css`](tokens/kigland.tailwind.css) · [`kigland.tokens.mjs`](tokens/kigland.tokens.mjs) · [`KIGLAND-logos.zip`](dist/KIGLAND-logos.zip)

![Cover with the magenta kicker “KIGLAND / DESIGN SYSTEM”, the white title “Brand visual guidelines”, and Remi’s live portrait on the right.](art/en/banner.png)

## Overview & Quick Start

| Topic | Details |
| --- | --- |
| **Purpose** | Official public visual and production guide for KIGLAND (`偶域 KIGLAND`), built for external partners, media, designers, frontend engineers, and prepress vendors. |
| **Scope** | Covers **presentations, reports, charts, brand marks, photography, print collateral, W3C DTCG tokens, and a lightweight shadcn-compatible Web UI registry + Storybook**. |
| **Brand Naming** | Write `KIGLAND` in all caps in English (never `Kigland`). In Chinese copy, write the full name `偶域 KIGLAND` on first mention, then `KIGLAND`. |
| **Writing Standard** | Follow [KIGLAND Writing Guide (`kigland-writing`)](https://github.com/kigland/kigland-writing) for Chinese copy. External readers and agents should treat this GitHub repository as the canonical public mirror (synced with the [Feishu primary doc](https://jafq11jkbyg.feishu.cn/docx/ChUCdjSXaoNCGuxmDaFcVbaDnFd)). Specific partner or print-shop specifications take precedence when explicitly provided. |

### Quick Start by Role

- **Designers & Media**: Browse the [**Live Storybook**](https://kigland.github.io/kigland-design-system/) (interactive Light/Dark toggle, WCAG a11y audit, and brand marks), download [`dist/KIGLAND-logos.zip`](dist/KIGLAND-logos.zip), and install [Noto Sans SC](https://github.com/notofonts/noto-cjk/tree/main/Sans) + [Outfit](https://fonts.google.com/specimen/Outfit). For Figma Variables / Tokens Studio, connect [`src/tokens/`](src/tokens/$themes.json).
- **Web / React Developers (shadcn Registry — Theme Bridge Stable / UI Components WIP)**: Use `r/theme.json` to apply KIGLAND tokens to any standard shadcn component. The starter UI components under `registry/kigland/ui/*` are currently **WIP / TODO for redesign** (tracked in [#1](https://github.com/kigland/kigland-design-system/issues/1)):

```bash
# Install KIGLAND theme bridge + all core UI components in one command
npx shadcn@latest add https://kigland.github.io/kigland-design-system/r/all.json

# Or install only the theme bridge (so ANY standard shadcn component inherits KIGLAND tokens)
npx shadcn@latest add https://kigland.github.io/kigland-design-system/r/theme.json

# Or install individual components
npx shadcn@latest add https://kigland.github.io/kigland-design-system/r/button.json https://kigland.github.io/kigland-design-system/r/table.json
```

- **Framework-Agnostic Frontend Developers**: Install zero-dependency tokens directly (`npm install github:kigland/kigland-design-system#v1.3.2`) and import CSS / Tailwind v4 / shadcn bridge / typed ESM:

```css
@import "@kigland/design-tokens/css";
@import "@kigland/design-tokens/tailwind"; /* optional: Tailwind CSS v4 */
@import "@kigland/design-tokens/shadcn";   /* optional: shadcn variable bridge */
```

```ts
import { tokens, lightTheme, darkTheme } from "@kigland/design-tokens";
```

- **Token Pipeline & Maintainers**: Edit layered W3C DTCG sources in `src/tokens/` or component sources in `registry/kigland/`, then compile & verify: `npm run build && npm run check` (preview locally via `npm run storybook`).
- **AI / Design Agents**: Point your agent to [`llms.txt`](llms.txt) or paste the prompt below alongside your source draft:

```text
Read the KIGLAND Design System at https://github.com/kigland/kigland-design-system (start with llms.txt and tokens/kigland.tokens.json), and redesign this report into a clean light-theme reading layout. Standardize heading hierarchy, type sizes, and spacing. Follow the "Chart Templates" section to redraw charts around the questions readers care about most. Preserve all original numbers, units, definitions, sources, and conclusions verbatim.
```

### Design Principles

When designing for a new medium or co-branded format not explicitly listed below, decide using these four principles:

1. **Keep the character in focus.** Use photographs of people wearing masks to show the character’s expression. Keep the background, type and lines simple.
2. **Emphasize one point per page.** Group related content with alignment, spacing and fine lines. Use magenta for a single point of emphasis and keep it within 8% of each slide. Avoid stacked frames and decorative gradients.
3. **Use real photographs.** Preserve the light and surroundings when photographing people and products. Never use AI to generate or redraw product or character photos.
4. **Make text and graphics easy to read.** Use square corners, tabular figures and sufficient contrast. Check that the data can be verified. Write clearly and warmly without exaggerating.

## Themes & Color

Presentations default to the **dark theme**. Long-form reading reports default to the **light theme**.

![Contrast ratios of four text levels against canvas background](art/en/colors.png)
*Contrast ratios of four text levels against the page canvas*

| Role | Dark Theme | Light Theme | Token |
| --- | --- | --- | --- |
| Page Canvas | <img src="art/swatch/sw-dark-08080A.png" alt="bg.canvas dark" width="32"/><br/>`#08080A` | <img src="art/swatch/sw-light-F2F2F4.png" alt="bg.canvas light" width="32"/><br/>`#F2F2F4` | `bg.canvas` |
| Content Surface | <img src="art/swatch/sw-dark-101014.png" alt="bg.surface dark" width="32"/><br/>`#101014` | <img src="art/swatch/sw-light-FFFFFF.png" alt="bg.surface light" width="32"/><br/>`#FFFFFF` | `bg.surface` |
| Headings & Body | <img src="art/swatch/sw-dark-FAFAFA.png" alt="text.primary dark" width="32"/><br/>`#FAFAFA` | <img src="art/swatch/sw-light-0B0B0F.png" alt="text.primary light" width="32"/><br/>`#0B0B0F` | `text.primary` |
| Secondary Text | <img src="art/swatch/sw-dark-B6B6C1.png" alt="text.secondary dark" width="32"/><br/>`#B6B6C1` | <img src="art/swatch/sw-light-55555F.png" alt="text.secondary light" width="32"/><br/>`#55555F` | `text.secondary` |
| Captions & Notes | <img src="art/swatch/sw-dark-9494A2.png" alt="text.muted dark" width="32"/><br/>`#9494A2` | <img src="art/swatch/sw-light-62626C.png" alt="text.muted light" width="32"/><br/>`#62626C` | `text.muted` |
| Accent Text | <img src="art/swatch/sw-dark-FF6FA5.png" alt="accent.text dark" width="32"/><br/>`#FF6FA5` | <img src="art/swatch/sw-light-A50B4D.png" alt="accent.text light" width="32"/><br/>`#A50B4D` | `accent.text` |
| Magenta Fill | <img src="art/swatch/sw-dark-E0106A.png" alt="accent.fill dark" width="32"/><br/>`#E0106A` | <img src="art/swatch/sw-light-E0106A.png" alt="accent.fill light" width="32"/><br/>`#E0106A` | `accent.fill` |
| Text on Magenta Fill | <img src="art/swatch/sw-dark-FFFFFF.png" alt="accent.onFill dark" width="32"/><br/>`#FFFFFF` | <img src="art/swatch/sw-light-FFFFFF.png" alt="accent.onFill light" width="32"/><br/>`#FFFFFF` | `accent.onFill` |

**Use white text on magenta fills (`4.72:1` contrast).** Brand magenta `#E0106A` fails small-text contrast on both page canvases — use soft pink `#FF6FA5` for accent text on dark backgrounds and deep magenta `#A50B4D` on light backgrounds.

Maintain at least **4.5:1** contrast for normal text and **3:1** for key graphics and axis lines. Check text over photos against the actual background. For live presentations, place text on a solid panel beside the photo and avoid dark gradient blends.

**Accessibility & Non-Color Redundancy**: Never rely on color alone to convey meaning. Pair chart colors and semantic states with solid vs. dashed lines, filled vs. hollow point shapes, or direct text labels so red-green colorblind readers and grayscale printouts remain legible. On the web, respect `prefers-color-scheme` when no explicit `data-theme` is set and honor `prefers-reduced-motion`.

### Surfaces & Semantic States

The last two hex digits of divider tokens denote alpha transparency (`14` ≈ 8%, `0F` ≈ 6%). Always apply semantic state colors as pairs — text color on the left, background tint on the right.

| Role | Dark Theme | Light Theme | Token |
| --- | --- | --- | --- |
| Table Header / Inset | <img src="art/swatch/sw-dark-17171C.png" alt="bg.inset dark" width="32"/><br/>`#17171C` | <img src="art/swatch/sw-light-E4E4E9.png" alt="bg.inset light" width="32"/><br/>`#E4E4E9` | `bg.inset` |
| Soft Accent Surface | <img src="art/swatch/sw-dark-361223.png" alt="accent.soft dark" width="32"/><br/>`#361223` | <img src="art/swatch/sw-light-FBE4EE.png" alt="accent.soft light" width="32"/><br/>`#FBE4EE` | `accent.soft` |
| Subtle Divider | <img src="art/swatch/sw-dark-FFFFFF14.png" alt="line.subtle dark" width="32"/><br/>`#FFFFFF14` | <img src="art/swatch/sw-light-0B0B0F14.png" alt="line.subtle light" width="32"/><br/>`#0B0B0F14` | `line.subtle` |
| Success | <img src="art/swatch/sw-dark-76E2AB-103127.png" alt="state.success dark" width="64"/><br/>`#76E2AB`<br/>`#103127` | <img src="art/swatch/sw-light-12643F-E2F6E9.png" alt="state.success light" width="64"/><br/>`#12643F`<br/>`#E2F6E9` | `state.success` |
| Warning | <img src="art/swatch/sw-dark-FFD183-3B2911.png" alt="state.warning dark" width="64"/><br/>`#FFD183`<br/>`#3B2911` | <img src="art/swatch/sw-light-794200-FFF0CE.png" alt="state.warning light" width="64"/><br/>`#794200`<br/>`#FFF0CE` | `state.warning` |
| Error | <img src="art/swatch/sw-dark-FF9D96-40191B.png" alt="state.error dark" width="64"/><br/>`#FF9D96`<br/>`#40191B` | <img src="art/swatch/sw-light-9D202A-FEE7E7.png" alt="state.error light" width="64"/><br/>`#9D202A`<br/>`#FEE7E7` | `state.error` |
| Info | <img src="art/swatch/sw-dark-92C8FF-132D49.png" alt="state.info dark" width="64"/><br/>`#92C8FF`<br/>`#132D49` | <img src="art/swatch/sw-light-17558F-E5F2FF.png" alt="state.info light" width="64"/><br/>`#17558F`<br/>`#E5F2FF` | `state.info` |

### Magenta Restraint

![Correct vs incorrect magenta usage](art/en/accent.png)

Highlight **at most one focal point per slide**, keeping total magenta area **below 8%** of the slide.

## Typography & Layout

Use [Noto Sans SC](https://github.com/notofonts/noto-cjk/tree/main/Sans) for Chinese copy and [Outfit](https://fonts.google.com/specimen/Outfit) for Latin text and numerals. Both are SIL OFL open-source typefaces free for commercial use. Chinese presentation headings may use Bold (`700`) as the maximum weight; body copy uses Regular (`400`).

![Noto Sans SC and Outfit specimen](art/en/type.png)

| Scenario | Headings | Body | Captions / Footnotes |
| --- | --- | --- | --- |
| Reading Deck (PDF, `1920 × 1080 px`) | H1 `80 px`, H2 `56 px` | `28 px` | `20 px` |
| Live Projection PPT | `36–40 pt` (`72–80 px`) | `20–24 pt` (`40–48 px`) | `14 pt` (`28 px`) |
| A4 Report | H1 `22 pt`, H2 `15 pt` | `11 pt` | `9 pt` |
| Long-Form Web Article | H1 `32 px`, H2 `22 px` | `17 px` | `14 px` |

When scaling a `1920 × 1080 px` design canvas onto a `960 × 540 pt` slide, `2 px = 1 pt`. Extended presentation display steps (`display 160 px`, `statement 112 px`, `lead 40 px`, `label 24 px`) are exposed in `tokens/kigland.tokens.json`, `tokens/kigland.dtcg.tokens.json`, and `tokens/kigland.tokens.css`.

### Grid, Spacing & Micro-Typography

Reading decks use a **12-column grid** with `24 px` gutters, `120 px` left/right margins, `96 px` top margin, and `64 px` bottom margin.

![12-column presentation grid](art/en/grid.png)

| Token | CSS Variable | Value | Role |
| --- | --- | --- | --- |
| `space.1` | `--kig-space-1` | `4 px` | Micro gap (icon-to-label, tight badge padding) |
| `space.2` | `--kig-space-2` | `12 px` | Image-to-caption gap (12 px) |
| `space.3` | `--kig-space-3` | `24 px` | Within-group spacing & presentation grid gutter (24 px) |
| `space.4` | `--kig-space-4` | `48 px` | Minimum separation between distinct groups (48 px) |
| `space.5` | `--kig-space-5` | `80 px` | Major section separation on slides (80 px) |
| `space.6` | `--kig-space-6` | `128 px` | Hero / cover breathing space (128 px) |

- **Reading Deck**: body line-height `1.6×`.
- **Long-Form Web**: cap body measure at `680 px`, line-height `1.65×`.
- **A4 Report**: `28 mm` left/right body margins (~40 CJK characters per line), `18 mm` top/bottom margins (charts may expand to `18 mm` side margins); bold headings, `17 pt` body leading, `6 pt` space after paragraphs, `9 pt` captions and sources. Keep headings with their opening paragraph and captions attached to their figures.
- **Micro-Typography**: Enable `font-variant-numeric: tabular-nums` (`.kig-tabular`) in tables and KPI figures. Insert one half-width space between Chinese characters and Latin words or numerals (never around full-width Chinese punctuation). Use `0.12em` tracking on uppercase section labels and `0.02em` on CJK body/headings.

### Sharp vs. Rounded Corners

Chart panels, bars, tables, color blocks, and inline body images default to **sharp corners (`0 px` radius)**. Group content with whitespace or subtle rules.

Use rounded corners only where physical craft or explicit UI layout requires them — such as die-cut business cards (`R4.9 mm`) and pill badges on product pages. Preserve original geometry on brand marks, data points, and portrait discs.

### Iconography

Design or select monochrome icons on a **`24 px` grid** with **`1.5–2 px` uniform stroke**, colored using `text.primary`, `text.secondary`, or `accent.text`. Do not mix outlined and filled icons in one group, and avoid multi-color gradients or 3D skeuomorphic icons.

### QR Codes

**Use dark modules for the entire code, including all three finder patterns.** Black on white is preferred. Ink (`#0B0B0F`) also works. Use a solid white (`#FFFFFF`) or light gray (`#F2F2F4`) background.

On a dark page or a photograph, place the code on a solid white background. Do not invert the code or use light modules. Some scanners have trouble reading them.

Leave a clear margin (quiet zone) of at least **4 modules** on every side. One module is the smallest square in the code. Print the code at least **`15 mm`** wide. Export it as vector paths in the print PDF and test the exported code at its final size with a phone.

## Brand Marks

![KIGLAND brand marks overview](art/en/marks.png)

The mask icon mark and `偶域 KIGLAND` wordmark are registered trademarks. The `OPENDOLL` (`开源人形`) corporate mark is owned by **Suzhou Opendoll Tech Co., Ltd.**.

Default to the standalone mask icon mark on presentation covers and primary external visuals. Use the `OPENDOLL` corporate signature when indicating the operating entity or appearing on partner walls and footers.

| Mark Variant & Use Case | Preview | Download Original |
| --- | --- | --- |
| **White Icon Mark**<br/>Dark surfaces such as presentation covers | <img src="art/preview-01.png" alt="White Icon Mark" width="140"/> | [`logo-mark-white.svg`](logos/logo-mark-white.svg) |
| **Black Icon Mark**<br/>Light regions on report covers and light product pages | <img src="art/preview-02.png" alt="Black Icon Mark" width="140"/> | [`logo-mark-black.svg`](logos/logo-mark-black.svg) |
| **White Icon Mark (Padded Square)**<br/>Dark square avatars and app icons | <img src="art/preview-03.png" alt="White Icon Mark (Padded Square)" width="140"/> | [`logo-mark.svg`](logos/logo-mark.svg) |
| **White Icon Mark (PNG)**<br/>Dark surfaces when raster PNG is required | <img src="art/preview-04.png" alt="White Icon Mark (PNG)" width="140"/> | [`logo-icon-white.png`](logos/logo-icon-white.png) |
| **Monochrome Black Icon Mark**<br/>Single-color processes on light stock (foil, silkscreen, stamp, laser) | <img src="art/preview-05.png" alt="Monochrome Black Icon Mark" width="140"/> | [`logo-mark-mono-black.svg`](logos/logo-mark-mono-black.svg) |
| **Monochrome White Icon Mark**<br/>Single-color processes on dark stock (silkscreen, embroidery, deboss) | <img src="art/preview-06.png" alt="Monochrome White Icon Mark" width="140"/> | [`logo-mark-mono-white.svg`](logos/logo-mark-mono-white.svg) |
| **Web Favicon**<br/>Browser tabs, bookmarks, and PWA icon source (`512 × 512`) | <img src="art/preview-07.png" alt="Web Favicon" width="140"/> | [`favicon.svg`](logos/favicon.svg) |
| **Ink Horizontal Lockup**<br/>Horizontal signature on white or light backgrounds | <img src="art/preview-08.png" alt="Ink Horizontal Lockup" width="140"/> | [`KIGLAND-card-dark.svg`](logos/KIGLAND-card-dark.svg) |
| **White Horizontal Lockup**<br/>Horizontal signature on dark covers or brochures | <img src="art/preview-09.png" alt="White Horizontal Lockup" width="140"/> | [`KIGLAND-fold-white.svg`](logos/KIGLAND-fold-white.svg) |
| **Monochrome Black Horizontal Lockup**<br/>Single-color light-stock print, packaging, and tote bags | <img src="art/preview-10.png" alt="Monochrome Black Horizontal Lockup" width="140"/> | [`KIGLAND-card-mono-black.svg`](logos/KIGLAND-card-mono-black.svg) |
| **Monochrome White Horizontal Lockup**<br/>Single-color dark-stock silkscreen, apparel, and packaging | <img src="art/preview-11.png" alt="Monochrome White Horizontal Lockup" width="140"/> | [`KIGLAND-fold-mono-white.svg`](logos/KIGLAND-fold-mono-white.svg) |
| **White Product Lockup**<br/>Dark product pages showing `KIG.LAND` with icon | <img src="art/preview-12.png" alt="White Product Lockup" width="140"/> | [`logo-lockup.svg`](logos/logo-lockup.svg) |
| **Ink Product Lockup**<br/>Light product pages showing `KIG.LAND` with icon | <img src="art/preview-13.png" alt="Ink Product Lockup" width="140"/> | [`logo-lockup-dark.svg`](logos/logo-lockup-dark.svg) |
| **White Product Lockup (PNG)**<br/>Dark product pages when raster PNG is required | <img src="art/preview-14.png" alt="White Product Lockup (PNG)" width="140"/> | [`logo-full-white.png`](logos/logo-full-white.png) |
| **Ink Corporate Signature (Transparent)**<br/>Company decks or footers over an existing light surface | <img src="art/preview-15.png" alt="Ink Corporate Signature (Transparent)" width="140"/> | [`OPENDOLL-ink.svg`](logos/OPENDOLL-ink.svg) |
| **Ink Corporate Signature (Light Plate)**<br/>Exhibition backdrops or photos requiring a light backing plate | <img src="art/preview-16.png" alt="Ink Corporate Signature (Light Plate)" width="140"/> | [`OPENDOLL-ink-on-paper.svg`](logos/OPENDOLL-ink-on-paper.svg) |
| **White Corporate Signature (Transparent)**<br/>Dark partner walls or existing dark backgrounds | <img src="art/preview-17.png" alt="White Corporate Signature (Transparent)" width="140"/> | [`OPENDOLL-white.svg`](logos/OPENDOLL-white.svg) |
| **White Corporate Signature (Near-Black Plate)**<br/>Dark company decks or exhibition backdrops | <img src="art/preview-18.png" alt="White Corporate Signature (Near-Black Plate)" width="140"/> | [`OPENDOLL-reverse-on-black.svg`](logos/OPENDOLL-reverse-on-black.svg) |
| **Monochrome Black Corporate Signature**<br/>Single-color light-stock print, official letters, and stamps | <img src="art/preview-19.png" alt="Monochrome Black Corporate Signature" width="140"/> | [`OPENDOLL-mono-black.svg`](logos/OPENDOLL-mono-black.svg) |
| **Monochrome White Corporate Signature**<br/>Single-color dark-stock silkscreen and packaging | <img src="art/preview-20.png" alt="Monochrome White Corporate Signature" width="140"/> | [`OPENDOLL-mono-white.svg`](logos/OPENDOLL-mono-white.svg) |

Ink and white horizontal lockups pair with light and dark backgrounds respectively — pick the matching original file directly. Product lockups retain the dot in `KIG.LAND` (`logo-lockup.svg` for dark backgrounds, `logo-lockup-dark.svg` for light backgrounds); on light product pages displaying the mask alone, use `logo-mark-black.svg` (the legacy dark-brown raster `logo-icon-dark.png` was deprecated and removed in `v1.1.0`).

- **Complete Logo Bundle** (18 outlined SVGs, 2 PNGs, and 2-page A4 print proof PDF): [`dist/KIGLAND-logos.zip`](dist/KIGLAND-logos.zip) (see [`logos/README.md`](logos/README.md) for full inventory)

### Clear Space & Minimum Width

Maintain clear space around every mark equal to at least **1/4 of the mark's height** (e.g., at `48 px` tall, leave at least `12 px` on all four sides).

On screen, recommended minimum widths are **`40 px`** for standalone icon marks, **`144 px`** for horizontal lockups and corporate signatures, and **`160 px`** for product lockups.

![Brand mark clear space and minimum width](art/en/clearance.png)

Always scale marks proportionally and preserve the **`0.5` back-mask opacity** on standard layered files. Print [`logos/KIGLAND-print-test.pdf`](logos/KIGLAND-print-test.pdf) (2-page A4 proof) at 100% scale before mass production to inspect dual-layer mask cutouts. For single-color processes without transparency (silkscreen, foil stamping, embroidery, laser engraving, stamps), use the **6 zero-opacity monochrome SVGs (`*-mono-*.svg`)** covering standalone icons, horizontal lockups, and OPENDOLL corporate signatures.

### Mark Misuse

![Brand mark misuse examples](art/en/misuse.png)

Do not stretch marks, change brand colors, or add drop shadows. Over busy photography, move the mark onto a clean solid area.

### Brand Architecture & Co-branding

`偶域 KIGLAND`, `KIG.LAND`, `开源人形 OPENDOLL`, and official character `Remi` serve distinct roles and must not be mixed:

| Entity Layer | Role | Usage Boundary |
| --- | --- | --- |
| **偶域 KIGLAND** | Primary consumer brand (Kigurumi wearable character masks & M.A.G.I.C product line) | Chinese copy writes 偶域 KIGLAND on first mention, then KIGLAND; English copy always writes KIGLAND (all caps). |
| **KIG.LAND** | Official domain & e-commerce product lockup | Retains the dot only inside the KIG.LAND graphic lockup and URLs; never use KIG.LAND as running-copy brand name. |
| **开源人形 OPENDOLL** | Legal operating entity (Suzhou Opendoll Tech Co., Ltd. / 苏州开源人形科技有限公司, founded 2024) | Used in corporate disclosures, footers, press Boilerplate, partner walls, and legal notices; separate from hero KIGLAND marks. |
| **Remi** | Official brand representative character | All portrait examples follow Remi current costume; never overlay text, logos, or stickers onto the face. |
| **Licensed IP / Co-brand Partners** | Authorized character SKUs, venues, exhibitions, and media collaborations | Lead partner on the left; match visual cap height (H), use identical background tone, switch both marks to monochrome when color contrast clashes. |

![Co-branding horizontal lockup specification](art/en/cobranding.png)
*Co-branding geometry: equal visual height `H`, centered `1 px` hairline divider, `0.5H` gap on each side, outer clear space `>= 0.25H`.*

Place the lead partner on the left. Match visual cap height (`H`) across both marks on an identical background tone; if color palettes clash, switch both marks to solid monochrome.

## Photography

Prefer real-world photographs of people wearing physical kigurumi masks. **Remi** is KIGLAND's official representative character; all portraits in this guide use Remi's current costume. Preserve ambient lighting and venue context in presentations; product hero shots may use clean studio cutouts. External media and partners can request the official press kit via `service@kig.land`.

Crop landscape, portrait, and square frames individually. Following portrait rule-of-thirds, place the eyes along the upper third line and let the subject fill roughly 70% of the frame — tighter shots need less headroom.

The cover and left crop below intentionally trim the tips of Remi's cat ears slightly so the face commands more of the frame and draws immediate focus to the eyes and expression. Keep the ear silhouette clear and hair accessories intact. Product pages may use tight facial close-ups; deck covers and card backs may combine cutouts with circular backdrops.

![Portrait cropping rules for landscape, portrait, and square frames](art/en/crop.png)

Never place text, logos, or graphic ornaments over the face. Anchor titles and marks in clean negative space; separate photo and typography when backgrounds are busy. Photos may bleed to page edges — rely on alignment and whitespace rather than heavy borders.

## Data Visualization

### Chart Palette

![Chart series colors in dark and light themes](art/en/series.png)

Use **at most three data colors per chart**. When categories exceed three, fold minor items into "Other" or split into small multiples. Keep colors, line styles, and point markers consistent for the same series across charts. Use `chart.focus` for emphasized lines, `accent.fill` for emphasized bars, and `accent.text` for callout labels. Reserve `chart.axis` strictly for axis lines — render tick labels in `text.primary` or `text.muted`. Start bar charts at zero and verify series remain distinguishable in grayscale print.

| Role | Dark Theme | Light Theme | Token |
| --- | --- | --- | --- |
| Focus Series | <img src="art/swatch/sw-dark-FF6FA5.png" alt="chart.focus dark" width="32"/><br/>`#FF6FA5` | <img src="art/swatch/sw-light-E0106A.png" alt="chart.focus light" width="32"/><br/>`#E0106A` | `chart.focus` |
| Primary Series | <img src="art/swatch/sw-dark-FAFAFA.png" alt="chart.primary dark" width="32"/><br/>`#FAFAFA` | <img src="art/swatch/sw-light-0B0B0F.png" alt="chart.primary light" width="32"/><br/>`#0B0B0F` | `chart.primary` |
| Baseline / Comparison | <img src="art/swatch/sw-dark-B6B6C1.png" alt="chart.base dark" width="32"/><br/>`#B6B6C1` | <img src="art/swatch/sw-light-55555F.png" alt="chart.base light" width="32"/><br/>`#55555F` | `chart.base` |
| Gridlines | <img src="art/swatch/sw-dark-FFFFFF0F.png" alt="chart.grid dark" width="32"/><br/>`#FFFFFF0F` | <img src="art/swatch/sw-light-0B0B0F0F.png" alt="chart.grid light" width="32"/><br/>`#0B0B0F0F` | `chart.grid` |
| Axis Lines | <img src="art/swatch/sw-dark-82828E.png" alt="chart.axis dark" width="32"/><br/>`#82828E` | <img src="art/swatch/sw-light-777781.png" alt="chart.axis light" width="32"/><br/>`#777781` | `chart.axis` |

### Chart Templates

Choose a chart to match the comparison, or design your own. All examples use fictional data. For estimates, you can note the method below the chart.

Use **side-by-side metrics** to compare the same measure across groups, such as attendance at the morning, afternoon and evening sessions.

![Side-by-side KPI metrics](art/en/dataviz-metrics.png)

An **icon array** groups a small number of items by category or status. Each icon here represents one camera.

![Unit icon matrix](art/en/dataviz-icons.png)

A **unit chart** uses dots to show quantities. Each filled dot represents five people, making it easy to compare the capacity of three possible schedules.

![Dot plot](art/en/dataviz-dots.png)

**Stacked bars** show totals and their components. Each bar represents attendance at one session, split between advance bookings and walk-ins.

![Stacked bar chart](art/en/dataviz-composition.png)

Use **side-by-side donut charts** to compare the share of one category across groups. The magenta arc shows the share of first-time participants. The center shows total attendance for each workshop.

![Small-multiple donut charts](art/en/dataviz-rings.png)

A **donut chart** highlights one percentage. Pair it with **bars or a table** to show the counts and percentages for every option.

![Donut with breakdown](art/en/dataviz-breakdown.png)

A **line chart** shows change over time. Solid and dashed lines distinguish daily attendance at two editions of the event.

![Line chart](art/en/dataviz-trend.png)

A **range chart** compares the limits of each group. Open dots mark the shortest waits, and filled dots mark the longest.

![Range comparison chart](art/en/dataviz-range.png)

### Tables

Left-align text, right-align numbers, and align decimals along the decimal point. Put shared units in column headers and repeat headers across page breaks. Use `—` for missing or non-applicable values (explained in a footnote) and write `0` for actual zero values.

## Scenarios & Delivery

### Live Presentations

![The example highlights “one point” in white on magenta with a gray footer and a separate portrait. Four mistakes follow: pink type alone, a dark gradient over the face, oversized number cards and cropped chins.](art/en/talk.png)

<p align="center"><sub>This slide uses a 40 pt title, 24 pt body text and a 14 pt gray footer at the lower left.</sub></p>

Align the photo edge across the cover and content slides. For emphasis, set just the key phrase in white on magenta. When showing masks side by side, frame each photo separately to keep the whole face visible.

- Dedicate each slide to **one key takeaway**; leave detail for spoken narration. Keep key numbers and units at least as large as body text; citations may use `14 pt`.
- Lay out slides at projection sizes and **disable auto-fit text shrinking** — tighten copy or split slides instead.
- Embed fonts in PPTX files whenever possible. If unavailable, fall back to Microsoft YaHei (Windows) or PingFang SC (macOS) for Chinese and Arial for Latin/numerals.
- Test on the venue screen for missing glyphs, unexpected wrapping, and overflow, and verify legibility from the back row.

### Print Production

![Print bleed, trim, and safe margin diagram](art/en/print.png)

- **Bleed** extends artwork beyond the trim line (typically `2–3 mm` per side). Keep text and logos at least `4 mm` inside the trim edge, deferring to your print vendor's exact die-line.
- Confirm bleed, ICC color profile, and file format before prepress export; inspect final dimensions, image DPI, and font embedding/outlining after export.
- Run a **100% physical proof on production paper stock** to check magenta saturation, shadow detail, mark cutouts, and small type. Match reprints against signed press proofs on identical paper and process.
- Official **CMYK and Pantone values for brand magenta are pending** physical press sign-off (`null` in tokens) — confirm on press proofs before production runs.

### Delivery Specifications

E-commerce product pages and exhibition backdrops below serve as reference examples; final dimensions, color profiles, and export settings follow partner or fabricator drawings. `—` denotes not applicable.

| Deliverable | Trim / Output Size | Bleed | File Format & Color |
| --- | --- | --- | --- |
| Business Card | 90 × 54 mm, rounded corners R4.9 mm | 3 mm per side | CMYK (default Coated FOGRA39, per printer); vector PDF with TrimBox & BleedBox |
| 4-Panel Brochure | 285 × 210 mm flat (4 panels × 71.25 mm) | 3 mm per side | CMYK (per printer ICC profile); vector PDF preferred, raster backup 300 dpi |
| Presentation Deck | 1920 × 1080 px | — | sRGB; PDF at 960 × 540 pt per slide, image exports at 2560 × 1440 JPG |
| E-Commerce Product Page (Ref.) | 1440 px canvas width; hero image 1440 × 1440 px | — | sRGB; body text >= 42 px, 64 px left & right margins |
| Exhibition Backdrop (Ref.) | Per booth construction drawing | Per fabricator spec | sRGB; export 70–150 dpi based on viewing distance |

- Business cards and brochures use `3 mm` bleed on all sides. Outline text, marks, and QR codes as vectors in print PDFs. Use dark QR modules on a solid light background and test the exported files with a phone.
- Embed the printer's requested CMYK ICC profile (e.g., `Coated FOGRA39` or `Japan Color 2001 Coated`) for print; use `sRGB` for screens. Use real photography — no AI generation or repainting.
- Brochure fold creases sit at `71.25`, `142.5`, and `213.75 mm` from the left trim edge. Product hero shots may be masked cleanly in photo-editing software.

### Pre-Delivery Acceptance Checklist

Run through these 10 checks before shipping any external presentation, report, product page, or print file:

| # | Acceptance Criterion |
| --- | --- |
| **1** | Brand naming: 偶域 KIGLAND on first CN mention (then KIGLAND); always all-caps KIGLAND in EN. |
| **2** | Theme & magenta: Dark default for decks, light default for long reports; magenta <= 8% area and <= 1 focal point per slide. |
| **3** | Text contrast ≥ 4.5:1 (white on #E0106A is 4.72:1). Key graphics and axes ≥ 3:1. Keep text and overlays off faces. |
| **4** | Typography: Noto Sans SC + Outfit; CJK max weight 700; tabular-nums on tables/metrics; projection auto-shrink disabled. |
| **5** | Geometry: Sharp 0 px corners on charts, tables, blocks, and body images (exceptions only for die-cut cards R4.9 mm and product pills). |
| **6** | Brand marks: Original SVG used proportionally; clear space >= H/4; single-color crafts use *-mono-*.svg; co-branding uses 1 px divider with 0.5H gap. |
| **7** | Photography: Real-world mask photos only (no AI generation/repainting); eyes near upper third; no text/marks over face. |
| **8** | Charts & tables: <= 3 data series per chart; bars start at 0; distinguishable in grayscale; left-aligned text, right-aligned numbers, — for missing values. |
| **9** | Cards and brochures have 3 mm bleed and a safe margin of at least 4 mm. Text is outlined. QR codes use dark modules on a solid light background, measure at least 15 mm per side, have a quiet zone of at least 4 modules on all sides and pass a phone scan test. |
| **10** | Proofing & licensing: 100% physical proof printed from KIGLAND-print-test.pdf on final stock; CC BY 4.0 attribution and trademark limits respected. |

## Design Tokens, License & Governance

All compiled outputs in `tokens/` are generated deterministically from layered W3C DTCG source sets in `src/tokens/` via `scripts/build_tokens.py` (enforced by `--check` in CI). In addition to core surfaces, text, charts, and semantic states, `v1.2.0` provides WCAG-verified interactive states (`interactive.primary/secondary/ghost/disabled`), border hierarchy (`line.subtle/default/strong/accent`), keyboard focus rings (`focus.ring` + `.kig-focus-ring`), responsive breakpoints (`sm`–`2xl`), `zIndex`, and reduced-motion-safe timing tokens.

| File | Format | Intended Consumer |
| --- | --- | --- |
| [`src/tokens/`](src/tokens/$themes.json) | Layered W3C DTCG source sets + `$themes.json` | Single source of truth, Figma Tokens Studio / Variables sync |
| [`schemas/dtcg.schema.json`](schemas/dtcg.schema.json) | JSON Schema (Draft 2020-12) | Formal validation of `$type`, `$value`, `{alias}` references, and composite roles |
| [`tokens/kigland.dtcg.tokens.json`](tokens/kigland.dtcg.tokens.json) | Bundled [W3C DTCG](https://tr.designtokens.org/format/) (aliases preserved) | Style Dictionary, Terrazzo, multi-platform token compilers |
| [`tokens/kigland.tokens.css`](tokens/kigland.tokens.css) | Complete CSS Custom Properties (`light`/`dark` + `prefers-color-scheme` + `prefers-reduced-motion`) | Web apps, reports, interactive states, `.kig-tabular`, `.kig-focus-ring` |
| [`tokens/kigland.tailwind.css`](tokens/kigland.tailwind.css) | Tailwind CSS v4 `@theme` preset | Colors, interactive states, borders, focus, fonts, spacing, breakpoints, `0px` radius |
| [`tokens/kigland.shadcn.css`](tokens/kigland.shadcn.css) | shadcn/ui CSS Variables Bridge | Maps KIGLAND tokens to standard `--background`, `--primary`, `--ring`, `--radius: 0rem` |
| [`registry.json`](registry.json) & `public/r/*.json` | [shadcn Registry](https://kigland.github.io/kigland-design-system/) (`npx shadcn add`) | Copy-paste `theme`, `button`, `badge`, `card`, `alert`, `input`, `table`, `metric-card`, `scrim-card`, `report-layout`, `all` |
| [`tokens/kigland.tokens.mjs`](tokens/kigland.tokens.mjs) / [`.cjs`](tokens/kigland.tokens.cjs) / [`.d.ts`](tokens/kigland.tokens.d.ts) | ESM, CommonJS & strict TypeScript declarations (`@kigland/design-tokens`) | React, ECharts, Canvas, Node/TS tooling |
| [`tokens/kigland.pen.tokens.json`](tokens/kigland.pen.tokens.json) | Pen.dev variable map (WCAG AA) | `.pen` presentation and retail canvas templates |
| [`tokens/kigland.tokens.json`](tokens/kigland.tokens.json) | Canonical KIGLAND Spec JSON | AI agents, scripts, full spec + brand architecture + checklist |
| [`dist/KIGLAND-logos.zip`](dist/KIGLAND-logos.zip) | ZIP archive (22 files) | 18 outlined SVGs (incl. 6 mono & `favicon.svg`), 2 PNGs, 2-page A4 proof |
| [`llms.txt`](llms.txt) | Agent-readable manifest | Coding & design agents fetching raw tokens and rules |

Offline single-file HTML snapshots are attached to each [GitHub Release](https://github.com/kigland/kigland-design-system/releases).

### Versioning, License & Contact

- **Versioning (SemVer)**: `PATCH` fixes typos/tooling without changing tokens; `MINOR` adds new tokens, marks, or guidelines without breaking existing names; `MAJOR` renames or removes tokens/assets with a deprecation notice in [`CHANGELOG.md`](CHANGELOG.md). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for feedback and contribution workflow.
- **Documentation & Design Tokens**: Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — free to share and adapt with attribution to KIGLAND (Suzhou Opendoll Tech Co., Ltd.).
- **Brand Marks, Trademarks & Character Photography**: **All Rights Reserved** by Suzhou Opendoll Tech Co., Ltd. Permitted strictly for accurate reporting, approved partnerships, and scenarios defined in this guide; no commercial resale, alteration, or implied endorsement without written consent. See [`LICENSE`](LICENSE).
- **Contact**: [`service@kig.land`](mailto:service@kig.land) · [www.kig.land](https://www.kig.land)
