# FlexTherm 素材来源与使用范围

本目录 `assets/` 的 19 张图片全部派生自 [FlexTherm 官网](https://flextherm.cn/) 公开展示的资源。原始抓取记录见 [`evidence/website-downloads.json`](evidence/website-downloads.json)：每一条含官方 CDN URL、HTTP 状态、抓取时间（UTC）、原始字节数与原始文件 SHA-256。19 个已发布衍生文件的当前 SHA-256 见 [`reports/SHA256SUMS.txt`](reports/SHA256SUMS.txt)。

## 来源规则

- 抓取发生于 `2026-12-23`，清单时间 `2026-12-23T10:26:04.258Z` 起；清单中各项 HTTP 200，共 16 个原始下载文件。
- 官网 Logo 以位图形式提供；本轮未取得或声称为官方矢量源。设计中使用从官网位图派生的透明/裁切变体，属本次非官方重设计展示对品牌视觉的引用。
- 摄影与产品图片为官网公开产品图、佩戴图和场景图；本轮对其尺寸/透明边缘/编码做面向版面的优化。它们不是本轮原创摄影。
- **权属：** FlexTherm 品牌、Logo、产品外观、摄影图及相关知识产权的权利归 FlexTherm 及原权利人。本仓库仅用于本次客户网站重设计展示与验收，不主张素材新版权，不代表官方广告授权、代言或转授权。公开再发布或生产上线前，由委托方确认品牌与图片使用许可。
- 未使用任何第三方图库、生成的假产品、假客户 Logo 或虚构品牌替代素材。

## 原始抓取 -> 公开资产映射

| 公开资产 | 字节数 | 派生来源（原始抓取名；官方 URL 见 JSON） | 用途 |
| --- | ---: | --- | --- |
| `assets/neck-shoulder.png` | 203352 | `neck-shoulder-400.png`，并参考 Neck & Shoulder 官网展示图 | 真实售卖产品卡与详情页 |
| `assets/pet-heating-pad.png` | 101451 | `pet-heating-pad-400.png` | 真实宠物加热垫产品卡 |
| `assets/heated-pad.png` | 114572 | `heated-pad-400.png` | 真实 Heated Pad 产品卡 |
| `assets/menstrual.png` | 48397 | `menstrual-400.png` | 真实 Menstrual Heating Pad 产品卡 |
| `assets/heated-folding-pads.png` | 106302 | `heated-folding-pads-400.png` | 真实户外折叠垫产品卡 |
| `assets/heated-insoles.png` | 129681 | `heated-insoles-400.png` | 真实加热鞋垫产品卡 |
| `assets/heated-head-massager.png` | 93072 | `heated-head-massager-400.png` | 真实头部加热按摩器产品卡 |
| `assets/heated-plush-toy-pillow.png` | 94418 | `heated-plush-toy-pillow-400.png` | 真实加热毛绒玩具枕产品卡 |
| `assets/heated-pillow.png` | 165107 | `heated-pillow-400.png` | 真实加热枕产品卡 |
| `assets/heated-vest.png` | 198230 | `heated-vest-400.png` | 真实加热背心产品卡、应用页 |
| `assets/scene-warm.jpg` | 171207 | `neck-shoulder-detail2.png` | Home 暖光生活场景 |
| `assets/scene-sofa.jpg` | 235481 | `neck-shoulder-detail3.png` | 生活场景/技术章节 |
| `assets/model-day.jpg` | 130611 | `neck-shoulder-detail4.png` | 日常佩戴/正文旁图 |
| `assets/model-evening.jpg` | 96201 | `neck-shoulder-detail5.png` | 首页浮动人像氛围图 |
| `assets/model-reading.jpg` | 128072 | `neck-shoulder-detail6.png` | 关于页材质到生活叙事 |
| `assets/logo-mark.png` | 58149 | `logo-flextherm-official.jpg` | 官网位图白底转透明并紧裁的品牌标志 |
| `assets/logo-wordmark.png` | 17856 | 同上 | 仅文字标志的透明展示变体 |
| `assets/logo-lockup.png` | 82174 | 同上 | 图形+字标组合的透明展示变体 |
| `assets/logo-lockup-onwhite.png` | 67632 | 同上 | 浅底上展示的锁定组合 |

## 使用注意

1. Logo 由官网 JPG 做白底透明化与裁切属于位图加工，不会变成商标矢量源；需要矢量母版请向品牌方索取。
2. 图中未额外引入任何可识别个人邮箱、电话号码、顾客姓名或未公开联系人。摄影图中人物是官网公开展示模特，仅为视觉展示。
3. 图片与品牌名称在 `.fig` 中作为真实图片填充使用；对应来源与许可提醒不写入网站画板正文，避免把交付页做成版权脚注页。
