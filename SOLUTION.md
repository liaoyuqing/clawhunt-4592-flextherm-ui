# FlexTherm 企业官网 UI 视觉设计 · 交付说明

## 1. 交付总览与匿名直达

本交付是以 FlexTherm 真实品牌、产品与公开企业技术资料为基础的英文企业官网重设计。主文件 **FlexTherm-Website-Redesign.fig** 是真实可编辑的 Figma 原生源文件，已用 Figma Desktop 126.12.8 打开并另存本地副本，最终 **3,030,835 bytes**；不是 SVG、JSON、图片、PDF 或导入说明的替代物。**范围口径：** 买方返修明确允许英文版并说明中文版排法；本稿为英文主稿+中文版排版策略（第7节），**不计为漏做中文**，不称已交中文画板。

**可匿名点击、查看或下载的关键产物（GitHub `main` 直达）：**
- **仓库入口：** [github.com/liaoyuqing/clawhunt-4592-flextherm-ui](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui) — 文件清单、README、公开证据。
- **原生源文件：** [FlexTherm-Website-Redesign.fig](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/FlexTherm-Website-Redesign.fig) — 点开即 GitHub 文件页，用下载按钮取得最终二进制；若存为 `.bin`/octet-stream，保留或改名 `.fig`。**无需 Figma Cloud 预览链接：** 下载 `.bin` 后本地导入 Figma Desktop → Import from computer 选 `.fig` 即可查看、复制、编辑。
- **真实 Figma Desktop 窗口截图（2560×1312）：** [六画板总览](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/screenshots/figma-desktop-overview.png)、[Foundations](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/screenshots/figma-desktop-foundations.png)、[Component Library](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/screenshots/figma-desktop-components.png) — 均为保存最终源件的真实窗口。
- **实测记录：** [final-figma-saved-audit.json](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/reports/final-figma-saved-audit.json)（另存重读全文）；[verification.log](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/reports/verification.log)（匿名clone PASS）；[deliverable-manifest.json](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/reports/deliverable-manifest.json)（字节/哈希/结构）；[SHA256SUMS](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/reports/SHA256SUMS.txt)。

Figma 含 3 页：`01 · Website Screens` 有且仅有 6 个顶层网站 FRAME；`02 · Foundations` 为颜色、文字、间距、圆角、栅格、Logo 规范；`03 · Component Library` 为真实组件库。验收的六画板指第一页，不含后两页规范文档。

![实际 Figma Desktop 打开的六画板总览](screenshots/figma-desktop-overview.png)

## 2. 六个页面画板

| 画板 | 尺寸 | 设计内容 |
| --- | --- | --- |
| 01 Home — Desktop | 1440×3724 | 官方 Logo、六栏目导航；暖光hero、公开信任信息、六个真实产品、CNT 柔性加热技术章节、合作 CTA、桌面页脚。 |
| 02 Products & Services | 1440×3226 | 页头、品类筛选、九个真实产品卡（USD 原文价）、从发热膜到成品的服务、支持与页脚。 |
| 03 Product Detail — Neck & Shoulder Heating Pad | 1440×3680 | 面包屑、官方图、$39.99 USD 与卖点、叙述、规格表、相关产品、询盘。 |
| 04 Enterprise Case Studies — Desktop | 1440×4992 | 三则完整企业 dossier、公开事实条、研究口径声明、企业合作 CTA。 |
| 05 About & Contact | 1440×3960 | 官方 Logo、定位与能力、CE/RoHS/3C、FSA/HSA信息、制造流程、角色化联系、可编辑询盘表单。 |
| 06 Home — Mobile | 390×4878 | 三行 hero、官方场景图、2×2 证据、六个紧凑产品、深色技术章节、CTA、六入口页脚。 |

另有 Foundations 227 个、Component Library 57 个顶层节点。六画板共 1,239 个直接子节点（含画板共 1,245 个），均为原生可编辑 FRAME、TEXT、RECT、ELLIPSE、INSTANCE 等，非扁平贴图。

## 3. 逐项验收对照

| 验收点 | 实际结果 |
| --- | --- |
| 真实可编辑 Figma 源文件公开可取 | 根目录 `FlexTherm-Website-Redesign.fig`；§1匿名直达可下载并本地导入；字节/哈希见 manifest。 |
| 六页面各一画板 | 第一页 6 个顶层 FRAME：五桌面 1440 宽 + 一移动 390 宽，名与尺寸见上表及审计。 |
| 颜色、文字真正为 Figma 样式 | 31 Paint/14 Text Styles；919/919 TEXT双绑样式，0 unresolved。 |
| 带状态变体组件 | 7 个原生 COMPONENT_SET、35 COMPONENT、27 INSTANCE；见 §4。 |
| Figma 中实际打开截图 | §1三张2560×1312真实窗口图；最终另存后重读结构一致。 |
| 真实品牌与内容；英文主稿说明中文排法 | 品牌/消费产品取 flextherm.cn；04 取 flextherm.tech 官方企业 brief。买方返修明确允许英文版，本稿已给中文版排法，**不计为漏做中文**。 |

## 4. 色彩、文字、间距与组件规范

**颜色：** 31 个 Paint Styles 按 Brand、Neutral、Surface、Accent、Energy、Dark、Feedback 分组：暖纸 `Color/Surface/Paper #F6F2EA`、墨 `Color/Brand/Ink #161C22`、余烬橙 `Color/Accent/Ember #D64721`；紫 `#5A4CF0`、钴 `#3567D6`、青 `#62D7E8`；深海军蓝 `#0F1722` 与 Success/Error/Disabled 语义色。文字、按钮、卡片实际引用 fillStyleId，非旁注色号。

**文字：** Inter Regular/Medium/SemiBold/Bold；14 个真实 Text Styles：Display XL 84/88、L 68/72；H1 56/62、H2 44/50、H3 32/38、H4 24/31、H5 18/26；Body L 18/30、M 16/26、S 14/22；Label L 17/24、M 15/20、S 12/16；Overline 12/16 字距 +2.4。英文展示标题用负字距；样张见 Foundations。

**间距/网格：** 8 px 基础节奏，常用 4/8/12/16/24/32/48/64/96/120/180；桌面 12 栏、96 px 边距、列间 24；移动 390 宽用 24 px 边距、主要读文宽 342；圆角常见 6/12/18/24/28/40；按钮高 44–58，输入 56，卡片 24–28。规范在 Foundations 可编辑。

**真实组件集（7组35变体）：** Button：Tone=Primary/Secondary/Inverse × State=Default/Hover/Focus/Disabled 共12，TEXT `Label`；Input / Text Field 与 Input / Textarea：各 Default/Focus/Filled/Error/Disabled 5状态，TEXT `Label/Value/Helper`；Card / Material：Default/Hover/Selected，TEXT `Index/Title/Body/Link`；Nav / Desktop：Home/Product/Technology/Case Studies/Brand/Contact；Nav / Mobile：Default/Open；Footer：Desktop/Mobile（高460/736，共享六入口）。均为原生 COMPONENT_SET，VARIANT/TEXT持久化；页面用真实INSTANCE且文字可覆写。

## 5. 第 04 页：三则公开企业应用案例研究

第04页页面名、画板名、H1 "Enterprise case studies."、hero、导航/页脚到案例卡均由公开材料组织。每则按 **Market brief → Enterprise need → FlexTherm system → Published programme outcomes → Engagement path** 展开。

| 编号/行业 | 官方 brief 与公开数字 |
| --- | --- |
| ESS-EN-1.0 · Energy Storage Systems | Battery Thermal Management：CNT 柔性膜 + 双传感器/BMS，<10°C 触发，pack 10 min 内达工作温度，1–2 mm 柔套。 |
| AUTO-EN-2.0 · Automotive OEM & Tier-1 | Automotive Thermal Management：低温续航较未加热 pack 提升 200%+、座椅每区 ¥28、省能 30%+、座舱相对 PTC 省能 98.5%。 |
| MED-EN-2026.9 · Medical & Patient Warming | Medical Thermal Management：±1°C 精度、≤24 V 低压、40 次标准机洗；用于手术台垫、保温毯、局部包裹等设计场景。 |

**口径与归属：** 三则是据官方材料的 official published application solution / enterprise application study，并非具名客户签约或部署。页面与证据明确 no named customers、no quotes、no audited deployments、no independent measurements。汽车指标为原文 published claims/calculations/targets，¥为原文货币；医疗指标为公开设计声明，不构成临床功效、监管批准或医疗建议，须独立验证与适用注册。三张案例图为官方 Business Solutions 业务配图，不冒充客户现场。来源 URL、抓取、PDF 摘要、页码、数字与边界见 [enterprise-case-sources.json](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/evidence/enterprise-case-sources.json)。

## 6. 品牌、内容与资产归属

消费品牌/Logo、价格与场景来自 [flextherm.cn](https://flextherm.cn/) 首页、分类、技术、品牌、联系与产品页；企业内容来自 [flextherm.tech Business Solutions](https://flextherm.tech/business-solutions/)。[website-pages.json](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/evidence/website-pages.json) 存10个官方页 URL、HTTP 200、抓取时间（2026-12-23T10:19Z–10:23Z）、摘要与用途；[website-downloads.json](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/evidence/website-downloads.json) 存16次原图下载（HTTP 200、时间、SHA-256）。证据已脱敏，无个人邮箱/电话；联系仅角色化路径与视觉表单。

22 个发布图均来自官方公开素材：10 个产品透明 PNG、官网位图派生 Logo 4 式、场景/模特图 5、企业官方原图 3。Logo 由官网 JPG 转透明/裁切，未伪称矢量母版。权属归 FlexTherm 及原权利人；仓库仅作本次非官方重设计展示，不主张新版权或代言，上线前确认许可。详见 [ASSETS.md](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/ASSETS.md)。

## 7. 中文版排版策略

买方返修明确允许英文版并须说明中文版怎么排；本次提交英文主稿 + 以下可执行排版策略，**不计为漏做中文**，不伪称已交中文画板。中文版在相同 12 栏/8 px 网格及同一批颜色、文字、组件变量上本地化，非逐字直译：

- **字体字阶**：标题/正文改用思源黑体/苹方等中文无衬线；英文负字距归零，H1/H2 可降一档字重为 Medium/SemiBold；正文 15–16 px、行高 28–30；Overline 字距 +2.4 降至 +0.8–1.2，Label 不做英文式拉开。
- **导航/页脚**：桌面六栏建议「首页 / 产品 / 技术 / 案例 / 品牌 / 联系」，Label 15、栏间 44 px，按中文实宽重算起点并居中；移动菜单及页脚六项等长重排，不夹英文孤项；品牌保留 FlexTherm，Logo 不重画。
- **首页/移动 hero**：标题意译三行「温暖，/ 由内而生。/ 为每一种生活。」，行高 88；短句每行 2–5 字；副文每行 22–30 字，CTA「探索产品」「咨询合作」；移动保留三行节奏与 8 px 正文距。
- **产品/详情/案例/联系**：产品名一至两行，公开价与无价款的「查看详情」仍占独立右区；移动长标题可两行但价签按文字实际高度下移≥8 px；规格表标签/值间距≥12 px，长值换行不截断单位数值；04 标题意译为短中文题，保留五段结构、来源、英文 brief 编号与口径注记；05 标签在上、输入提示与错误分行，不把提示冒充标签。中文长度、标点禁则、数字单位与法务措辞需母语编辑复核后再作独立中文画板。

## 8. 复现、文本化实测与限制

**可直接核验的文本化实测摘要（最终 audit 回读另存 `.fig`）：** 源件 **3,030,835 bytes，SHA-256 `758a9066516c025ab398fc828cd60a421cb08548ed4c988f66e3517095a23d91`**。Figma **3 页**：`01 · Website Screens` 顶层 **6 FRAME**：01 Home 1440×3724、02 Products & Services 1440×3226、03 Product Detail 1440×3680、04 Enterprise Case Studies 1440×4992、05 About & Contact 1440×3960、06 Home Mobile 390×4878；Foundations 227 节点、Component Library 57 节点。**31 Paint / 14 Text Styles；919/919 TEXT 双样式绑定、0 unresolved；77 图像填充/20 distinct；7 COMPONENT_SET/35 变体/27 INSTANCE；第04页 28/28 案例标记；594 文字几何记录：重叠0、越界0、塌缩0。** 经真实 Figma Desktop 打开并另存，结构与预导入回读一致（仅属性定义顺序重排，值不变）；截图为真实窗口。正文不能内嵌二进制，但§1及下方 `blob/main` 链接可下载后本地导入。

**复现步骤与匿名直达：**
1. **本地打开：** 点 [FlexTherm-Website-Redesign.fig](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/FlexTherm-Website-Redesign.fig) 的 `blob/main` 文件页下载（可能存 `.bin`，改回 `.fig`）；Figma Desktop → Import from computer；Inter 为公开字体，缺字可替换。
2. **匿名复核：** clone [仓库](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui) → `python tools/verify_delivery.py`（纯stdlib）；哈希见 [SHA256SUMS](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/reports/SHA256SUMS.txt)。完整日志 [verification.log](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/reports/verification.log)；审计全文 [final-figma-saved-audit.json](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/reports/final-figma-saved-audit.json)；manifest [deliverable-manifest.json](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/reports/deliverable-manifest.json)；三张真实截图 [总览](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/screenshots/figma-desktop-overview.png)、[Foundations](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/screenshots/figma-desktop-foundations.png)、[Components](https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/screenshots/figma-desktop-components.png)。
3. **实际输出摘录（不是示意）：**
```text
PASS  Figma-saved .fig byte count = 3030835
PASS  Figma-saved .fig SHA-256 matches round-trip
PASS  six website artboards: names, dimensions and child counts exact
PASS  31 local paint styles and 14 local text styles exist
PASS  919/919 TEXT nodes bound to text and paint styles
PASS  77 real image-fill nodes / 20 distinct image layers survive round-trip
PASS  exactly seven native COMPONENT_SET libraries present
PASS  variant counts and variants per set exact: 35 total
PASS  27 true INSTANCE nodes placed in the website artboards
PASS  strict bounding-box geometry: zero text overlaps, zero out-of-artboard text, zero collapsed text boxes
RESULT: 58/58 checks passed
```
4. **范围限制：** 可编辑的视觉源稿与组件库，不是上线网站，无生产代码、CMS、支付、实时库存或表单后端；无点击原型连线；仅桌面1440/移动390，无其他断点或中文画板成品。04为公开企业应用研究，不是独立调研或客户署名部署，指标/合规须客户与法规确认；价格、认证、规格以 FlexTherm 实时官网为准。公开审计仅将一条样式 description 中性化为 UI 说明（manifest.publicAuditNote），未改 `.fig` 或节点/样式/组件。交付日期 2026-12-23。
