# FlexTherm 企业官网 UI 视觉设计

**订单 #4592 · 原生、可编辑 Figma 网站重设计交付**

本仓库交付以 [FlexTherm 官方公开网站](https://flextherm.cn/) 与同品牌英文企业站 [Business Solutions](https://flextherm.tech/business-solutions/) 为公开事实来源的六画板 Figma 视觉系统。主文件是真实可编辑的 [FlexTherm-Website-Redesign.fig](FlexTherm-Website-Redesign.fig)：已在 Figma Desktop 126.12.8 中打开并另存本地副本，不是 SVG、JSON、位图或导入说明的替代品。仓库：[liaoyuqing/clawhunt-4592-flextherm-ui](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui)。

![在真实 Figma Desktop 打开 FlexTherm-Website-Redesign.fig：三页面、六个网站画板、真实 TEXT 样式与组件集可见](screenshots/figma-desktop-overview.png)

## 1. 直接交付

| 交付物 | 内容与核验 |
| --- | --- |
| [FlexTherm-Website-Redesign.fig](FlexTherm-Website-Redesign.fig) | Figma Desktop 实际打开并 Save local copy 的最终源文件。3,030,835 bytes；SHA-256 `758a9066516c025ab398fc828cd60a421cb08548ed4c988f66e3517095a23d91`。 |
| [screenshots/](screenshots/) | 三张来自同一最终源文件的实际 Figma Desktop 窗口截屏：六画板总览、Foundations 样式页、Component Library 组件页；均为 2560×1312。 |
| [reports/final-figma-saved-audit.json](reports/final-figma-saved-audit.json) | 对 Figma 另存后的 .fig 重新读取的序列化审计：页面、FRAME、TEXT、样式绑定、组件集、变体、实例、图片填充与几何。 |
| [tools/verify_delivery.py](tools/verify_delivery.py)、[reports/verification.log](reports/verification.log) | 纯 Python 标准库的只读复验脚本；最终交付实跑 50/50 通过、退出码 0。 |
| [reports/deliverable-manifest.json](reports/deliverable-manifest.json)、[reports/SHA256SUMS.txt](reports/SHA256SUMS.txt) | 每个发布文件的字节数、SHA-256、画板与组件结构摘要。 |
| [SOLUTION.md](SOLUTION.md) | 完整交付说明、六页面与验收对照、中文版排版策略、核验方式与范围边界。 |
| [ASSETS.md](ASSETS.md)、[evidence/website-downloads.json](evidence/website-downloads.json) | 22 个公开图像的来源、归属与使用范围；原图 CDN URL、HTTP 200、抓取时间和原始 SHA-256。 |
| [evidence/website-pages.json](evidence/website-pages.json) | 10 个 flextherm.cn 官方页面（英文/中文首页、产品、技术、品牌、联系与四个产品页）的脱敏摘要、URL、HTTP 200、抓取时间、原始摘要及设计用途。 |
| [evidence/enterprise-case-sources.json](evidence/enterprise-case-sources.json) | 第 04 页三个企业应用研究引用的 flextherm.tech 公开页面、三份官方 PDF brief 的 URL、抓取时刻、字节数与原始 SHA-256，以及关键数字的语境与解释边界。 |

**访问方式：** 本交付提供可匿名下载、可离线导入 Figma Desktop 的真实 .fig；没有发布 Figma Cloud 在线链接，也不把本地可编辑源文件称为在线协作文件。

## 2. 交付范围与六画板总览

Figma 文件含三个页面。`01 · Website Screens` 有且仅有六个顶层网站画板（5 个桌面 + 1 个移动）；`02 · Foundations`（227 个顶层节点）与 `03 · Component Library`（57 个顶层节点）是设计规范页，不计入六个网站画板。

| # | 画板名（Figma 图层） | 尺寸 | 结构 |
| --- | --- | --- | --- |
| 01 | `01 · Home — Desktop` | 1440×3724 | 官方 Logo 与六栏目导航；暖光生活 hero；公开信任数字条；按个人护理/家居/户外组织的六个真实产品入口；CNT 柔性加热深色技术章节；OEM/ODM CTA；桌面页脚。 |
| 02 | `02 · Products & Services` | 1440×3226 | 产品与服务页头；官网品类筛选条；九个真实产品卡（名称、官方图、公开起价或 Product details）；从柔性发热片到成品的服务；深色支持区；页脚。 |
| 03 | `03 · Product Detail — Neck & Shoulder Heating Pad` | 1440×3680 | 官网真实产品 Neck and Shoulder Heating Pad 的详情重设计：面包屑、官方产品图/场景图与缩略图、$39.99 USD、核心卖点、叙述、规格表、相关产品与询盘入口。 |
| 04 | `04 · Enterprise Case Studies — Desktop` | 1440×4992 | **企业应用案例研究页：**深色 hero 与三则导览；公开企业事实条；Energy Storage Systems、Automotive OEM & Tier-1、Medical & Patient Warming 三份完整五段式案例档案；研究口径声明；企业合作 CTA 与页脚。 |
| 05 | `05 · About & Contact` | 1440×3960 | 官方 Logo 品牌块、品牌定位与能力；CE/RoHS/3C、FSA/HSA、180M+ 等公开标签；从膜材到成品的流程与人物场景图；角色化联系路径与真实样式的询盘表单。 |
| 06 | `06 · Home — Mobile` | 390×4878 | 390 宽移动首页重排：三行 hero、纵向官方场景图、2×2 证据、六个紧凑产品入口、深色材料章节、沙色 CTA、六入口移动页脚。 |

## 3. 真实样式、文字与组件系统

- **本地 Paint Styles：31 个。** 包括 `Color/Brand/*`、`Color/Neutral/*`、`Color/Surface/*`、`Color/Accent/*`、`Color/Energy/*`、`Color/Dark/*`、`Color/Feedback/*`。暖纸底色、墨色正文、余烬橙行动色、紫/钴/青色能源色与语义反馈色均作为真实样式存在。
- **本地 Text Styles：14 个。** Display XL/L、Heading H1–H5、Body L/M/S、Label L/M/S、Overline；Inter Regular/Medium/SemiBold/Bold，真实字号、行高、字距与字重。
- **真实绑定：** 序列化回读 919/919 个 TEXT 节点同时绑定 Text Style 与填色 Paint Style，未解析文字填色为 0；不是只在旁边写色值/字阶说明。
- **原生组件集：7 个，共 35 个变体与 27 个页面实例。**

| Figma 原生组件集 | 变体与属性 | 可编辑文字属性 |
| --- | --- | --- |
| `Button` | 12 变体：Tone=Primary/Secondary/Inverse × State=Default/Hover/Focus/Disabled | `Label` |
| `Input / Text Field` | 5 状态：Default/Focus/Filled/Error/Disabled | `Label`、`Value`、`Helper` |
| `Input / Textarea` | 同上 5 状态 | `Label`、`Value`、`Helper` |
| `Card / Material` | 3 状态：Default/Hover/Selected | `Index`、`Title`、`Body`、`Link` |
| `Nav / Desktop` | 6 变体：Home/Product/Technology/Case Studies/Brand/Contact | 状态路由；`Case Studies` 为当前态之一 |
| `Nav / Mobile` | 2 变体：Default/Open | 展开菜单状态 |
| `Footer` | 2 变体：Desktop/Mobile | 六项 Explore 导航同步 |

按钮、输入框、文本域、材料卡、导航与页脚都不是平面贴图：它们是带 VARIANT/TEXT 属性的 COMPONENT_SET；页面中是真实 INSTANCE，文字属性可覆写、状态可切换。

## 4. 第 04 页：三则真实来源的企业应用研究

第 04 页不是泛泛的应用分类，而是以公开企业解决方案材料构建的三份案例研究。每则按 **Market brief → Enterprise need → FlexTherm system → Published programme outcomes → Engagement path** 组织，并给出需求、膜/控制系统配置、公开结果口径、需方需提供的输入、打样到量产路径与合规文档支持。

| 案例 | 官方来源 brief | 公开指标（归属原文） | 口径提醒 |
| --- | --- | --- | --- |
| Energy Storage Systems — Pre-heating batteries for cold-climate storage. | `ESS-EN-1.0`，Battery Thermal Management Solution | pack 10 min 内达到工作温度；1–2 mm 柔性加热夹套；<10°C 触发与双传感器/BMS 逻辑 | 官方 brief 报告的特性/目标，非独立复测。 |
| Automotive OEM & Tier-1 — A thinner heating layer for electric vehicles. | `AUTO-EN-2.0`，Automotive Thermal Management Solution | 低温续航较未加热 pack 提升 200%+；座舱/座椅每区 ¥28；座舱加热能耗降 30%+；相对 PTC 的座舱示例节能 98.5% | 官方 brief 的 published claims/calculations/targets；非独立实测、audited deployment 或保证值；¥ 为原文。 |
| Medical & Patient Warming — Controlled warmth, engineered for patient care. | `MED-EN-2026.9`，Medical Thermal Management Solution | ±1°C 精度；≤24 V 低压架构；40 次标准机洗后性能保持 | 官方设计声明，不是临床结果、监管批准或医疗功效证据；医疗使用须独立验证与适用注册。 |

三则材料来源 URL、原始 PDF 摘要与关键数字语境见 [evidence/enterprise-case-sources.json](evidence/enterprise-case-sources.json)。页面内明确标注这些是 official published application solution / enterprise application studies：**没有编造具名客户、客户 Logo、引语、合同金额、签约或已部署事实；也不将公开数字冒充独立测试。** 三张案例配图由公开 Business Solutions 页面原图解码，属于官方发布的企业业务图，不声称为某客户现场照片。

## 5. 品牌、内容与素材

- 消费产品与品牌来自 `flextherm.cn` 的公开首页、分类页、技术/品牌/联系与产品页；企业案例与技术主张来自同品牌 `flextherm.tech` 的公开 Business Solutions 页与三份官方 PDF。两站来源与日期在证据文件分开记载，不互相混写。
- 真实产品：Neck & Shoulder Heating Pad、Pet Heating Pad、Heated Pad、Menstrual Heating Pad、Heated Folding Pads、Heated Insoles、Heated Head Massager、Heated Plush Toy Pillow、Heated Pillow、Heated Vest。公开价按原文以 USD 显示：Neck & Shoulder $39.99、Menstrual $34.99、Heated Folding Pads $49.99、Heated Insoles $59.99、Heated Vest $69.99；其余未标公开价，显示 Product details。价格/库存以官网实时页面为准。
- 22 个图像资产均为官方公开素材位图或页面原图；Logo 取自官网 JPG 并做透明/裁切变体，未伪称矢量母版。官方购物网站未公开具名企业客户案例，因此第 04 页基于同品牌企业站公开真实材料，并明确来源与部署口径边界。详见 [ASSETS.md](ASSETS.md)。
- 公开证据只保留无个人邮箱/电话的摘要与资产；联系区使用 role-based 路径和可编辑表单实例，不填私人联系方式。表单未接入后端，是视觉稿组件。
- 素材权利归 FlexTherm 及原权利人；本仓库用于本次客户重设计展示与验收，不主张新版权或官方代言，生产上线前由委托方确认授权。

## 6. 中文版怎么排

本次交付为英文主稿，英文适合作为全球产品目录与企业出海的统一视觉。中文版不是把英文硬换上，而是在同一 12 栏/8 px 网格、同一 31 Paint + 14 Text 样式骨架上做本地化：中文用思源黑体/苹方等无衬线，标题负字距归零、字重可降至 Medium/SemiBold；正文 15–16 px、行高28–30；Overline英文2.4字距降至0.8–1.2。桌面六栏目标题用「首页 / 产品 / 技术 / 案例 / 品牌 / 联系」，字号15、保持44 px间距；移动左下菜单六项等长重排。Hero 中文主标题可排「温暖，/ 由内而生。/ 为每一种生活。」三行，避免单行过长；正文每行建议22–30字，按钮用「探索产品 / 咨询合作」而不是缩排英文。产品卡标题一至两行，公开价与无价款的「查看详情」仍保留右侧独立信息区；规格表标签/值之间留足12 px，中文值过长自动换行不加省略关键数值。04 的英文长标题要意译成短中文题，三则五段结构不变，来源与口径注记随行，专业术语可首次保留英文缩写。05 表单标签在上、输入提示独立、错误/焦点/禁用状态沿用真实组件；页脚六组链接与联系角色按中文长度重排，不交付为已完成的独立中文画板。

## 7. 复现与核验

1. 在 Figma Desktop 通过 Import from computer 打开 [FlexTherm-Website-Redesign.fig](FlexTherm-Website-Redesign.fig) 即可查看、复制、编辑。Inter 是公开字体；缺字时可在 Figma 中替换。
2. 全新 clone 后运行 `python tools/verify_delivery.py`（标准库，无需联网或安装依赖），或按 [reports/SHA256SUMS.txt](reports/SHA256SUMS.txt) 自行重算。仓库 `.gitattributes` 以 `* -text` 锁住交付字节，避免 Windows CRLF 转换改变哈希。最终实跑 `RESULT: 50/50 checks passed`，退出码 0。
3. 脚本检查 Figma 另存源文件的 SHA/字节数、三张 PNG 真实 IHDR 尺寸 2560×1312、22 个资产、29 行校验清单、三页面/六顶层 FRAME/31+14 样式/919 绑定 TEXT/77 图填 20 图层/7 组件集35变体27实例/28 个第 04 页文字标记；并以 594 条文字几何记录复算严格包围盒重叠、越界与塌缩，均为 0。
4. 交付日期为 2026-12-23。公开审计对一条描述作中性化呈现（见 manifest 的 publicAuditNote），不改动 .fig、节点、样式或组件。

## 8. 限制与维护边界

- 这是可继续在 Figma 中编辑的视觉源稿与组件库，不是上线网站；不含生产前端、CMS、支付、实时库存或表单后端。
- 组件有真实状态变体，但没有交付点击跳转原型连线；六个画板覆盖桌面1440与移动390两个主端，不含其他断点或已完成的中文/多语画板。
- 第 04 页属公开官方应用材料的研究型呈现，不是独立调研报告、客户署名 case study 或验收数据；汽车数字属原文目标/计算，医疗内容仅设计声明，立项前由客户与法规团队复核。
- 价格、认证、技术指标与适用法规以 FlexTherm 实时官方信息及最终客户确认为准。内部制作记录不进入本公开说明。
