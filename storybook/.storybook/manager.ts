import { addons } from "storybook/manager-api";
import { create } from "storybook/theming";

const kiglandTheme = create({
  base: "dark",
  brandTitle: "KIGLAND Design System",
  brandUrl: "https://github.com/kigland/kigland-design-system",
  brandImage: "./logos/logo-mark-white.svg",
  brandTarget: "_blank",

  colorPrimary: "#E0106A",
  colorSecondary: "#FF6FA5",

  appBg: "#08080A",
  appContentBg: "#101014",
  appPreviewBg: "#F2F2F4",
  appBorderColor: "#26262E",
  appBorderRadius: 0,

  fontBase: '"Outfit", "Noto Sans SC", -apple-system, sans-serif',
  fontCode: "ui-monospace, SFMono-Regular, Menlo, monospace",

  textColor: "#FAFAFA",
  textInverseColor: "#0B0B0F",
  textMutedColor: "#9494A2",

  barTextColor: "#B6B6C1",
  barSelectedColor: "#FF6FA5",
  barHoverColor: "#FAFAFA",
  barBg: "#101014",

  inputBg: "#17171C",
  inputBorder: "#32323D",
  inputTextColor: "#FAFAFA",
  inputBorderRadius: 0,
});

addons.setConfig({
  theme: kiglandTheme,
});
