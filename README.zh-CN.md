# KIGLAND 设计系统

[English](README.md) | **简体中文** · [**在线 Storybook**](https://kigland.github.io/kigland-design-system/) · [shadcn 组件库](registry.json) · [变更日志](CHANGELOG.md) · [参与贡献](CONTRIBUTING.md) · [`llms.txt`](llms.txt)

> 版本 `v1.3.2` · 更新于 `2026-12-29` · 公开副本供外部合作方、设计师、前端与 AI Agent 直接读取。
> 常用文件和链接　[**在线 Storybook**](https://kigland.github.io/kigland-design-system/) · [`registry.json`](registry.json) · [`src/tokens/`](src/tokens/$themes.json) · [`kigland.dtcg.tokens.json`](tokens/kigland.dtcg.tokens.json) · [`kigland.tokens.css`](tokens/kigland.tokens.css) · [`kigland.shadcn.css`](tokens/kigland.shadcn.css) · [`kigland.tailwind.css`](tokens/kigland.tailwind.css) · [`kigland.tokens.mjs`](tokens/kigland.tokens.mjs) · [`KIGLAND-logos.zip`](dist/KIGLAND-logos.zip)

![封面左侧是品红色小字「KIGLAND / DESIGN SYSTEM」、白色标题「品牌视觉规范」和灰色副标题「标志、配色、字体与影像」，右侧是 Remi 的现场照片。](art/banner.png)

## 使用说明

| 项目 | 内容 |
| --- | --- |
| **说明** | 这份指南供偶域 KIGLAND 的合作方、媒体、设计师和印前人员使用。<br/>内容涵盖主题、配色、字体、标志、影像、演示稿和数据呈现。 |
| **用途** | 适用于**演示稿、报告、图表、标志和印刷品**，暂不涉及软件的用户体验、界面设计和组件。 |
| **AI / Agent 使用** | 请 Agent 重新排版报告时，可使用以下提示词。 |
| **文案要求** | 文案参照[《KIGLAND 中文文档的写作规范》](https://github.com/kigland/kigland-writing)。公开副本和附件见 [kigland-design-system](https://github.com/kigland/kigland-design-system)。外部读者以公开仓库为准。项目、印厂或合作方另有明确要求时，以其要求为准。 |

```text
阅读 https://github.com/kigland/kigland-design-system 中的《KIGLAND 设计系统》，把报告改成适合阅读的设计。统一标题层级、字号和间距。参考「常用图表模板」，按读者关心的问题重绘图表。保留原有数字、单位、统计口径、来源和结论。
```

### 设计原则

设计新物料或联名物料时，如果没有对应的规范，可参考以下四条原则。

**1. 突出角色。**用真人佩戴头壳的照片表现角色的神态。底色、字体和线条尽量简洁，让读者先看到角色。

**2. 每页只突出一个重点。**用留白和细线分组，少用边框和渐变。用一处品红强调重点，面积不超过演示稿单页的 8%。

**3. 使用实拍照片。**拍摄人物和产品时，保留现场的光影。不用 AI 生成或重绘产品照片。

**4. 让图文易读。**图表和色块用直角，表格和指标用等宽数字。文字和图形与背景的对比度要达标。文案要清楚，语气温和，不夸大。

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

普通文字与背景的对比度至少为 4.5∶1，关键图形和线条至少为 3∶1。照片上叠字时，按文字下方的实际背景检查对比度。现场演示建议把文字放在纯色区，不推荐用暗色渐变衔接照片。

除了颜色，图表和状态提示还要用线型、标记或文字区分信息。例如，用实线和虚线、实心点和空心点区分两组数据。这样，红绿色盲读者也能读懂图表，黑白打印后也能区分各组。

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

阅读用演示稿的正文行高为字号的 1.6 倍。统一间距标尺为 4 / 12 / 24 / 48 / 80 / 128 px：图文留 12 px，组内留 24 px，组间至少留 48 px，大节间隔 80 px。

表格与核心指标开启等宽数字（tabular-nums），便于纵向对齐。中文与英文、数字之间留一个半角空格，中文全角标点前后不加空格。标签字距用 0.12 em，中文正文微调 0.02 em；演示大字阶（display 160、statement 112、lead 40、label 24）见设计变量文件。

长文网页的正文宽度建议不超过 680 px，行高为字号的 1.65 倍。

A4 报告正文左右各留 28 mm，每行约 40 字。上下留 18 mm，图表左右可放宽到 18 mm。标题加粗，正文行距 17 pt，段后留 6 pt。图注和来源用 9 pt。标题与首段同页，图注紧跟图表。

### 直角与圆角

图表底板、柱条、表格、色块和正文配图用直角，圆角半径为 0。用留白或细线分组。

圆角仅用于有明确工艺或版式要求的物料，如名片裁切（R4.9 mm）和商品页的胶囊标签。标志、数据圆点和人像圆盘保留原形。

### 图标

功能与数据图标基于 24 px 网格，统一用 1.5–2 px 单色描边（取 text.primary、text.secondary 或 accent.text）；同组不混用描边与实心，不用多彩渐变或拟物立体图标。

### 二维码

**二维码的码点和三个定位方块必须用深色**，首选黑码白底。码点也可用墨色（#0B0B0F），背景用纯白（#FFFFFF）或浅灰（#F2F2F4）实底。

在深色页面或照片上，给二维码单独加白底。不要反白或使用亮色码点，以免部分设备无法识别。

四周各留至少 4 个模块宽的空白（静区）。一个模块是二维码中最小的方格。印刷时二维码边长不小于 15 mm。送印 PDF 中的二维码转为矢量路径，导出后用手机按成品尺寸试扫。

## 标志

![marks.png](art/marks.png)

面具图形标和「偶域 KIGLAND」字样为注册商标，开源人形 OPENDOLL 标识归苏州开源人形科技有限公司所有。

演示封面和对外主视觉默认用独立面具图形标。需要注明运营主体或放到合作墙页脚时，使用开源人形 OPENDOLL 标识。

| LOGO 版本与使用场景 | 预览 | 下载原件 |
| --- | --- | --- |
| **白色图形标**<br/>演示封面等深色背景 | <img src="art/preview-01.png" alt="preview-01.png" width="140"/> | [`logo-mark-white.svg`](logos/logo-mark-white.svg) |
| **黑色图形标**<br/>报告封面、浅底商品页等浅色区域 | <img src="art/preview-02.png" alt="preview-02.png" width="140"/> | [`logo-mark-black.svg`](logos/logo-mark-black.svg) |
| **白色图形标，上下留白**<br/>深底方形头像或应用图标 | <img src="art/preview-03.png" alt="preview-03.png" width="140"/> | [`logo-mark.svg`](logos/logo-mark.svg) |
| **白色图形标，透明底**<br/>深色背景，需要 PNG 时 | <img src="art/preview-04.png" alt="preview-04.png" width="140"/> | [`logo-icon-white.png`](logos/logo-icon-white.png) |
| **单色黑色图形标**<br/>浅底单色工艺（烫金、丝印、印章、激光雕刻） | <img src="art/preview-05.png" alt="preview-05.png" width="140"/> | [`logo-mark-mono-black.svg`](logos/logo-mark-mono-black.svg) |
| **单色白色图形标**<br/>深底单色工艺（丝印、刺绣、压印） | <img src="art/preview-06.png" alt="preview-06.png" width="140"/> | [`logo-mark-mono-white.svg`](logos/logo-mark-mono-white.svg) |
| **网页图标 Favicon**<br/>浏览器标签页、书签与应用源图标（512 × 512） | <img src="art/preview-07.png" alt="preview-07.png" width="140"/> | [`favicon.svg`](logos/favicon.svg) |
| **墨色横标**<br/>白底或浅底横版署名 | <img src="art/preview-08.png" alt="preview-08.png" width="140"/> | [`KIGLAND-card-dark.svg`](logos/KIGLAND-card-dark.svg) |
| **白色横标**<br/>深色封面或折页横版署名 | <img src="art/preview-09.png" alt="preview-09.png" width="140"/> | [`KIGLAND-fold-white.svg`](logos/KIGLAND-fold-white.svg) |
| **单色黑色横标**<br/>浅底单色印刷、包装盒与手提袋 | <img src="art/preview-10.png" alt="preview-10.png" width="140"/> | [`KIGLAND-card-mono-black.svg`](logos/KIGLAND-card-mono-black.svg) |
| **单色白色横标**<br/>深底单色丝印、服饰与包装 | <img src="art/preview-11.png" alt="preview-11.png" width="140"/> | [`KIGLAND-fold-mono-white.svg`](logos/KIGLAND-fold-mono-white.svg) |
| **白色组合标**<br/>深底商品页，同时展示 KIG.LAND | <img src="art/preview-12.png" alt="preview-12.png" width="140"/> | [`logo-lockup.svg`](logos/logo-lockup.svg) |
| **墨色组合标**<br/>浅底商品页，同时展示 KIG.LAND | <img src="art/preview-13.png" alt="preview-13.png" width="140"/> | [`logo-lockup-dark.svg`](logos/logo-lockup-dark.svg) |
| **白色组合标，透明底**<br/>深底商品页，需要 PNG 时 | <img src="art/preview-14.png" alt="preview-14.png" width="140"/> | [`logo-full-white.png`](logos/logo-full-white.png) |
| **墨色公司署名，透明底**<br/>公司介绍或页脚已有浅色背景 | <img src="art/preview-15.png" alt="preview-15.png" width="140"/> | [`OPENDOLL-ink.svg`](logos/OPENDOLL-ink.svg) |
| **墨色公司署名，自带浅底**<br/>展会背板或照片上需加浅色底板 | <img src="art/preview-16.png" alt="preview-16.png" width="140"/> | [`OPENDOLL-ink-on-paper.svg`](logos/OPENDOLL-ink-on-paper.svg) |
| **白色公司署名，透明底**<br/>深色合作墙或已有深色背景 | <img src="art/preview-17.png" alt="preview-17.png" width="140"/> | [`OPENDOLL-white.svg`](logos/OPENDOLL-white.svg) |
| **白色公司署名，自带近黑底**<br/>深底公司介绍或展会背板 | <img src="art/preview-18.png" alt="preview-18.png" width="140"/> | [`OPENDOLL-reverse-on-black.svg`](logos/OPENDOLL-reverse-on-black.svg) |
| **单色黑色公司署名**<br/>浅底单色印刷、公函与印章 | <img src="art/preview-19.png" alt="preview-19.png" width="140"/> | [`OPENDOLL-mono-black.svg`](logos/OPENDOLL-mono-black.svg) |
| **单色白色公司署名**<br/>深底单色丝印与包装署名 | <img src="art/preview-20.png" alt="preview-20.png" width="140"/> | [`OPENDOLL-mono-white.svg`](logos/OPENDOLL-mono-white.svg) |

墨色和白色横标对应浅底与深底横版署名，按底色选用原件。商品页组合标分深底白标与浅底墨标，浅底单独用面具时改用 logo-mark-black.svg（原深棕色位图 logo-icon-dark.png 已于 v1.1.0 停用）。

标志包（18 份转曲 SVG、2 份 PNG 和双页印刷校样）[`KIGLAND-logos.zip`](dist/KIGLAND-logos.zip)

### 标志保护区与最小宽度

标志四周留白至少为标志高度的 1/4。高 48 px 时，至少留 12 px。

在屏幕上显示标志时，建议图形标至少宽 40 px，横标和公司署名至少宽 144 px，商品页组合标至少宽 160 px。

![clearance.png](art/clearance.png)

标志等比缩放，标准版本保留 0.5 后层透明度。印刷前按 100% 打印标志包内的双页校样，检查两层面具、圆孔和星形镂空。丝印、烫金、刺绣、激光雕刻或印章等单色工艺，直接使用 6 份零透明度单色实色原件（*-mono-*.svg）。

### 标志误用

![misuse.png](art/misuse.png)

不要拉伸标志、更换颜色或添加投影。照片背景杂乱时，把标志移到纯色区域。

### 品牌架构与联合署名

品牌名、域名、公司署名和角色名各有用途，按下表选用，不要混用。

| 品牌层级 | 定位 | 使用边界 |
| --- | --- | --- |
| **偶域 KIGLAND** | 消费主品牌（头壳与 M.A.G.I.C 产品线） | 中文首提写全称「偶域 KIGLAND」，后文写「KIGLAND」；英文一律全大写。 |
| **KIG.LAND** | 官网域名与商品页组合标 | 仅在商品页图形组合标和网址中保留点号；正文中不把 KIG.LAND 当品牌名。 |
| **开源人形 OPENDOLL** | 运营主体（苏州开源人形科技有限公司） | 用于公司披露、页脚、合作墙与法律声明；与主视觉品牌标分开摆放。 |
| **Remi** | 官方代表角色 | 人物示例统一用新版造型实拍；文字、标志和装饰不压面部。 |
| **联名与授权合作方** | IP 授权 SKU、展会与渠道联名 | 主合作方居左，视觉等高，同底色；配色冲突时双方切单色版。 |

![联合署名几何规范：两侧标志视觉等高（H），1 px 细竖线居中，左右各留 0.5H，外周留白 ≥ 0.25H。](art/cobranding.png)
*联合署名几何规范：两侧标志视觉等高（H），1 px 细竖线居中，左右各留 0.5H，外周留白 ≥ 0.25H。*

联合海报或活动墙中，主合作方居左，双方标志视觉等高，中间加 1 px 细竖线并各留 0.5H。双方底色一致；若彩色标反差冲突，双方同时改用单色版。

## 影像

优先选用真人佩戴头壳的实拍照片。Remi 是 KIGLAND 的官方代表角色，人物示例统一用新版造型，见下图。演示保留现场环境和光影，商品主图可以抠图。外部媒体和合作方如需官方图库，请联系 service@kig.land。

横版、竖版和方形分别裁切。按人像摄影的三分法，把眼睛放在画面上方约三分之一处，人物占画面约七成。景别越近，头顶留白越少。

封面和下方左图有意略裁 Remi 的耳尖，让脸在画面中占更大比例，视线自然落在人物的眼睛和表情上。猫耳轮廓仍要清晰，发饰要完整。商品页可用脸部特写。演示封面和名片背面可用抠图加圆盘。

![crop.png](art/crop.png)

文字、标志和装饰不能压在脸上。标题和标志放在画面留白处。背景杂乱时，把图文分开排。照片可以延伸到版边。用对齐和留白区分内容，少用边框。

## 数据呈现

### 图表配色

![series.png](art/series.png)

每张图最多用三种数据色。类别超过三组时，把次要项合并为「其他」，或拆成并列的小图。同一组数据在不同图中要用相同的颜色、线型和标记。

重点折线用 chart.focus，柱条用 accent.fill，强调文字用 accent.text。坐标轴线用 chart.axis，刻度文字用 text.primary 或 text.muted。柱条从零起画，黑白打印时也要能区分各组。

| 用途 | 暗色 | 亮色 | 颜色变量 |
| --- | --- | --- | --- |
| 强调数据 | <img src="art/swatch/sw-dark-FF6FA5.png" alt="sw-dark-FF6FA5.png" width="32"/><br/>#FF6FA5 | <img src="art/swatch/sw-light-E0106A.png" alt="sw-light-E0106A.png" width="32"/><br/>#E0106A | chart.focus |
| 主要数据 | <img src="art/swatch/sw-dark-FAFAFA.png" alt="sw-dark-FAFAFA.png" width="32"/><br/>#FAFAFA | <img src="art/swatch/sw-light-0B0B0F.png" alt="sw-light-0B0B0F.png" width="32"/><br/>#0B0B0F | chart.primary |
| 对照数据 | <img src="art/swatch/sw-dark-B6B6C1.png" alt="sw-dark-B6B6C1.png" width="32"/><br/>#B6B6C1 | <img src="art/swatch/sw-light-55555F.png" alt="sw-light-55555F.png" width="32"/><br/>#55555F | chart.base |
| 网格线 | <img src="art/swatch/sw-dark-FFFFFF0F.png" alt="sw-dark-FFFFFF0F.png" width="32"/><br/>#FFFFFF0F | <img src="art/swatch/sw-light-0B0B0F0F.png" alt="sw-light-0B0B0F0F.png" width="32"/><br/>#0B0B0F0F | chart.grid |
| 坐标轴 | <img src="art/swatch/sw-dark-82828E.png" alt="sw-dark-82828E.png" width="32"/><br/>#82828E | <img src="art/swatch/sw-light-777781.png" alt="sw-light-777781.png" width="32"/><br/>#777781 | chart.axis |

### 常用图表模板

可按比较的内容选用以下图表，也可以自行设计。示例数据均为虚构。使用估算值时，可在图下注明估算方法。

用**并列指标**比较各组的同一项数据，例如不同场次的到场人数。

![dataviz-metrics.png](art/dataviz-metrics.png)

物品较少时，可以用**图标阵列**按类别或状态分组。图中每个图标代表一台相机。

![dataviz-icons.png](art/dataviz-icons.png)

用**点阵图**比较三种方案下的接待人数。每个实心点代表 5 人。

![合影区每日可接待人数。三种方案分别可接待 100、140 和 200 人，数据均为虚构。](art/dataviz-dots.png)

**堆叠条形图**同时显示总量和构成。长条的总长度表示该场的到场人数，两段分别表示提前预约和现场报名的人数。

![dataviz-composition.png](art/dataviz-composition.png)

**并列环形图**适合比较同一类别在各组中的占比。品红色圆弧表示新学员的占比，圆心标出每期的总人数。

![dataviz-rings.png](art/dataviz-rings.png)

用**环形图**突出一项占比，再配上**条形图或明细表**，列出各项的人数和占比。

![dataviz-breakdown.png](art/dataviz-breakdown.png)

**折线图**展示数据随时间的变化。图中用实线和虚线区分两届展会，便于比较每天的到场人数。

![dataviz-trend.png](art/dataviz-trend.png)

**区间对比图**适合比较各组的上下限。图中用空心点表示最短等候时间，实心点表示最长等候时间。

![dataviz-range.png](art/dataviz-range.png)

### 表格

表格中的文字左对齐，数字右对齐，小数按小数点对齐。同列共用的单位写在表头，跨页时重复表头。用「—」表示缺失值，并在表下注明含义。数值为零时写 0。

## 场景与交付

### 现场演示

![正例用白字配品红底突出「一个重点」，左下角是灰色页脚，右侧是 Remi 实拍。下方四个反例分别展示只改字色、渐变压暗人脸、数字卡片盖过标题和裁掉嘴与下巴。](art/talk.png)

<p align="center"><sub>模板说明　标题 40 pt，正文 24 pt，左下角的灰色页脚 14 pt。</sub></p>

封面和内容页的照片从同一位置开始。标题需要强调时，只给关键词加品红底，字用白色。并排展示头壳时，逐张调整取景，保留完整的脸。

每页只讲一个重点，细节由讲者补充。关键数字和单位至少与正文一样大。来源等注释可用 14 pt。

按现场投影的字号排版，关闭文本框的自动缩小功能。文字放不下时，精简内容或分成多页。

制作 PPT 时，优先嵌入字体。如果缺少原字体，Windows 可试用微软雅黑，macOS 可试用苹方。英文和数字可用 Arial。

现场播放时，检查有无缺字、换行不当或文字溢出。到最后一排试读标题、正文、关键数字和单位。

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

名片和折页每边出血 3 mm。送印 PDF 中的文字、标志和二维码转为矢量路径。二维码用深色码点配浅色实底，导出后用手机试扫。

印刷品按印厂要求嵌入 CMYK 色彩配置（如 Coated FOGRA39 或 Japan Color 2001 Coated）。屏幕物料用 sRGB。照片用实拍，不用 AI 生成或重绘。

折页三道折痕距左裁边 71.25、142.5、213.75 mm。商品主图可抠图，由修图软件完成。

### 交付前验收自检

提交演示稿、报告、商品页或印刷稿前，请核对下表中的十项要求。

| 检查项 | 验收标准 |
| --- | --- |
| **1. 品牌称呼** | 中文首提写「偶域 KIGLAND」，后文写「KIGLAND」；英文全大写。 |
| **2. 主题与品红** | 演示稿默认暗色，长报告默认亮色；单页品红不超过 8%，最多突出一处。 |
| **3. 对比度与遮罩** | 正文 ≥ 4.5∶1，关键图形 ≥ 3∶1。文字和遮罩不压住人脸。 |
| **4. 字体与数字** | 用 Noto Sans SC + Outfit；中文最粗 700；表格和指标开等宽数字。 |
| **5. 直角几何** | 图表、表格、色块和正文配图用直角；名片 R4.9 mm 与商品胶囊除外。 |
| **6. 标志与联名** | 原件等比缩放，留白 ≥ H/4；单色工艺用 mono 标；联名竖线各留 0.5H。 |
| **7. 实拍影像** | 用真实佩戴实拍，不用 AI 生成或重绘；眼睛在上方 1/3，图文不遮脸。 |
| **8. 图表与表格** | 单图 ≤ 3 色，柱条从零起画，黑白可辨；文字左对齐，数字右对齐。 |
| **9. 印前与二维码** | 名片和折页每边出血 3 mm，安全距 ≥ 4 mm，文字转曲。二维码用深色码点配浅色实底，边长 ≥ 15 mm，四周静区 ≥ 4 个模块，手机扫码通过。 |
| **10. 打样与授权** | 送印前按 100% 打印校样签样；遵守 CC BY 4.0 署名与商标范围。 |

## 设计变量与下载

设计变量（Design Token）是颜色、字号等数值的名称。附件列出这些参数和图表选用建议，供设计工具、前端开发人员和 Agent 使用。

本文档与设计变量采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans) 许可，可署名引用。标志与商标保留所有权利，仅限按本规范用于报道、合作与约定场景；未经书面授权，不得用于商业售卖或暗示官方背书。

v1.3.2（2026-12-29）　[下载设计变量文件 `kigland.tokens.json`](tokens/kigland.tokens.json)

公开仓库 [kigland-design-system](https://github.com/kigland/kigland-design-system) 提供分层的 W3C DTCG 源文件（`src/tokens/` 与 `$themes.json`），以及 CSS、Tailwind v4 和 shadcn 的样式文件。`@kigland/design-tokens` 支持 ESM、CJS 和 TypeScript。仓库还提供 `.pen` 变量映射和 `llms.txt`。

可在 [Storybook](https://kigland.github.io/kigland-design-system/) 预览组件，通过 shadcn/ui 组件注册表安装（`npx shadcn@latest add https://kigland.github.io/kigland-design-system/r/all.json`）。

如需品牌授权、官方图库或洽谈合作，请联系 [service@kig.land](mailto:service@kig.land)（[www.kig.land](https://www.kig.land)）。

### 更新记录

v1.3.2（2026-12-29）重做中英文封面。英文沿用原版左右结构，去掉 slogan，标题改为「Brand visual guidelines」。中英文都加上小号品红字，标题保持大字号。设计变量数值不变。

v1.3.1（2026-12-29）改写八种图表的选用说明，简化点阵图标题。对齐封面和现场演示的图文位置，补充标题强调、渐变、数字卡片和人像裁切的正误对照。将二维码单列一节，明确要求深色码点配浅色实底。

v1.3.0（2026-12-28）新增 shadcn/ui 组件注册表与在线 Storybook（GitHub Pages）：`scripts/build_tokens.py` 自动编译 `tokens/kigland.shadcn.css` 将 KIGLAND Token 桥接到标准 shadcn 变量；新增 `registry/kigland/` 源码与 `scripts/build_registry.py`（编译 `registry.json` 与 12 份 `public/r/*.json`，含 `theme`、`button`、`badge`、`card`、`alert`、`input`、`table`、`metric-card`、`scrim-card`、`report-layout` 与一键 `all`）；新增独立 `storybook/`（Storybook 11 + React 19 + Tailwind v4 + `addon-a11y` 零违规 + Light/Dark 切换）并自动部署至 GitHub Pages。

v1.2.0（2026-12-28）完整升级为工程化 Token 系统：拆分 `src/tokens/` 多层 W3C DTCG 源（`primitive`、`semantic.light`、`semantic.dark`、复合 `typography`、`layout` 与 Tokens Studio `$themes.json`），全面启用 `{primitive.*}` 真实别名引用；新增零依赖仓内编译器（`scripts/build_tokens.py`）与零漂移 CI 校验、Token Diff 变更检测（`scripts/diff_tokens.py`）与正式 `schemas/dtcg.schema.json`；新增 `@kigland/design-tokens` `package.json` 及 ESM/CJS/TypeScript `.d.ts` 与 `.pen` 导出；补齐 Web 交互态（hover/active/disabled/focus ring）、边框层级、响应式断点、`zIndex`、动效时长/缓动以及 `prefers-color-scheme` 与 `prefers-reduced-motion` 支持。

v1.1.0（2026-12-28）补全公开设计系统结构：新增设计原则、品牌架构与联合署名规范（含示意）、间距标尺与照片叠字遮罩、排版微规则、图标与二维码规范、交付前十项验收自检表；补齐单色实色横标/公司署名与 favicon.svg，停用历史深棕色位图；补全 CSS/Tailwind 排版与间距变量、英文 W3C DTCG、Quick Start、llms.txt 与中英数值自动对账 CI。

v1.0.1（2026-12-28）统一黑白图形标几何与比例（512 × 466），新增单色实色图形标与浅底商品页组合标，重绘印刷校样，补充 W3C DTCG 与 Tailwind v4 变量，GitHub 默认文档切换为英文并提供中文版，修正字体链接与文档评论权限。

v1.0.0（2026-12-28）首个对外公开定版。新增公开仓库、CC BY 4.0 许可与联系入口，补全品牌主体说明，清理配图证件信息，统一标志参数并新增透明底白色公司署名，净化设计变量文件。

## 前端快速接入（shadcn Registry & Token）

**方式一：shadcn Registry（`r/theme.json` 主题桥接可用；UI 组件为 WIP / TODO，重做计划见 [#1](https://github.com/kigland/kigland-design-system/issues/1)）**

```bash
# 一键安装主题桥接 + 全部基础组件
npx shadcn@latest add https://kigland.github.io/kigland-design-system/r/all.json

# 或仅安装主题（让所有官方 shadcn 组件自动套用 KIGLAND 双主题与 0px 直角）
npx shadcn@latest add https://kigland.github.io/kigland-design-system/r/theme.json

# 或按需安装单个组件
npx shadcn@latest add https://kigland.github.io/kigland-design-system/r/button.json https://kigland.github.io/kigland-design-system/r/table.json
```

在线浏览全部交互示例、明暗主题切换与无障碍审计：[**KIGLAND Storybook**](https://kigland.github.io/kigland-design-system/)。

**方式二：框架无关 Token 包（零运行时依赖）**

可直接通过 GitHub 安装包（`npm install github:kigland/kigland-design-system#v1.3.2`）或直接引用编译产物：

```css
@import "@kigland/design-tokens/css";
@import "@kigland/design-tokens/tailwind"; /* 如使用 Tailwind CSS v4 */
@import "@kigland/design-tokens/shadcn";   /* 如需标准 shadcn 变量映射 */
```

```ts
import { tokens, lightTheme, darkTheme } from "@kigland/design-tokens";
```

```html
<html lang="zh-CN" data-theme="light"> <!-- 演示或暗底页面改为 data-theme="dark"；不设时自动跟随 prefers-color-scheme -->
```

## 同步更新与版本政策

本仓库为《KIGLAND 设计系统》的对外公开副本，与[飞书主文档](https://jafq11jkbyg.feishu.cn/docx/ChUCdjSXaoNCGuxmDaFcVbaDnFd)保持同步。外部读者、前端工程与 Agent 以本仓库为准。版本号遵循语义化版本（SemVer），详见 [`CHANGELOG.md`](CHANGELOG.md) 与 [`CONTRIBUTING.md`](CONTRIBUTING.md)。
