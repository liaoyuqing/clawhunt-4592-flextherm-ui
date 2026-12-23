# FlexTherm 企业官网 UI 视觉设计 · 交付说明

## 1. 交付、范围与匿名直达

本稿依 FlexTherm 真实品牌、产品与公开企业材料重设计。主件 [FlexTherm-Website-Redesign.fig][fig] 是真实可编辑 Figma 原生文件，经 Figma Desktop 126.12.8 实际打开并另存 3,030,835 bytes；非 SVG/JSON/图片/PDF/导入说明。**范围：** 买方返修明确允许英文版并说明中文版排法；本稿英文主稿+中文版排版策略，**不计为漏做中文**，不称已交中文画板。

**匿名直达（GitHub `main`；以下引用链接均直达 `blob/main`，每条 URL 只定义一次）：** 仓库 [root][repo]；[.fig 源件][fig]；真实 Figma Desktop 窗口截图（2560×1312）[总览][overview]、[Foundations][foundations]、[Components][components]；[审计全文][audit]、[完整实跑日志][log]、[manifest][manifest]、[SHA256SUMS][sums]；`tools/verify_delivery.py`；相对来源 `ASSETS.md`、`evidence/website-pages.json`、`website-downloads.json`、`enterprise-case-sources.json`。点开 `.fig` 文件页用下载按钮取件；若存成 `.bin` 改回 `.fig`，在 Figma Desktop → Import from computer 即可本地导入、查看、复制、编辑。**无 Cloud 链接也能离线编辑该源件；正文不能内嵌二进制或带本地样例，无网络也不能取件。**

![实际 Figma Desktop 打开的六画板总览](screenshots/figma-desktop-overview.png)

Figma **3 页**：`01 · Website Screens` 有且仅 6 个顶层 FRAME；`02 · Foundations`（227 顶层节点）为色/字/间距/圆角/栅格/Logo 规范；`03 · Component Library`（57 节点）为原生组件库。六板共 1,239 直接子节点（含画板 1,245），真实可编辑。

## 2. 六画板与验收

| 画板 | 尺寸 | 内容 |
| --- | --- | --- |
| 01 Home — Desktop | 1440×3724 | 真实 Logo/六栏导航、暖光 hero、信任条、六产品、CNT 技术、CTA、页脚 |
| 02 Products & Services | 1440×3226 | 品类筛选、九产品卡（USD 原文价）、膜到成品服务、支持、页脚 |
| 03 Product Detail — Neck & Shoulder Heating Pad | 1440×3680 | 官图/缩略图、$39.99 USD、卖点、故事、规格表、相关产品、询盘 |
| 04 Enterprise Case Studies — Desktop | 1440×4992 | hero、三则完整企业 dossier、公开事实条、口径声明、合作 CTA |
| 05 About & Contact | 1440×3960 | Logo/定位/能力、公开认证、制造流程与人物图、角色联系、可编辑表单 |
| 06 Home — Mobile | 390×4878 | 三行 hero、官方场景图、2×2 证据、六紧凑产品、深色技术、CTA、六入口页脚 |

**验收对照：** 六页面各一画板（五桌面+一移动）；公开可取真实 `.fig`；色/字为真实本地 Styles；组件为带状态变异的原生 COMPONENT_SET；三截图来自最终源件真实窗口；真实品牌、产品与企业内容，英文主稿附中文排法。

## 3. 设计系统、样式与组件

**颜色：** 31 个 Paint Styles：Brand/Neutral/Surface/Accent/Energy/Dark/Feedback。暖纸 `#F6F2EA`、墨 `#161C22`、余烬橙 `#D64721`、紫 `#5A4CF0`、钴 `#3567D6`、青 `#62D7E8`、深背景 `#0F1722` 及语义反馈色均为真实样式。**文字：** Inter Regular/Medium/SemiBold/Bold；14 个 Text Styles：Display XL 84/88、L 68/72；H1 56/62、H2 44/50、H3 32/38、H4 24/31、H5 18/26；Body L 18/30、M 16/26、S 14/22；Label L 17/24、M 15/20、S 12/16、Overline 12/16。**间距/网格：** 8 px 节奏，常用 4/8/12/16/24/32/48/64/96/120/180；桌面 12 栏、96 px 边距、24 px 槽；移动 24 px 边距；圆角 4/8/12/16/24/36 与组件约束同源。

**真实组件（7 组 35 变体）：** Button（Tone=Primary/Secondary/Inverse × State=Default/Hover/Focus/Disabled，12）+TEXT `Label`；Input / Text Field、Input / Textarea 各 5 态 Default/Focus/Filled/Error/Disabled，TEXT `Label/Value/Helper`；Card / Material Default/Hover/Selected+TEXT `Index/Title/Body/Link`；Nav / Desktop 六态 Home/Product/Technology/Case Studies/Brand/Contact；Nav / Mobile Default/Open；Footer Desktop/Mobile（高 460/736，六入口）。全部原生 COMPONENT_SET/VARIANT/TEXT，页面为真实 INSTANCE，文字可覆写、状态可切。

## 4. 第 04 页：三则企业案例研究

04 页面名、画板名、H1 “Enterprise case studies.”、导航/页脚/卡片均为 **Enterprise Case Studies**。三则按 **Market brief → Enterprise need → FlexTherm system → Published programme outcomes → Engagement path** 展开，含企业需求、CNT 膜/控制系统/配置及打样到量产路径。

| 官方 brief / 行业 | 方案与公开数字（归属原文） |
| --- | --- |
| ESS-EN-1.0 · Energy Storage Systems | Battery Thermal Management：CNT 柔性膜夹套+BMS双传感器，<10°C 触发、pack 10 min 内达温、1–2 mm、3.7–24 V 选项；为目标/特性，非独立复测。 |
| AUTO-EN-2.0 · Automotive OEM & Tier-1 | Automotive Thermal Management：用于 traction battery/seats/cabin；published claims/calculations/targets：低温续航较未加热 pack +200%+、座椅每区 ¥28 且能耗低30%+、座舱较 PTC 节能98.5%；¥ 为原文，非实测或保证。 |
| MED-EN-2026.9 · Medical & Patient Warming | Medical Thermal Management：±1°C 精度、≤24 V 低压、40 次标准机洗；用于手术台垫/保温毯/局部加温，属公开设计声明，非临床结果或监管批准。 |

**口径：** 三则是据官方材料的 official published application solution / enterprise application study，非具名客户签约或部署；页面与证据明确 no named customers、no quotes、no audited deployments、no independent measurements。汽车数字为原文 published claims/calculations/targets，医疗为设计声明，非医疗建议，须独立验证与适用注册。三图是官方 Business Solutions 业务图，非客户现场；来源 URL、抓取、PDF 摘要/页码/数字语境见 `evidence/enterprise-case-sources.json`。

## 5. 真实品牌、来源与资产

**消费端：** [flextherm.cn][cn] 首页、分类、技术、品牌、联系、产品。真实产品 10：Neck and Shoulder Heating Pad、Pet Heating Pad、Heated Pad、Menstrual Heating Pad、Heated Folding Pads、Heated Insoles、Heated Head Massager、Heated Plush Toy Pillow、Heated Pillow、Heated Vest。公开 USD 价原文：Neck and Shoulder $39.99、Menstrual $34.99、Heated Folding Pads $49.99、Heated Insoles $59.99、Heated Vest $69.99；其余显示 Product details，以实时官网为准。**企业端：** [flextherm.tech Business Solutions][tech] 与三份官方 PDF；两站来源分记不混写。

**资产：** 22 图均官方公开素材：10 产品透明 PNG、官网位图派生 Logo 4 式、场景/模特 5、企业官方原图 3；Logo 由官网 JPG 转透明/裁切，未称矢量母版。权属归 FlexTherm 及原权利人；仅本次非官方重设计展示，不主张新版权或代言，上线前委托方确认许可。详见 `ASSETS.md`；10 官网页与 16 次原图下载的 URL、HTTP 200、抓取时间、原始 SHA-256 见 `evidence/website-pages.json`、`website-downloads.json`。证据公开版已脱敏，无个人邮箱/电话；联系为角色路径+可编辑视觉表单，无后端。

## 6. 中文版排版策略

买方返修明确允许英文版并须说明中文版怎么排；本稿为英文主稿+以下可执行策略，**不计为漏做中文**，不称已交中文画板。中文版在同一 12 栏/8 px 网格、31+14 样式与组件骨架上本地化：

- **字阶：** 用思源黑体/苹方等；英文负字距归零、标题可降 Medium/SemiBold；正文 15–16 px、行高 28–30；Overline 字距 2.4→0.8–1.2。
- **导航/页脚：** 桌面「首页 / 产品 / 技术 / 案例 / 品牌 / 联系」15 号、44 px 间距按中文实宽重算；移动菜单/页脚六项等长重排；品牌保留 FlexTherm。
- **Hero/CTA：** 标题意译三行「温暖，/由内而生。/为每一种生活。」，短句每行 2–5 字；副文每行 22–30 字，CTA「探索产品」「咨询合作」，按钮按文字宽度重算。
- **内容/组件：** 产品名 1–2 行，价与「查看详情」独立右区；移动长标题可两行、价签按实际高度下移≥8 px；规格标签/值间距≥12 px、换行不截断单位数值；04 长题意译、五段与来源口径随行、术语首现可带缩写；表单标签/提示与焦点/错误/禁用状态沿用真实组件，同意与提交按中文重排；页脚联系角色同宽。

## 7. 复现、实测与限制

**可直接核验的文本化实测摘要（最终 audit 回读另存 `.fig`）：** 源件 **3,030,835 bytes，SHA-256 `758a9066516c025ab398fc828cd60a421cb08548ed4c988f66e3517095a23d91`**。Figma **3 页**：`01 · Website Screens` 顶层 **6 FRAME**（表见 §2）；Foundations 227 节点、Component Library 57 节点。**31 Paint / 14 Text Styles；919/919 TEXT 双样式绑定、0 unresolved；77 图像填充/20 distinct；7 COMPONENT_SET/35 变体/27 INSTANCE；第04页 28/28 案例标记；594 文字几何记录：重叠0、越界0、塌缩0。** 经真实 Figma Desktop 打开并另存，结构同预导入回读（仅属性定义顺序重排，值不变）；三截图为真实窗口。

**下载一次后离线复核：** 先按 §1 从公开仓库下载文件（取件需网络）。校验器 `tools/verify_delivery.py` 是纯 Python 标准库脚本：拿到文件后**无需联网、无需安装包、无需登录/令牌**，离线目录内即可重算所有字节、哈希、结构、证据与本文一致性。无网络无法取得公开 `.fig`；本交付没有平台内嵌二进制或本地样例，完整实测文本已在下方可读。

**独立极小校验（不用仓库脚本）：** 把下载的 `.fig` 放当前目录后运行以下 stdlib 确定性片段，直接打印字节数/SHA-256 并与期望值断言：

```python
import hashlib, pathlib
p = pathlib.Path("FlexTherm-Website-Redesign.fig")
h = hashlib.sha256(p.read_bytes()).hexdigest()
print(p.stat().st_size, h)
assert p.stat().st_size == 3030835
assert h == "758a9066516c025ab398fc828cd60a421cb08548ed4c988f66e3517095a23d91"
```

**最终匿名 clone 实跑原始 stdout（完整、非节选）：** 下面是全新匿名 clone 中实际运行 `python tools/verify_delivery.py` 的完整 stdout 及退出码；仅审阅文本证据无需 clone/联网，全部断言与预期就在本正文。

```text
PASS  native .fig exists
PASS  .fig bytes = 3030835
PASS  .fig SHA-256 = expected saved copy
PASS  manifest bytes/SHA agree
PASS  3 Figma Desktop screenshots
PASS  overview PNG 2560x1312 format/dims
PASS  overview bytes+SHA-256 match
PASS  foundations PNG 2560x1312 format/dims
PASS  foundations bytes+SHA-256 match
PASS  components PNG 2560x1312 format/dims
PASS  components bytes+SHA-256 match
PASS  22 official derived assets listed
PASS  all 22 asset bytes+SHA-256 match
PASS  SHA256SUMS 35 entries all match
PASS  audit is serialized .fig read-back
PASS  audit SHA-256 agrees with manifest
PASS  3 named Figma pages present
PASS  top-level counts 6/227/57
PASS  6 FRAME top-level screen nodes
PASS  6 artboards names/dims/child counts
PASS  1239 direct child nodes (+6 frames)
PASS  31 paint + 14 text styles present
PASS  all style records persisted locally
PASS  919/919 TEXT bound to both styles
PASS  0 unresolved text/fill style refs
PASS  77 image fills / 20 distinct layers
PASS  7 native COMPONENT_SET libraries
PASS  35 variants exact across 7 sets
PASS  VARIANT/TEXT component properties
PASS  Button 12 Tone x State + Label TEXT
PASS  Desktop Nav 6 states + Case Studies
PASS  Mobile Nav Default/Open states
PASS  27 real INSTANCE nodes on screens
PASS  28/28 enterprise-case markers present
PASS  case artboard text count matches audit
PASS  artboard04: dossiers/labels/bounds
PASS  594 screen text geometry records
PASS  geometry: 0 overlaps/0 outside/0 tiny
PASS  official case page HTTP 200 recorded
PASS  3 briefs: IDs/HTTP200/SHA
PASS  3 official PDF URLs, 4/6/6 pages
PASS  case evidence SHA agrees with manifest
PASS  3 case images raw bytes+SHA match
PASS  editorial boundaries recorded
PASS  10 flextherm.cn captures (2026-12-23)
PASS  consumer URLs/status/time/SHA
PASS  public page evidence sanitized, no PII
PASS  SOLUTION chars: 9972
PASS  public audit wording neutral
PASS  retired fictional SVGs absent
PASS  manifest docs bytes/SHA
PASS  manifest repo/branch/9 blob links
PASS  SOLUTION has all 9 key blob URLs
PASS  README has all 9 key blob URLs
PASS  no raw-content host in docs/metadata
PASS  approved English+Chinese scope
PASS  docs: summary + stdlib hash snippet
PASS  docs embed full log, 58/58, EXIT 0

RESULT: 58/58 checks passed
EXIT_CODE: 0
```

**限制：** 可编辑视觉源稿与组件库，不是上线网站；无生产代码、CMS、支付、实时库存或表单后端；无点击原型连线；仅桌面 1440/移动 390，无其他断点或中文画板成品。04 是公开企业应用研究，不是独立调研或客户署名部署，指标/合规需客户与法规确认；价格、认证、规格以 FlexTherm 实时官网为准。公开审计仅将一条样式 description 中性化为 UI 说明（manifest `publicAuditNote`），未改 `.fig` 或节点/样式/组件。交付日期 2026-12-23。

[repo]: https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui
[fig]: https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/FlexTherm-Website-Redesign.fig
[overview]: https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/screenshots/figma-desktop-overview.png
[foundations]: https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/screenshots/figma-desktop-foundations.png
[components]: https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/screenshots/figma-desktop-components.png
[audit]: https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/reports/final-figma-saved-audit.json
[log]: https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/reports/verification.log
[manifest]: https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/reports/deliverable-manifest.json
[sums]: https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui/blob/main/reports/SHA256SUMS.txt
[cn]: https://flextherm.cn/
[tech]: https://flextherm.tech/business-solutions/
