# FlexTherm 企业官网 UI 视觉设计 · 交付说明

## 1. 交付总览

本交付是一套以 FlexTherm 真实品牌、产品与公开企业技术资料为基础的英文企业官网重设计。主文件 **FlexTherm-Website-Redesign.fig** 是真实可编辑的 Figma 原生源文件，已在 Figma Desktop 126.12.8 中实际打开并另存本地副本，最终文件 3,030,835 bytes。它不是 SVG、JSON、图片、PDF 或导入说明的替代物；可匿名从公开仓库下载并导入 Figma 查看、复制、编辑，没有发布 Figma Cloud 在线链接。

Figma 文件包含三个页面：`01 · Website Screens` 有且仅有六个顶层网站 FRAME 画板；`02 · Foundations` 是颜色、文字、间距、圆角、栅格与 Logo 规范；`03 · Component Library` 是真实组件库。验收时六个网站画板指第一页的六项，不含后两页的规范文档。

![实际 Figma Desktop 打开的六画板总览](screenshots/figma-desktop-overview.png)

## 2. 六个页面画板

| 画板 | 尺寸 | 设计内容 |
| --- | --- | --- |
| 01 Home — Desktop | 1440×3724 | 官方 Logo 与 Home/Product/Technology/Case Studies/Brand/Contact 六栏目；生活暖光 hero、180M+ 等公开信任信息、六个真实产品入口、CNT 柔性加热技术深色章节、制造合作 CTA、桌面页脚。 |
| 02 Products & Services | 1440×3226 | 产品与服务页头；官网品类筛选条；九个真实产品卡，公开标价按 USD 原文显示；从发热膜到成品的服务模块、支持与页脚。 |
| 03 Product Detail — Neck & Shoulder Heating Pad | 1440×3680 | 真实 Neck & Shoulder Heating Pad 详情：面包屑、官方图与缩略图、$39.99 USD 与卖点、叙述、规格表、相关产品、询盘。 |
| 04 Enterprise Case Studies — Desktop | 1440×4992 | 正名为 Enterprise Case Studies 的企业应用案例研究页：三则完整企业应用 dossier，公开事实条、研究口径声明、企业合作 CTA。 |
| 05 About & Contact | 1440×3960 | 官方 Logo 品牌块、品牌定位与三项能力、CE/RoHS/3C、FSA/HSA 等公开信息、制造流程、角色化联系路径、可编辑的 Name/Email/Company/Project details 询盘表单。 |
| 06 Home — Mobile | 390×4878 | 390 宽移动首页：三行 hero、纵向官方场景图、2×2 证据、六个紧凑产品入口、深色技术章节、CTA、736 高六入口移动页脚。 |

另有 **02 Foundations（227 个顶层节点）** 与 **03 Component Library（57 个顶层节点）**。六画板共 1,239 个直接子节点（含六个画板本身共 1,245 个节点），均是原生可编辑 FRAME、TEXT、RECT、ELLIPSE、INSTANCE 等，不是扁平贴图。

## 3. 逐项验收对照

| 验收点 | 实际结果与位置 |
| --- | --- |
| 真实可编辑 Figma 源文件留在公开仓库 | 根目录 [FlexTherm-Website-Redesign.fig](FlexTherm-Website-Redesign.fig)；SHA-256、字节数与清单见 [reports/deliverable-manifest.json](reports/deliverable-manifest.json)。 |
| 六个页面各一个画板 | 第一页六个顶层 FRAME：五个桌面1440宽 + 一个移动390宽，名称与尺寸见上表与序列化审计。 |
| 颜色、文字真正是 Figma 样式 | 31 个本地 Paint Styles、14 个本地 Text Styles；919/919 个 TEXT 同时绑定 textStyle 与填色样式，0 未解析引用。 |
| 真实带状态变体的组件 | 7 个原生 COMPONENT_SET、35 个 COMPONENT 变体、27 个页面 INSTANCE；详见下一节。 |
| Figma 中实际打开的截图 | [screenshots/figma-desktop-overview.png](screenshots/figma-desktop-overview.png)、[figma-desktop-foundations.png](screenshots/figma-desktop-foundations.png)、[figma-desktop-components.png](screenshots/figma-desktop-components.png)，均为真实 Figma Desktop 窗口；最终 .fig 经另存后重读结构一致。 |
| 真实品牌、产品与内容有官方公开来源；英文主稿说明中文版排法 | 品牌与消费产品取 flextherm.cn 官方公开网页；04 取同品牌 flextherm.tech 三份官方企业 brief。第 6 节给出中文版排版策略，未伪称已交中文成品。 |

## 4. 色彩、文字、间距与组件规范

**颜色**：31 个 Paint Styles 按 Brand、Neutral、Surface、Accent、Energy、Dark、Feedback 分组。以暖纸 `Color/Surface/Paper #F6F2EA`、墨 `Color/Brand/Ink #161C22`、余烬橙 `Color/Accent/Ember #D64721` 为主叙事；紫 `Color/Energy/Violet #5A4CF0`、钴 `#3567D6`、青 `#62D7E8` 表达材料科技；深海军蓝 #0F1722 承托技术/信任条；Success/Error/Disabled 等语义色用于控件状态。常规文字、按钮、卡片实际引用 fillStyleId，而非仅给色号注释。

**文字**：Inter Regular/Medium/SemiBold/Bold；14 个真实 Text Styles：Display XL 84/88、Display L 68/72、Heading H1 56/62、H2 44/50、H3 32/38、H4 24/31、H5 18/26；Body L 18/30、M 16/26、S 14/22；Label L17/24、M15/20、S12/16；Overline 12/16 字距+2.4。英文展示标题采用负字距，正文与标注保持层级与对比。样张见 Foundations 页。

**间距与网格**：8 px 基础节奏，常用 4/8/12/16/24/32/48/64/96/120/180；桌面 12 栏、96 px 外边距、列间24；移动390宽用24外边距，主要读文宽342；组件圆角常见 6/12/18/24/28/40；按钮高度44–58，输入56，卡片24–28圆角。所有规范在 Foundations 页作为可编辑样例。

**真实组件集（7 组 35 变体）**：

| 组件集 | 变体 | TEXT 属性 |
| --- | --- | --- |
| Button | Tone=Primary/Secondary/Inverse × State=Default/Hover/Focus/Disabled，共12 | Label |
| Input / Text Field | State=Default/Focus/Filled/Error/Disabled | Label、Value、Helper |
| Input / Textarea | 同上5状态 | Label、Value、Helper |
| Card / Material | State=Default/Hover/Selected | Index、Title、Body、Link |
| Nav / Desktop | State=Home/Product/Technology/Case Studies/Brand/Contact | 当前栏目态；六个变体含 Case Studies |
| Nav / Mobile | State=Default/Open | 展开菜单 |
| Footer | State=Desktop/Mobile | 桌面460高/移动736高，两项共享 Explore 六入口 |

变体是 Figma combineAsVariants 生成的原生 COMPONENT_SET，propertyDefinitions 持久化了 VARIANT/TEXT 属性；页面中为真实 INSTANCE，按钮文字、表单标签/输入值/辅助提示、材料卡标题正文均可单独覆写。页脚与所有五桌面页和移动页的导航/案例入口一致；移动页脚六项 Explore 为 Home/Product/Technology/Case Studies/Brand/Contact。

## 5. 第 04 页：三则公开企业应用案例研究

第 04 页从页面名、画板名、H1 "Enterprise case studies."、hero、导航/页脚到每张案例卡均由真实公开材料组织。三则均按 **Market brief → Enterprise need → FlexTherm system → Published programme outcomes → Engagement path** 展开，包含行业市场简报、企业需求、柔性加热系统配置、公开成果口径与从需求/打样到量产的合作路径。

| 编号/行业 | 标题 | 官方 brief 与公开数字 |
| --- | --- | --- |
| ESS-EN-1.0 · Energy Storage Systems | Pre-heating batteries for cold-climate storage. | 官方 Battery Thermal Management Solution brief：CNT 柔性膜+双传感器/BMS，<10°C 触发，pack 10 min 内达工作温度，1–2 mm 柔套不牺牲包体体积。 |
| AUTO-EN-2.0 · Automotive OEM & Tier-1 | A thinner heating layer for electric vehicles. | 官方 Automotive Thermal Management Solution brief：低温续航较未加热 pack 提升200%+、座椅 ¥28/zone、省能30%+、座舱相对 PTC 省能98.5%；同膜服务电池、座椅、座舱。 |
| MED-EN-2026.9 · Medical & Patient Warming | Controlled warmth, engineered for patient care. | 官方 Medical Thermal Management Solution brief：±1°C 精度、≤24 V 低压、40次标准机洗；用于手术台垫、保温毯、局部包裹等设计场景。 |

**口径与归属：** 三则是基于 FlexTherm 官方发布企业解决方案材料构建的 official published application solution / enterprise application study，不是具名客户签约/部署案例。页面与证据明确 no named customers、no quotes、no audited deployments、no independent measurements。汽车指标为原文 published claims/calculations/targets，非独立复测或保证值，货币单位为原文 ¥；医疗指标是已公开的设计声明，不构成临床功效、监管批准或医疗建议，医疗应用须独立验证与适用注册。三张案例图为官方 Business Solutions 页发布的业务配图，不冒称客户现场。来源 URL、抓取时刻、PDF 原始摘要、页码、关键数字及其解释均见 [evidence/enterprise-case-sources.json](evidence/enterprise-case-sources.json)。

## 6. 品牌、内容与资产归属

品牌/Logo、消费产品、真实价格与生活场景来自 [flextherm.cn](https://flextherm.cn/) 首页、分类、技术、品牌、联系及产品页；企业应用内容来自同品牌 [flextherm.tech Business Solutions](https://flextherm.tech/business-solutions/)。`evidence/website-pages.json` 保存10个官方页面的 URL、HTTP 200、抓取时间（2026-12-23T10:19:03Z至10:23:26Z左右）、原始摘要与设计用途；`evidence/website-downloads.json` 保存16次原始图片下载（HTTP 200、时间、SHA-256）。公开稿只留无个人邮箱/电话的事实摘要，联系采用 role-based 路径与视觉表单，未写私人联系方式。

22 个发布图像来自上述官方公开素材，含10个产品透明PNG、官方位图派生 Logo 4式、场景/模特优化图5个、企业案例原图3个。全部品牌、产品与案例图像均有官方公开来源；品牌/产品/案例主体均为 FlexTherm 与其公开业务资料。原 Logo 只能取到位图，本次交付不伪称矢量母版。权属归 FlexTherm 及原权利人；本仓库仅用于本次非官方重设计展示与验收，不主张素材新版权、不代表官方代言；上线前由委托方确认许可。详见 [ASSETS.md](ASSETS.md)。

## 7. 中文版排版策略

本次交付仅提供英文主稿。中文版应在相同12栏/8px网格及同一批颜色、文字、组件变量上做本地化，不是逐字直译：

- **字体字阶**：标题与正文改用思源黑体/苹方等中文无衬线；英文标题负字距归零，H1/H2可降一档字重为 Medium/SemiBold。中文正文15–16px、行高28–30；Overline字距由+2.4降至+0.8–1.2，Label小字不需大写英文式拉开。
- **导航/页脚**：桌面六栏建议「首页 / 产品 / 技术 / 案例 / 品牌 / 联系」，Label15，栏间维持44px，按中文实际字宽重算起点并保持整组居中；移动菜单与页脚六项同样等长混合重排，不夹英文孤项。品牌名保留 FlexTherm，Logo不重画。
- **首页/移动 hero**：主标题可意译为「温暖，/ 由内而生。/ 为每一种生活。」三行，行高88；若用四字短句保持每行2–5字，避免英文式长行。副文每行22–30字，CTA用「探索产品」「咨询合作」；移动保留三行节奏与8px正文间距，不缩成难读小字。
- **产品/详情/案例/联系**：产品名一至两行，公开价与无价款「查看详情」仍占独立右区，移动长标题允许两行但价签按实际文字高度动态下移8px以上；规格表标签与值至少12px间距，长值自然换行不截断单位/数值。04三则标题意译为短中文题，五段结构、来源标签、英文 brief 编号与口径注记保留；05字段标签在上、输入提示与错误分行，不把输入提示冒充正式标签。中文文案长度、标点禁则、数字/单位与法务措辞需母语编辑复核后再作为独立中文画板交付。

## 8. 复现、版本与限制

1. 在 Figma Desktop 导入根目录 [FlexTherm-Website-Redesign.fig](FlexTherm-Website-Redesign.fig) 打开，字体 Inter 为公开字体；缺字可替换。文件经真实打开、另存、重读验证：三页、六FRAME、31 Paint/14 Text Styles、919 TEXT全绑定、77图像填充/20 distinct、7组件集35变体27实例均保留。结构全文见 [reports/final-figma-saved-audit.json](reports/final-figma-saved-audit.json)。
2. 全新 clone 后执行 `python tools/verify_delivery.py`（纯标准库、离线），或按 [reports/SHA256SUMS.txt](reports/SHA256SUMS.txt) 重算字节。`.gitattributes` 锁定文本原始字节，防止 Windows CRLF 转换。最终实跑 **RESULT: 50/50 checks passed**，退出码0，日志见 [reports/verification.log](reports/verification.log)。严格文字几何复算六画板重叠0、越界0、塌缩0。
3. 公开审计仅将一条样式描述转成中性 UI 说明（见 manifest.publicAuditNote），不改动 .fig 或任何节点/样式/组件。文件不会因该公开发布副本重算主体哈希。
4. **范围**：交付是可继续编辑的视觉源稿与组件库，不是完成开发的线上网站；无生产代码、CMS、支付、实时库存、表单后端。组件有真实状态变体，但未交付可点击跳转原型连线；仅桌面1440/移动390主端，无其他断点或已完成中文/多语成品。第04页为公开企业应用研究，不是独立调研/客户署名部署；指标与合规须客户及法规团队最终确认。价格、认证、规格以 FlexTherm 实时官方信息为准。交付资料日期 2026-12-23。
