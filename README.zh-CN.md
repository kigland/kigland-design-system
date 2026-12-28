# KIGLAND 设计系统

[English](README.md) | **简体中文**

> 版本 `v1.0.1` · 发布于 `2026-12-28` · 公开副本供外部合作方、设计师与 AI Agent 直接读取。
> 快速下载：[`tokens/kigland.tokens.json`](tokens/kigland.tokens.json) · [`tokens/kigland.dtcg.tokens.json`](tokens/kigland.dtcg.tokens.json) · [`tokens/kigland.tokens.css`](tokens/kigland.tokens.css) · [`tokens/kigland.tailwind.css`](tokens/kigland.tailwind.css) · [`dist/KIGLAND-logos.zip`](dist/KIGLAND-logos.zip) · [`logos/`](logos/README.md)

![banner.png](art/banner.png)

## 使用说明

| 项目 | 内容 |
| --- | --- |
| **说明** | 本指南是 偶域 KIGLAND 对外公开的视觉与物料规范，面向外部合作方、媒体与设计印前伙伴。<br/>涵盖主题、配色、字体、LOGO 标志、图像、演示文稿、数据呈现等规范。 |
| **用途** | 覆盖：**演示稿、报告、图表、标志与印刷品**，暂不含软件 UX / UI / components |
| **AI / Agent 使用** | **使用 Agent 翻新 / 优化设计时**，请使用下面 Prompt：<br/>见下方 Prompt 代码块 |
| **文案要求** | 文案参照[《KIGLAND 中文文档的写作规范》](https://github.com/kigland/kigland-writing)，公开副本与附件托管在 [kigland-design-system](https://github.com/kigland/kigland-design-system)，外部读者以公开仓库为准。项目、印厂或合作方另有明确要求时，以其要求为准。 |

```text
阅读 https://github.com/kigland/kigland-design-system 中的《KIGLAND 设计系统》，把报告改成适合阅读的设计。统一标题层级、字号和间距。参考「常用图表模板」，按读者关心的问题重绘图表。保留原有数字、单位、统计口径、来源和结论。
```

## 主题与配色

演示稿默认用暗色主题。长篇报告建议用亮色主题。

![四种文字与页面背景的对比度](art/colors.png)
*四种文字与页面背景的对比度*

| 用途 | 暗色 | 亮色 | 颜色变量 |
| --- | --- | --- | --- |
| 页面背景 | <img src="art/swatch/sw-dark-08080A.png" alt="sw-dark-08080A.png" width="32"/><br/>#08080A | <img src="art/swatch/sw-light-F2F2F4.png" alt="sw-light-F2F2F4.png" width="32"/><br/>#F2F2F4 | bg.canvas |
| 内容区背景 | <img src="art/swatch/sw-dark-101014.png" alt="sw-dark-101014.png" width="32"/><br/>#101014 | <img src="art/swatch/sw-light-FFFFFF.png" alt="sw-light-FFFFFF.png" width="32"/><br/>#FFFFFF | bg.surface |
| 标题与正文 | <img src="art/swatch/sw-dark-FAFAFA.png" alt="sw-dark-FAFAFA.png" width="32"/><br/>#FAFAFA | <img src="art/swatch/sw-light-0B0B0F.png" alt="sw-light-0B0B0F.png" width="32"/><br/>#0B0B0F | text.primary |
| 辅助文字 | <img src="art/swatch/sw-dark-B6B6C1.png" alt="sw-dark-B6B6C1.png" width="32"/><br/>#B6B6C1 | <img src="art/swatch/sw-light-55555F.png" alt="sw-light-55555F.png" width="32"/><br/>#55555F | text.secondary |
| 注释 | <img src="art/swatch/sw-dark-9494A2.png" alt="sw-dark-9494A2.png" width="32"/><br/>#9494A2 | <img src="art/swatch/sw-light-62626C.png" alt="sw-light-62626C.png" width="32"/><br/>#62626C | text.muted |
| 强调文字 | <img src="art/swatch/sw-dark-FF6FA5.png" alt="sw-dark-FF6FA5.png" width="32"/><br/>#FF6FA5 | <img src="art/swatch/sw-light-A50B4D.png" alt="sw-light-A50B4D.png" width="32"/><br/>#A50B4D | accent.text |
| 品红色块 | <img src="art/swatch/sw-dark-E0106A.png" alt="sw-dark-E0106A.png" width="32"/><br/>#E0106A | <img src="art/swatch/sw-light-E0106A.png" alt="sw-light-E0106A.png" width="32"/><br/>#E0106A | accent.fill |
| 品红色块上的文字 | <img src="art/swatch/sw-dark-FFFFFF.png" alt="sw-dark-FFFFFF.png" width="32"/><br/>#FFFFFF | <img src="art/swatch/sw-light-FFFFFF.png" alt="sw-light-FFFFFF.png" width="32"/><br/>#FFFFFF | accent.onFill |

**品红色块上用白字，对比度为 4.72∶1。**品牌色 #E0106A 用于小字时，在两种页面背景上的对比度都不足。强调文字在暗底上用浅粉，在亮底上用深品红。

普通文字与背景的对比度至少为 4.5∶1，关键图形和线条至少为 3∶1。照片上叠字时，按文字下方的实际底色检查。

### 底色与状态色

分隔线色值末两位表示十六进制透明度，14 约 8%，0F 约 6%。状态色成对使用，左为文字色，右为底色。

| 用途 | 暗色 | 亮色 | 颜色变量 |
| --- | --- | --- | --- |
| 表头或内嵌区域 | <img src="art/swatch/sw-dark-17171C.png" alt="sw-dark-17171C.png" width="32"/><br/>#17171C | <img src="art/swatch/sw-light-E4E4E9.png" alt="sw-light-E4E4E9.png" width="32"/><br/>#E4E4E9 | bg.inset |
| 浅强调底 | <img src="art/swatch/sw-dark-361223.png" alt="sw-dark-361223.png" width="32"/><br/>#361223 | <img src="art/swatch/sw-light-FBE4EE.png" alt="sw-light-FBE4EE.png" width="32"/><br/>#FBE4EE | accent.soft |
| 分隔线 | <img src="art/swatch/sw-dark-FFFFFF14.png" alt="sw-dark-FFFFFF14.png" width="32"/><br/>#FFFFFF14 | <img src="art/swatch/sw-light-0B0B0F14.png" alt="sw-light-0B0B0F14.png" width="32"/><br/>#0B0B0F14 | line.subtle |
| 成功 | <img src="art/swatch/sw-dark-76E2AB-103127.png" alt="sw-dark-76E2AB-103127.png" width="64"/><br/>#76E2AB<br/>#103127 | <img src="art/swatch/sw-light-12643F-E2F6E9.png" alt="sw-light-12643F-E2F6E9.png" width="64"/><br/>#12643F<br/>#E2F6E9 | state.success |
| 警告 | <img src="art/swatch/sw-dark-FFD183-3B2911.png" alt="sw-dark-FFD183-3B2911.png" width="64"/><br/>#FFD183<br/>#3B2911 | <img src="art/swatch/sw-light-794200-FFF0CE.png" alt="sw-light-794200-FFF0CE.png" width="64"/><br/>#794200<br/>#FFF0CE | state.warning |
| 错误 | <img src="art/swatch/sw-dark-FF9D96-40191B.png" alt="sw-dark-FF9D96-40191B.png" width="64"/><br/>#FF9D96<br/>#40191B | <img src="art/swatch/sw-light-9D202A-FEE7E7.png" alt="sw-light-9D202A-FEE7E7.png" width="64"/><br/>#9D202A<br/>#FEE7E7 | state.error |
| 说明 | <img src="art/swatch/sw-dark-92C8FF-132D49.png" alt="sw-dark-92C8FF-132D49.png" width="64"/><br/>#92C8FF<br/>#132D49 | <img src="art/swatch/sw-light-17558F-E5F2FF.png" alt="sw-light-17558F-E5F2FF.png" width="64"/><br/>#17558F<br/>#E5F2FF | state.info |

### 品红用量

![accent.png](art/accent.png)

演示稿每页只突出一处重点，品红面积不超过整页的 8%。

## 字体与版式

中文用 [Noto Sans SC](https://github.com/notofonts/noto-cjk/tree/main/Sans)，英文和数字用 [Outfit](https://fonts.google.com/specimen/Outfit)。两款均为 SIL OFL 开源字体，可免费商用。演示稿的中文标题可用粗体（700），不用更粗的字重，正文用常规字重（400）。

![type.png](art/type.png)

| 使用场景 | 标题 | 正文 | 注释 |
| --- | --- | --- | --- |
| 阅读用演示稿（PDF，1920 × 1080 px） | 一级 80 px，二级 56 px | 28 px | 20 px |
| 现场投影 PPT | 36–40 pt（72–80 px） | 20–24 pt（40–48 px） | 14 pt（28 px） |
| A4 报告 | 一级 22 pt，二级 15 pt | 11 pt | 9 pt |
| 长文网页 | 一级 32 px，二级 22 px | 17 px | 14 px |

1920 × 1080 px 设计稿等比铺满 960 × 540 pt 的幻灯片时，2 px 对应 1 pt。

### 栅格与间距

阅读用演示稿分 12 栏，栏距 24 px。左右各留 120 px，上留 96 px，下留 64 px。

![grid.png](art/grid.png)

阅读用演示稿的正文行高为字号的 1.6 倍。图片和图注之间留 12 px，同组内容之间留 24 px，组与组之间至少留 48 px。

长文网页的正文宽度建议不超过 680 px，行高为字号的 1.65 倍。

A4 报告正文左右各留 28 mm，每行约 40 字。上下留 18 mm，图表左右可放宽到 18 mm。标题加粗，正文行距 17 pt，段后留 6 pt。图注和来源用 9 pt。标题与首段同页，图注紧跟图表。

### 直角与圆角

图表底板、柱条、表格、色块和正文配图用直角，圆角半径为 0。用留白或细线分组。

圆角仅用于有明确工艺或版式要求的物料，如名片裁切（R4.9 mm）和商品页的胶囊标签。标志、数据圆点和人像圆盘保留原形。

## 标志

![marks.png](art/marks.png)

面具图形标和「偶域 KIGLAND」字样为注册商标，开源人形 OPENDOLL 标识归苏州开源人形科技有限公司所有。

演示封面和对外主视觉默认用独立面具图形标。需要注明运营主体或放到合作墙页脚时，使用开源人形 OPENDOLL 标识。

| LOGO 版本与使用场景 | 预览 | 下载原件 |
| --- | --- | --- |
| **白色图形标**<br/>演示封面等深色背景 | <img src="art/preview-01.png" alt="preview-01.png" width="140"/> | [`logo-mark-white.svg`](logos/logo-mark-white.svg) |
| **黑色图形标**<br/>演示封面、报告封面的浅色区域 | <img src="art/preview-02.png" alt="preview-02.png" width="140"/> | [`logo-mark-black.svg`](logos/logo-mark-black.svg) |
| **白色图形标，上下留白**<br/>深底方形头像或应用图标 | <img src="art/preview-03.png" alt="preview-03.png" width="140"/> | [`logo-mark.svg`](logos/logo-mark.svg) |
| **白色图形标，透明底**<br/>深色背景，需要 PNG 时 | <img src="art/preview-04.png" alt="preview-04.png" width="140"/> | [`logo-icon-white.png`](logos/logo-icon-white.png) |
| **单色黑色图形标**<br/>浅底单色工艺（烫金、丝印、印章、激光雕刻） | <img src="art/preview-05.png" alt="preview-05.png" width="140"/> | [`logo-mark-mono-black.svg`](logos/logo-mark-mono-black.svg) |
| **单色白色图形标**<br/>深底单色工艺（丝印、刺绣、压印） | <img src="art/preview-06.png" alt="preview-06.png" width="140"/> | [`logo-mark-mono-white.svg`](logos/logo-mark-mono-white.svg) |
| **墨色横标**<br/>白底或浅底横版署名 | <img src="art/preview-07.png" alt="preview-07.png" width="140"/> | [`KIGLAND-card-dark.svg`](logos/KIGLAND-card-dark.svg) |
| **白色横标**<br/>深色封面或折页横版署名 | <img src="art/preview-08.png" alt="preview-08.png" width="140"/> | [`KIGLAND-fold-white.svg`](logos/KIGLAND-fold-white.svg) |
| **深棕色图形标，透明底**<br/>浅底商品页，单独展示面具 | <img src="art/preview-09.png" alt="preview-09.png" width="140"/> | [`logo-icon-dark.png`](logos/logo-icon-dark.png) |
| **白色组合标**<br/>深底商品页，同时展示品牌名 | <img src="art/preview-10.png" alt="preview-10.png" width="140"/> | [`logo-lockup.svg`](logos/logo-lockup.svg) |
| **墨色组合标**<br/>浅底商品页，同时展示品牌名 | <img src="art/preview-11.png" alt="preview-11.png" width="140"/> | [`logo-lockup-dark.svg`](logos/logo-lockup-dark.svg) |
| **白色组合标，透明底**<br/>深底商品页，需要 PNG 时 | <img src="art/preview-12.png" alt="preview-12.png" width="140"/> | [`logo-full-white.png`](logos/logo-full-white.png) |
| **墨色公司署名，透明底**<br/>公司介绍或页脚已有浅色背景 | <img src="art/preview-13.png" alt="preview-13.png" width="140"/> | [`OPENDOLL-ink.svg`](logos/OPENDOLL-ink.svg) |
| **墨色公司署名，自带浅底**<br/>展会背板或照片上需加浅色底板 | <img src="art/preview-14.png" alt="preview-14.png" width="140"/> | [`OPENDOLL-ink-on-paper.svg`](logos/OPENDOLL-ink-on-paper.svg) |
| **白色公司署名，透明底**<br/>深色合作墙或已有深色背景 | <img src="art/preview-15.png" alt="preview-15.png" width="140"/> | [`OPENDOLL-white.svg`](logos/OPENDOLL-white.svg) |
| **白色公司署名，自带近黑底**<br/>深底公司介绍或展会背板 | <img src="art/preview-16.png" alt="preview-16.png" width="140"/> | [`OPENDOLL-reverse-on-black.svg`](logos/OPENDOLL-reverse-on-black.svg) |

墨色和白色横标对应浅底与深底横版署名，按底色选用原件即可。商品页组合标分深底白标与浅底墨标，保留「KIG.LAND」中的点号；正文中的品牌名写作「偶域 KIGLAND」。

标志包（13 份转曲 SVG、3 份 PNG 和印刷校样）[`KIGLAND-logos.zip`](dist/KIGLAND-logos.zip)

### 标志保护区与最小宽度

标志四周留白至少为标志高度的 1/4。高 48 px 时，至少留 12 px。

在屏幕上，图形标建议至少宽 40 px，横标和公司署名 144 px，商品页组合标 160 px。

![clearance.png](art/clearance.png)

标志等比缩放，标准版本保留 0.5 后层透明度。按实际尺寸检查两层面具、圆孔和星形镂空，印刷前用标志包内的校样试印。丝印、烫金、刺绣或激光雕刻等单色工艺，直接使用无透明度单色图形标；如需单色组合标，请联系 service@kig.land。

### 标志误用

![misuse.png](art/misuse.png)

不要拉伸标志、更换颜色或添加投影。照片背景杂乱时，把标志移到纯色区域。

## 影像

优先选用真人佩戴头壳的实拍照片。Remi 是 KIGLAND 的官方代表角色，人物示例统一用新版造型，见下图。演示保留现场环境和光影，商品主图可以抠图。外部媒体和合作方如需官方图库，请联系 service@kig.land。

横版、竖版和方形分别裁切。按人像摄影的三分法，把眼睛放在画面上方约三分之一处，人物占画面约七成。景别越近，头顶留白越少。

封面和下方左图有意略裁 Remi 的耳尖，让脸在画面中占更大比例，视线自然落在人物的眼睛和表情上。猫耳轮廓仍要清晰，发饰要完整。商品页可用脸部特写。演示封面和名片背面可用抠图加圆盘。

![crop.png](art/crop.png)

文字、标志和装饰不能压在脸上。标题和标志放在画面留白处。背景杂乱时，把图文分开排。照片可以延伸到版边。用对齐和留白区分内容，少用边框。

## 数据呈现

### 图表配色

![series.png](art/series.png)

单图最多用三种数据色，分类超过三组时合并次要项为「其他」，或拆成并列小图。同组数据跨图保持配色、线型和标记一致。强调折线用 chart.focus，柱条用 accent.fill，文字用 accent.text。chart.axis 只画坐标轴线，刻度文字改用 text.primary 或 text.muted。柱条从零起画，黑白打印也应能区分各组。

| 用途 | 暗色 | 亮色 | 颜色变量 |
| --- | --- | --- | --- |
| 强调数据 | <img src="art/swatch/sw-dark-FF6FA5.png" alt="sw-dark-FF6FA5.png" width="32"/><br/>#FF6FA5 | <img src="art/swatch/sw-light-E0106A.png" alt="sw-light-E0106A.png" width="32"/><br/>#E0106A | chart.focus |
| 主要数据 | <img src="art/swatch/sw-dark-FAFAFA.png" alt="sw-dark-FAFAFA.png" width="32"/><br/>#FAFAFA | <img src="art/swatch/sw-light-0B0B0F.png" alt="sw-light-0B0B0F.png" width="32"/><br/>#0B0B0F | chart.primary |
| 对照数据 | <img src="art/swatch/sw-dark-B6B6C1.png" alt="sw-dark-B6B6C1.png" width="32"/><br/>#B6B6C1 | <img src="art/swatch/sw-light-55555F.png" alt="sw-light-55555F.png" width="32"/><br/>#55555F | chart.base |
| 网格线 | <img src="art/swatch/sw-dark-FFFFFF0F.png" alt="sw-dark-FFFFFF0F.png" width="32"/><br/>#FFFFFF0F | <img src="art/swatch/sw-light-0B0B0F0F.png" alt="sw-light-0B0B0F0F.png" width="32"/><br/>#0B0B0F0F | chart.grid |
| 坐标轴 | <img src="art/swatch/sw-dark-82828E.png" alt="sw-dark-82828E.png" width="32"/><br/>#82828E | <img src="art/swatch/sw-light-777781.png" alt="sw-light-777781.png" width="32"/><br/>#777781 | chart.axis |

### 常用图表模板

模板可按需选用，也可自行设计。数据均为虚构。估算时可在图下注明方法。

各组数值是多少？ **并列指标**

![dataviz-metrics.png](art/dataviz-metrics.png)

每类有几件？ **图标阵列**

![dataviz-icons.png](art/dataviz-icons.png)

各方案相差多少？ **点阵图**

![dataviz-dots.png](art/dataviz-dots.png)

总量和构成有何不同？ **堆叠条形图**

![dataviz-composition.png](art/dataviz-composition.png)

同一项在各组占多少？ **并列环形图**

![dataviz-rings.png](art/dataviz-rings.png)

如何兼顾占比和明细？ **环形图配条形图或明细表**

![dataviz-breakdown.png](art/dataviz-breakdown.png)

数值随时间怎么变？ **折线图**

![dataviz-trend.png](art/dataviz-trend.png)

各组上下限是多少？ **区间对比图**

![dataviz-range.png](art/dataviz-range.png)

### 表格

表格中的文字左对齐，数字右对齐，小数按小数点对齐。同列共用的单位写在表头，跨页时重复表头。用「—」表示缺失值，并在表下注明含义。数值为零时写 0。

## 场景与交付

### 现场演示

![投影示例（标题 38 pt，正文 22 pt）。图为活动现场的官方角色 Remi。](art/talk.png)
*投影示例（标题 38 pt，正文 22 pt）。图为活动现场的官方角色 Remi。*

一页讲一个重点，细节留给讲者。关键数字和单位的字号不小于正文。出处等补充信息可用 14 pt。

按投影字号排版，关闭文本框自动缩小。文字放不下时，精简或拆页。

PPT 优先嵌入字体。缺少原字体时，可试用微软雅黑（Windows）或苹方（macOS），英文和数字可用 Arial。

现场检查缺字、换行和溢出。在最后一排试读标题、正文、关键数字和单位。

### 印刷品

![print.png](art/print.png)

出血是裁切线外多印的部分，通常每边 2–3 mm。文字和标志距裁切边至少 4 mm。以印厂要求为准。

送印前确认出血、色彩配置和格式。导出后核对尺寸、图片分辨率和字体嵌入或转曲情况。

用正式纸张按成品尺寸打样，检查品红、暗部层次、标志镂空和小字。再次印刷时，按同种纸张和工艺的签样核对颜色。

品红的 CMYK 和 Pantone 标准色值待定，送印前以正式纸张打样签样为准。

### 交付标准

电商商品页与展会背板两行仅作参考示例；实际尺寸、色彩配置和导出规格以合作方或搭建方图纸为准。表中「—」表示不适用。

| 物料 | 成品尺寸 | 出血 | 文件与颜色 |
| --- | --- | --- | --- |
| 名片 | 90 × 54 mm，圆角 R4.9 mm | 每边 3 mm | CMYK（默认 Coated FOGRA39，以印厂为准）；矢量 PDF 含裁切框和出血框 |
| 折页 | 展开 285 × 210 mm，四栏各 71.25 mm | 每边 3 mm | CMYK（按印厂指定配置）；优先矢量 PDF，位图交付用 300 dpi |
| 演示稿 | 1920 × 1080 px | — | sRGB；PDF 每页 960 × 540 pt，导出图 2560 × 1440 JPG |
| 电商商品页（参考） | 画布宽 1440 px，主图 1440 × 1440 px | — | sRGB；正文不小于 42 px，左右各留 64 px |
| 展会背板（参考） | 按搭建方图纸确定 | 按搭建方要求 | sRGB；按视距导出 70–150 dpi |

名片和折页每边出血 3 mm。送印 PDF 中的文字、标志和二维码转为矢量路径。二维码用浅底，导出后扫码验证。

印刷品按印厂要求嵌入 CMYK 色彩配置（如 Coated FOGRA39 或 Japan Color 2001 Coated）。屏幕物料用 sRGB。照片用实拍，不用 AI 生成或重绘。

折页三道折痕距左裁边 71.25、142.5、213.75 mm。商品主图可抠图，由修图软件完成。

## 设计变量与下载

设计变量（Design Token）是颜色、字号等数值的名称。附件含规范参数与选图建议，供设计工具、前端与 Agent 读取。

本文档与设计变量采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans) 许可，可署名引用。标志与商标保留所有权利，仅限按本规范用于报道、合作与约定场景；未经书面授权，不得用于商业售卖或暗示官方背书。

v1.0.1（2026-12-28），设计变量文件 [`kigland.tokens.json`](tokens/kigland.tokens.json)，公开仓库 [kigland-design-system](https://github.com/kigland/kigland-design-system) 同步提供 W3C DTCG、CSS 与 Tailwind v4 格式。品牌授权、官方图库与合作咨询联系 [service@kig.land](mailto:service@kig.land)（[www.kig.land](https://www.kig.land)）。

### 更新记录

v1.0.1（2026-12-28）统一黑白图形标几何与比例（512 × 466），新增单色实色图形标与浅底商品页组合标，重绘印刷校样，补充 W3C DTCG 与 Tailwind v4 变量，GitHub 默认文档切换为英文并提供中文版，修正字体链接与文档评论权限。

v1.0.0（2026-12-28）首个对外公开定版。新增公开仓库、CC BY 4.0 许可与联系入口，补全品牌主体说明，清理配图证件信息，统一标志参数并新增透明底白色公司署名，净化设计变量文件。

## 同步更新

本仓库为《KIGLAND 设计系统》的对外公开副本，与[飞书主文档](https://jafq11jkbyg.feishu.cn/docx/ChUCdjSXaoNCGuxmDaFcVbaDnFd)保持同步。外部读者与 Agent 以本仓库为准。
