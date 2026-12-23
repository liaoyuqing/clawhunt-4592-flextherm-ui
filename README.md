# FlexTherm 企业官网 UI 视觉设计

**订单 #4592 · 第 1 次平台返修 · Rework Round 1**

本仓库当前主交付是以 [FlexTherm 官方公开网站](https://flextherm.cn/) 为唯一品牌与产品信息来源重做的 **原生、可编辑 Figma `.fig` 源文件**。旧版本的虚构品牌、产品、英文文案与 SVG 主交付已从当前文件树移除，仅保留在 Git 历史中，不再代表本轮交付。

![在真实 Figma Desktop 中打开 FlexTherm-Website-Rework.fig：左侧可见六个画板图层、Type/Color 样式组与彩色组件集图标](screenshots/figma-desktop-overview.png)

## 1. 直接交付

| 交付物 | 说明 |
| --- | --- |
| [`FlexTherm-Website-Rework.fig`](FlexTherm-Website-Rework.fig) | 最终原生源文件，**在 Figma Desktop 126.12.8 中实际打开并另存为本地副本**。2,629,421 bytes。SHA-256 `6e7c1358b227c0732fec80416a81e1891a1f78a842a56a54b74b008f8b4f2ed0`。 |
| [`screenshots/`](screenshots/) | 三张真实 Figma Desktop 窗口截屏：打开后的全貌、Foundations 样式页、Component Library 组件页。 |
| [`reports/final-figma-saved-audit.json`](reports/final-figma-saved-audit.json) | 对最终 `.fig` 序列化内容的只读结构审计：画板、TEXT、样式、组件集、变体、实例、图片填充等。 |
| [`reports/verification.log`](reports/verification.log) | 实际运行校验脚本得到的 35/35 通过日志。 |
| [`tools/verify_delivery.py`](tools/verify_delivery.py) | 仅依赖 Python 标准库的可重复校验脚本。 |
| [`reports/deliverable-manifest.json`](reports/deliverable-manifest.json)、[`reports/SHA256SUMS.txt`](reports/SHA256SUMS.txt) | 文件字节数、SHA-256、画板与组件摘要。 |
| [`SOLUTION.md`](SOLUTION.md) | 面向客户的返修说明、验收对照、中文版排版策略与使用边界。 |
| [`ASSETS.md`](ASSETS.md)、[`evidence/website-downloads.json`](evidence/website-downloads.json)、[`evidence/website-pages.json`](evidence/website-pages.json) | 官网图片来源、下载 URL、抓取时间、原始文件摘要与资产归属；10 个公开内容页的 URL、HTTP 200、抓取时间、原始摘要与用途对应。 |

**交付形态说明：** 本轮走“可下载、可导入的原生 `.fig`”路径，不另称拥有已发布到 Figma Cloud 的在线文件。将该 `.fig` 拖入或导入 Figma Desktop 即可查看、编辑；它不是 SVG、JSON、PDF、图片或“可导入说明”的等价替代。

## 2. 本轮返修逐项对照

| 客户反馈 | 本轮实际交付 | 可核验位置 |
| --- | --- | --- |
| blocker：之前只有 SVG + tokens | 交付真实可编辑 `.fig`；打开、保存、重读后的文件保留原生图层、文字、样式和组件，不是扁平图。 | `.fig`；`final-figma-saved-audit.json`；首次截图 |
| blocker：六个页面各一个画板 | `01 Website Screens` 页上有且仅有 6 个顶层 `FRAME` 网站画板（5 桌面 + 1 移动），各自完整分组；另两页是规范与组件库，不属于交付网页数。 | 第 3 节表格 |
| blocker：颜色、文字真正建成 Figma 样式 | 31 个本地 Paint Styles、14 个本地 Text Styles；865/865 个 TEXT 节点全部实际绑定文字样式与填色样式，0 未解析引用。 | 审计 `styles`、`textAudit` |
| blocker：组件带状态变体 | 7 个原生 `COMPONENT_SET`，共 34 个 `COMPONENT` 变体，使用真实变体属性与可编辑 TEXT 属性；网站画板中放置 27 个真实 `INSTANCE`。 | 第 4 节；`reports/figma-desktop-components.png` |
| blocker：附 Figma 实际打开截图 | 已用 Figma Desktop 实际打开导入文件、检查三层页面，并以 Save local copy 另存最终源文件后截取真实窗口。 | `screenshots/*.png`；`reports/final-figma-saved-audit.json` |
| major：虚构品牌/产品/英文文案 | 当前六个画板全部改用 FlexTherm 官方 Logo、真实产品名称、官网采集的产品图与场景图、官方栏目结构及可公开的品牌/技术/认证/合作信息。 | `assets/`、`evidence/`、各画板 |
| major：仅英文版需说明中文版怎么排 | 本轮为英文主视觉稿（与官网英文浏览路径一致）；`SOLUTION.md` 给出基于同一组件与网格的中文版逐区排版策略，未把机器翻译当本地化，也未伪称已交中文画板。 | `SOLUTION.md` 第 6 节 |

## 3. 六个网站画板（`01 Website Screens` 页）

| # | 图层名 | 尺寸 | 内容与信息结构 |
| --- | --- | --- | --- |
| 01 | `01 · Home — Desktop` | 1440 × 3724 | 真实 Logo 导航；生活场景 hero；价值证明；真实产品系列入口；CNT 加热技术深色章节；OEM/ODM 合作 CTA；桌面页脚。 |
| 02 | `02 · Products & Services` | 1440 × 3226 | 产品与服务页头；按官网个人护理/家居/户外品类组织的筛选条与 9 个真实产品卡；服务与合作章节；页脚。 |
| 03 | `03 · Product Detail — Neck & Shoulder Heating Pad` | 1440 × 3680 | 官网真实在售产品详情版式：面包屑、官方图片与缩略图、名称/价格/卖点、双栏叙述、规格表、相关产品、询价 CTA。 |
| 04 | `04 · Technology & Applications` | 1440 × 3378 | 材料科学叙事、CNT 膜视觉与公开指标、官网四类应用场景、从需求到量产的协作路径。**明确标注为 illustrative application scenarios，不是具名客户案例、背书或业绩。** |
| 05 | `05 · About & Contact` | 1440 × 3960 | 官方 Logo 品牌块、公司定位与能力、CE/RoHS/3C 等公开认可信息、材料到制造的 QC/SOP、角色化联系路径与可编辑询盘表单。 |
| 06 | `06 · Home — Mobile` | 390 × 3912 | 390 宽移动首页重排：三行标题、纵向 hero 图、2×2 价值证据、6 个紧凑产品入口、技术与材料章节、CTA、移动页脚。 |

`02 Foundations`（227 个顶层节点）承载品牌色、语义色、字体字阶、间距/圆角/栅格与 Logo 用法；`03 Component Library`（57 个顶层节点）承载可复用样式标签、自有组件集与说明。

## 4. 真实样式与组件系统

- **颜色样式（31）**：如 `Color/Brand/Ink`、`Color/Surface/Paper`、`Color/Accent/Ember`、`Color/Energy/Cyan`、`Color/Dark/Surface Raised`、`Color/Feedback/Error` 等；常规文字与图形均引用真实 Paint Style，不以“说明颜色值”替代。
- **文字样式（14）**：`Type/Display/XL`、`L`，`Type/Heading/H1`–`H5`，`Type/Body/L/M/S`，`Type/Label/L/M/S` 与 `Overline`，Inter 字体，真实字号/行高/字距/字重。
- **组件集（7 组，34 变体）**：

| Figma 原生组件集 | 状态或尺寸变体 | 可编辑文字属性 |
| --- | --- | --- |
| `Button` | `Tone=Primary/Secondary/Inverse` × `State=Default/Hover/Focus/Disabled`，12 变体 | `Label` |
| `Input / Text Field` | `State=Default/Focus/Filled/Error/Disabled`，5 变体 | `Label`、`Value`、`Helper` |
| `Input / Textarea` | 同上 5 状态 | `Label`、`Value`、`Helper` |
| `Card / Material` | `State=Default/Hover/Selected`，3 变体 | `Index`、`Title`、`Body`、`Link` |
| `Nav / Desktop` | `State=Home/Product/Technology/Brand/Contact`，5 变体 | 当前栏目态 |
| `Nav / Mobile` | `State=Default/Open`，2 变体 | 展开态 |
| `Footer` | `State=Desktop/Mobile`，2 变体 | 桌面/移动版式 |

输入与卡片等组件不只出现在组件库：它们被作为实例放入页面（共 27 个实例），文本属性可单独覆写，切换变体后外观随之改变。

## 5. 真实品牌、内容与素材纪律

- 品牌与产品依据 `https://flextherm.cn/` 及其公开分类页、产品页与图片，下载清单记录源 URL、HTTP 状态、抓取时间、原始 SHA-256。未引入非 FlexTherm 品牌作为当前视觉主体。具体内容依据可追溯到 `evidence/website-pages.json` 的 10 个 HTTP 200 页面抓取：英文首页、中文首页、产品总览、技术、品牌关于、联系页，以及 Neck & Shoulder、Menstrual、Heated Vest、Heated Folding Pads 四个产品页（抓取时间 2026-12-23T10:19:03Z 至 10:23:26Z）。公开证据只留无个人联系方式的公开事实摘要；原始 HTML 含官网页脚私人邮箱，不对外复制。
- 已核实的官网标价在稿件中按 `USD` 原文呈现，例如 Neck & Shoulder Heating Pad `$39.99`、Menstrual Heating Pad `$34.99`、Heated Folding Pads `$49.99`、Heated Insoles `$59.99`、Heated Vest `$69.99`。价格与库存以官网实时页面为准。
- 官网未公开具名企业客户案例、客户 Logo 或量化成效；因此第 04 页按官网公开行业应用和合作流程重做为应用场景与能力叙事，不编造客户名称、评价、案例数字或品牌背书。
- 公开稿与仓库不写个人邮箱/电话等 PII，联系区使用安全角色化路径与表单的视觉组件。表单是设计源稿中的可编辑界面，不是已接入后端的生产表单。
- 官网 Logo 原始位图与摄影素材用于本次非官方重设计展示；权属归 FlexTherm 及原权利人。清理后的衍生透明素材与优化图不主张新版权。详见 [`ASSETS.md`](ASSETS.md)。

## 6. 复验与打开方式

1. 用 Figma Desktop 导入/打开仓库根目录 `FlexTherm-Website-Rework.fig`，查看三个页面。字体为 Inter，若本机缺字可在 Figma 中替换为可用字体。
2. 在**全新干净 clone**（包括 Windows 默认 `core.autocrlf=true` 的环境）中运行 `python tools/verify_delivery.py`（或本机等价的 Python 3 入口），无需联网。根目录 `.gitattributes` 以 `* -text` 禁止 Git 对文本做 CRLF/LF 转换，文本、JSON、校验清单及二进制媒体按原字节检出；请勿用会改写行尾的编辑器另存校验文件。脚本固定校验最终 `.fig` 的 SHA-256/字节数、三张 PNG 的真实签名与 2564×1324 尺寸、19 个资产哈希、`SHA256SUMS.txt`、序列化结构审计中的所有关键断言、脱敏官网取证与旧 SVG 主交付缺席。干净 clone 实测输出 `RESULT: 35/35 checks passed`，退出码 0。

## 7. 版本、范围与限制

- 当前状态为**第 1 次返修交付候选**，待提交。此前 baseline 的 SVG 页面、虚构内容与说明不再维护；它们只留 Git 历史，避免被误当作新源文件。
- 本轮范围是**可编辑视觉源稿与设计系统**，不是已经开发上线的网站；不包含生产代码、CMS、表单后端、托管、实时库存/支付。
- `.fig` 已包含状态变体与可切换属性，但未交付点击跳转原型连线；这不妨碍继续在 Figma 中编辑与扩展。
- 设计与文案在不改变官网事实的前提下做品牌视觉升华和结构重组；正式上线前请客户校对具体规格、标识组合授权、定价、法规与市场措辞。
- 六画板是响应式设计的两端主稿：桌面 1440 与移动 390；未交付其他断点或中文成品页。

## 8. 证据日期

官网页与图片采集记录为 `2026-12-23`（清单内 UTC 时间）。Figma Desktop 实际打开、另存与最终审计在 `2026-12-23` 晚间本地完成。文件摘要、审计与日志随仓库一起公开；内部制作背景与过程记录不进入对外正文。
