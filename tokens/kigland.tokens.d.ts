// KIGLAND Design System v1.3.1 (2026-12-29) — TypeScript declarations
// Compiled from src/tokens/; do not edit manually.

export type ThemeName = 'light' | 'dark';

export type SemanticColorToken =
  | 'bg.canvas'
  | 'bg.surface'
  | 'bg.inset'
  | 'text.primary'
  | 'text.secondary'
  | 'text.muted'
  | 'accent.fill'
  | 'accent.on-fill'
  | 'accent.text'
  | 'accent.soft'
  | 'line.subtle'
  | 'line.default'
  | 'line.strong'
  | 'line.accent'
  | 'interactive.primary.bg'
  | 'interactive.primary.bg-hover'
  | 'interactive.primary.bg-active'
  | 'interactive.primary.text'
  | 'interactive.secondary.bg'
  | 'interactive.secondary.bg-hover'
  | 'interactive.secondary.bg-active'
  | 'interactive.secondary.border'
  | 'interactive.secondary.text'
  | 'interactive.ghost.bg-hover'
  | 'interactive.disabled.bg'
  | 'interactive.disabled.text'
  | 'interactive.disabled.border'
  | 'focus.ring'
  | 'chart.focus'
  | 'chart.primary'
  | 'chart.base'
  | 'chart.grid'
  | 'chart.axis'
  | 'state.success.text'
  | 'state.success.bg'
  | 'state.warning.text'
  | 'state.warning.bg'
  | 'state.error.text'
  | 'state.error.bg'
  | 'state.info.text'
  | 'state.info.bg'
  | 'scrim.dark-full';

export interface TypographyRole {
  readonly fontFamily: readonly string[];
  readonly fontSize: string;
  readonly fontWeight: number;
  readonly lineHeight: number;
  readonly letterSpacing: string;
}

export interface KiglandTokens {
  readonly version: '1.3.1';
  readonly released: '2026-12-29';
  readonly themes: {
    readonly light: Readonly<Record<SemanticColorToken, string>>;
    readonly dark: Readonly<Record<SemanticColorToken, string>>;
  };
  readonly scrim: {
    readonly darkBottom: string;
    readonly darkLeft: string;
    readonly darkFull: string;
  };
  readonly fontFamily: {
    readonly cn: readonly string[];
    readonly latin: readonly string[];
    readonly mono: readonly string[];
  };
  readonly typography: {
    readonly web: Readonly<Record<'h1' | 'h2' | 'body' | 'footnote', TypographyRole>>;
    readonly deck: Readonly<Record<'display' | 'statement' | 'h1' | 'h2' | 'lead' | 'body' | 'label' | 'small', TypographyRole>>;
  };
  readonly space: Readonly<Record<'1' | '2' | '3' | '4' | '5' | '6', string>>;
  readonly radius: Readonly<Record<'default' | 'pill', string>>;
  readonly breakpoints: Readonly<Record<'sm' | 'md' | 'lg' | 'xl' | '2xl', string>>;
  readonly zIndex: Readonly<Record<'base' | 'sticky' | 'dropdown' | 'overlay' | 'modal' | 'toast', number>>;
  readonly motion: {
    readonly duration: Readonly<Record<'instant' | 'fast' | 'normal' | 'slow', string>>;
    readonly easing: Readonly<Record<'standard' | 'exit', string>>;
  };
}

export declare const tokens: KiglandTokens;
export declare const lightTheme: Readonly<Record<SemanticColorToken, string>>;
export declare const darkTheme: Readonly<Record<SemanticColorToken, string>>;
export default tokens;
