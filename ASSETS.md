# FlexTherm 素材来源与使用范围

本目录 `assets/` 的 **22 张图像**均取自 FlexTherm 官方公开网页：消费产品与品牌资产来自 [flextherm.cn](https://flextherm.cn/)，三张企业案例图为同品牌英文企业站 [Business Solutions](https://flextherm.tech/business-solutions/) 公开展示的原图。原始下载及提取记录分别见 [evidence/website-downloads.json](evidence/website-downloads.json)（16 次原始下载，含官方 CDN URL、HTTP 200、UTC 抓取时间、原始字节数与 SHA-256）及 [evidence/enterprise-case-sources.json](evidence/enterprise-case-sources.json)（公开页面、三份 PDF、原图 SHA 与归属），以及页面内嵌图像来源记录。22 个当前文件的 SHA-256 见 [reports/SHA256SUMS.txt](reports/SHA256SUMS.txt)。

## 来源与权属

- 消费站素材抓取于 2026-12-23，下载清单起始时间 2026-12-23T10:26:04.258Z，各项 HTTP 200；企业站页面抓取时刻 2026-12-23T12:23:42.859Z，HTTP 200。企业案例图为公开页面所嵌原 JPEG 字节，与页面发布图一致。
- Logo 由官网公开位图 JPG 做白底透明化与裁切/组合变体；原始素材并非矢量，本仓库不伪称持有官方矢量母版。需要矢量标准稿请向品牌方索取。
- 官网公开产品图、佩戴图、生活场景图经尺寸、透明边缘或编码优化以适配排版；它们不是本重设计的原创摄影。企业案例三张为官方发布的业务配图，不是某具名客户现场照片，不代表客户授权背书。
- **权属：** FlexTherm 品牌、Logo、产品外观、摄影、企业案例图及相关知识产权的权利归 FlexTherm 及原权利人。本仓库仅用于本次客户网站重设计展示与验收，不主张素材新版权，不代表官方广告授权、代言或转授权。公开再发布或生产上线前由委托方确认品牌与图片许可。
- 所有图像均取自官方公开页面；联系区未写个人邮箱/电话。摄影人物为官方公开模特，仅作视觉展示。

## 原始素材到公开资产

| 公开资产 | 字节数 | 来源/派生 | 设计用途 |
| --- | ---: | --- | --- |
| `assets/neck-shoulder.png` | 203352 | 官网 neck-shoulder-400.png | Neck & Shoulder Heating Pad 产品卡与详情 |
| `assets/pet-heating-pad.png` | 101451 | 官网 pet-heating-pad-400.png | Pet Heating Pad 产品卡 |
| `assets/heated-pad.png` | 114572 | 官网 heated-pad-400.png | Heated Pad 产品卡 |
| `assets/menstrual.png` | 48397 | 官网 menstrual-400.png | Menstrual Heating Pad 产品卡 |
| `assets/heated-folding-pads.png` | 106302 | 官网 heated-folding-pads-400.png | Heated Folding Pads 产品卡 |
| `assets/heated-insoles.png` | 129681 | 官网 heated-insoles-400.png | Heated Insoles 产品卡 |
| `assets/heated-head-massager.png` | 93072 | 官网 heated-head-massager-400.png | Heated Head Massager 产品卡 |
| `assets/heated-plush-toy-pillow.png` | 94418 | 官网 heated-plush-toy-pillow-400.png | Heated Plush Toy Pillow 产品卡 |
| `assets/heated-pillow.png` | 165107 | 官网 heated-pillow-400.png | Heated Pillow 产品卡 |
| `assets/heated-vest.png` | 198230 | 官网 heated-vest-400.png | Heated Vest 产品卡/相关产品 |
| `assets/scene-warm.jpg` | 171207 | 官网 neck-shoulder-detail2.png | 首页暖光生活场景/移动 hero |
| `assets/scene-sofa.jpg` | 235481 | 官网 neck-shoulder-detail3.png | 生活场景/技术章节 |
| `assets/model-day.jpg` | 130611 | 官网 neck-shoulder-detail4.png | 日常佩戴/正文旁图 |
| `assets/model-evening.jpg` | 96201 | 官网 neck-shoulder-detail5.png | 首页浮动人像氛围/企业 CTA 旁图 |
| `assets/model-reading.jpg` | 128072 | 官网 neck-shoulder-detail6.png | 关于页材质到生活叙事 |
| `assets/logo-mark.png` | 58149 | logo-flextherm-official.jpg | 官网位图转透明并紧裁的品牌标志 |
| `assets/logo-wordmark.png` | 17856 | 同上 | 仅字标的透明展示变体 |
| `assets/logo-lockup.png` | 82174 | 同上 | 图形+字标透明组合 |
| `assets/logo-lockup-onwhite.png` | 67632 | 同上 | 浅底锁定组合 |
| `assets/case-energy-storage.jpg` | 117562 | flextherm.tech Business Solutions 页 Energy Storage 公开图，1024×768 原 JPEG | 04 案例一 rail，官方发布业务图；非具名客户现场 |
| `assets/case-automotive.jpg` | 154496 | 同页 Automotive Interiors/OEM 公开图，1200×900 原 JPEG | 04 案例二 rail，官方发布业务图；非具名客户现场 |
| `assets/case-medical.jpg` | 77000 | 同页 Medical & Therapeutic Heating 公开图，1200×900 原 JPEG | 04 案例三 rail，官方发布业务图；非临床结果或注册证据 |

## 数据与文字证据

- [evidence/website-pages.json](evidence/website-pages.json)：10 个消费官网公开页（中/英首页、产品总览、技术、品牌关于、联系与 Neck & Shoulder、Menstrual、Heated Vest、Heated Folding Pads）的无 PII 摘要、源 URL、HTTP 200、抓取时间、原始 SHA-256 与用途。
- [evidence/enterprise-case-sources.json](evidence/enterprise-case-sources.json)：官方 Business Solutions 页及三份 PDF（Battery/Thermal ESS-EN-1.0、Automotive AUTO-EN-2.0、Medical MED-EN-2026.9）的原始哈希、页码、公开数字、语境、图像哈希与编辑边界。案例内容是该页面与 brief 的公开主张/设计声明，非独立实测、临床结果或具名部署。

## 使用注意

1. Logo 透明/裁切处理只改变显示形态，不构成新商标或矢量源；图内未新增可识别个人邮箱、电话、顾客姓名或未公开联系人。
2. 图片在 .fig 中作为真实 IMAGE 填充使用；公开正文保留来源与归属说明。生产上线前应以品牌方最终授权素材与规范替换或确认。
3. 若需重新摘取官方来源，请访问表中公开站点与 evidence 记录的 URL；时间敏感的价格、规格、认证和图片可用性以官方实时页面为准。
