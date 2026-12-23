# #4592 FlexTherm 企业官网 UI 视觉设计 · 第 1 次返修交付说明

**公开仓库（匿名实测可读）：** https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui

**交付状态：** 第 1 次平台返修的可验收原生设计源。此前仅有 SVG + tokens 的基线已撤出当前主交付；当前文件全集以 FlexTherm 真实官网为品牌与内容依据。

![Figma Desktop 实际打开最终文件：六个网站画板图层、原生样式与组件集图标](https://raw.githubusercontent.com/liaoyuqing/clawhunt-4592-flextherm-ui/main/screenshots/figma-desktop-overview.png)

## 1. 先回应本轮 blocker

| 客户要求 | 本轮实际交付 | 怎么核验 |
| --- | --- | --- |
| 真实可编辑的 Figma `.fig`，不是 SVG 等价物 | 已交付 [FlexTherm-Website-Rework.fig](https://raw.githubusercontent.com/liaoyuqing/clawhunt-4592-flextherm-ui/main/FlexTherm-Website-Rework.fig)。在真实 Figma Desktop 126.12.8 中作为本地文件打开、检查三个页面，并用 Save local copy 另存后作为最终文件。重读该最终文件仍为原生可编辑图层、TEXT、样式、组件与实例。 | 直接导入 Figma；底部的 SHA-256、审计报告与三张实际窗口截图。 |
| 六个页面各一个画板 | `01 Website Screens` 页的顶层节点有且仅有 6 个 `FRAME`，5 个 1440 宽桌面画板 + 1 个 390 宽移动画板，每个都是完整页面。另两个 Figma Page 是 Foundations 与 Component Library，不是网页画板。 | 第 2 节；`reports/final-figma-saved-audit.json`。 |
| 颜色、文字真正建成 Figma 样式 | 31 个可复用本地 Paint Styles、14 个本地 Text Styles；865/865 个 TEXT 节点均有真实文字样式 ID 和填色样式 ID，未解析引用为 0。 | 审计 `styles`、`textAudit`；Figma Assets 面板。 |
| 按钮、输入框、卡片、导航、页脚等真正带状态变体质组件 | 7 个原生 `COMPONENT_SET`，共 34 个 `COMPONENT` 变体，均有变体属性；按钮、输入、卡片另有可编辑文字属性。页面放置 27 个真实 `INSTANCE`。 | 第 3 节；Components 截屏。 |
| 一张在 Figma 中实际打开 `.fig` 的截图 | 已附三张真实窗口截屏：全貌、Foundations、Component Library，均 2564×1324 PNG；详见 `screenshots/` 与哈希清单。 | 图片及 `reports/SHA256SUMS.txt`。 |

**最终文件指纹：** `2,629,421 bytes`；SHA-256 `6e7c1358b227c0732fec80416a81e1891a1f78a842a56a54b74b008f8b4f2ed0`。本单选择交付可下载、可导入的原生 `.fig` 资产，不冒充另外拥有 Figma Cloud 在线文件或链接；也绝不再把 SVG、JSON 或导入说明当作 Figma 源文件。

## 2. 六个真实页面画板

| 画板 | 尺寸 | 设计内容 |
| --- | --- | --- |
| 01 Home — Desktop | 1440×3724 | 官方 Logo 导航、暖光生活 hero、价值证据、真实产品系列、深色 CNT 技术章节、合作 CTA、桌面页脚。 |
| 02 Products & Services | 1440×3226 | 按官网品类重组的产品与服务页：过滤标签、9 个真实产品材质卡、服务与合作模块。 |
| 03 Product Detail — Neck & Shoulder Heating Pad | 1440×3680 | 官网真实产品图的详情版式：面包屑、图库、名称和官方标价、双区加热卖点、生活方式故事、规格表、相关产品与询价入口。 |
| 04 Technology & Applications | 1440×3378 | 材料到应用的技术叙事、板式示意、官网个人护理/家居/户外应用与共创路径。页面明示“illustrative application scenarios — not named customer case studies”。 |
| 05 About & Contact | 1440×3960 | 官方 Logo 作为品牌锚点；公司定位与三项能力；公开认证/认可；QC、SOP 到集成的制造说明；角色化联系路径及真实表单组件实例。 |
| 06 Home — Mobile | 390×3912 | 独立移动版式而非桌面缩放图：重排 hero、纵向图卡、2×2 证据、紧凑产品入口、技术章节、CTA 与移动页脚。 |

视觉系统以暖纸色/炭黑为基底，Ember 暖橙作为行动与温度强调，Cyan/Cobalt/Violet 用于材料科技与深色章节，沿用官网冷暖对照的护理科技品牌气质。字体为 Inter；大标题使用紧凑字距建立专业感，深色技术章节用原生渐变与几何示意表达 CNT 膜，而非假产品图。

## 3. 真正可复用的组件系统

| 原生 COMPONENT_SET | 真实变体 | 可编辑文字属性 |
| --- | --- | --- |
| Button | Tone = Primary / Secondary / Inverse；State = Default / Hover / Focus / Disabled；12 个变体 | `Label`（TEXT） |
| Input / Text Field | Default / Focus / Filled / Error / Disabled，5 个 | `Label`、`Value`、`Helper` |
| Input / Textarea | Default / Focus / Filled / Error / Disabled，5 个 | `Label`、`Value`、`Helper` |
| Card / Material | Default / Hover / Selected，3 个 | `Index`、`Title`、`Body`、`Link` |
| Nav / Desktop | Home / Product / Technology / Brand / Contact 五种当前栏目态 | 栏目态变体；官方 Logo 作导航 |
| Nav / Mobile | Default / Open，2 个 | 菜单开合态 |
| Footer | Desktop / Mobile，2 个 | 响应式变体组 |

按钮等不是画几张外观图：每个状态是原生 Component，Tone 与 State 为 VARIANT 属性；`Label` 为通过 `addComponentProperty` 创建的 TEXT 属性，在实例上可独立改写并回读。Input、Textarea、Card 同样支持实例文字覆写。直接改主组件或切换状态即可迭代，不必逐张重画。

**颜色样式 31 个**覆盖 Brand、Neutral、Surface、Accent、Energy、Dark、Feedback 七组；例如 Carbon `Color/Brand/Ink`、Warm Paper `Color/Surface/Paper`、Ember `Color/Accent/Ember`、Cyan `Color/Energy/Cyan`、Error `Color/Feedback/Error`，设计页同时展示色值与语义用法。

**文字样式 14 个**为 `Type/Display/XL`(84/88)、`L`(68/72)；Heading H1 56/62、H2 44/50、H3 32/38、H4 24/31、H5 18/26；Body L 18/30、M 16/26、S 14/22；Label L/M/S 与 Overline。每个样式持久化字体、字号、行高、字距、字重与用途。

间距、圆角、栅格和 Logo 使用规则在 `02 Foundations` 文档页以可读规范呈现，并落实到产生这些页面的相同尺寸体系。本轮持久化的原生样式是真实 Paint Styles 与 Text Styles；不把文档页里的间距标注夸称为额外的 Figma Variables。全部实际条目由序列化审计报告列出，不用截图冒充可编辑组件。

## 4. 真实品牌与官网内容的重构

视觉不再使用基线中的虚构品牌、虚构产品、假案例或自编英文句子。设计页的导航栏目、产品类别、商品名称、官方图片、公开标价、认证、技术词、合作路径、公司所在地与品牌从属信息均以 `https://flextherm.cn/` 的公开页面为据；抓取页面与资源清单留存于 `evidence/`、`assets/`，相关图片 URL、HTTP 200、时间和原始摘要可查。

官网公开产品线包括 Heating Pad、Heated Head Massager、Heated Knee Brace、Heated Waist Belt、Menstrual Heating Pad、Neck and Shoulder Heating Pad、Heated Blanket、Heated Pillow、Heated Plush Toy Pillow、Heated Pad、Heated Folding Pads、Heated Insoles、Heated Vest 等；本稿只采用实际有官网图的 10 个重点商品，不扩大为“全部在售型号”。首页与品类入口按 Personal Care / Household / Outdoor 结构组织。公开标价以官网核实的 USD 数字呈现，如 Neck & Shoulder `$39.99`、Menstrual `$34.99`、Heated Folding Pads `$49.99`、Heated Insoles `$59.99`、Heated Vest `$69.99`。

**企业案例口径：** 官网没有公开具名企业客户案例、客户 Logo、项目量化成效或客户引语。因此第 04 页不编造这些，改为官网实际提供的 Industry Applications / OEM-ODM 合作叙事，并在画板内标明 illustrative scenarios、不具名、不冒称背书。装备/材料性能数字与温度档位等按官网公开信息作为设计文案/规格骨架呈现；正式上线前应由品牌方核对最新型号说明。

**隐私与联系：** 不复制个人邮箱、私人电话或未公开联系人；关于/联系页采用 Partnerships & OEM/ODM、Product support、Brand & general enquiries 三条安全角色路径与表单，官方域名仅作为公开品牌信息。输入框、Textarea 与同意文本是真实可编辑组件实例；本轮没接真实后端、不声称已能发送询盘。

## 5. 实测、重复校验与素材权属

- 本轮最终 `.fig` 的序列化内容由只读结构核验生成 `reports/final-figma-saved-audit.json`：3 个 Figma Page；六个顶层 FRAME；865 个 TEXT 全部绑定样式；75 个真实图片填充分布于 20 种不同图片层；7 组件集、34 个 Component、27 个 Instance 及全部定义/引用保留。
- `tools/verify_delivery.py` 纯 Python 标准库，无网络依赖。它不调用制作工具，只是独立重算：最终 `.fig` 固定 SHA-256 与字节、每张截屏的 PNG 签名与尺寸、每个资产与校验清单、审计 JSON 的上述断言、旧 SVG 缺席。实跑结果见 `reports/verification.log`：**35/35 checks passed，exit 0**。
- 三张截图在 Figma Desktop 实际打开后截取；仅裁去顶部与交付无关的窗口栏，以 2564×1324 PNG 保存在 `screenshots/`。它们证明实际导入查看，不替代可编辑源文件。
- 内容依据可复查：`evidence/website-pages.json` 记录 10 个公开页面的来源 URL、HTTP 200、抓取 UTC 时间、原始摘要及设计用途（2026-12-23T10:19:03Z–10:23:26Z），包括首页、中文首页、产品总览、技术、关于、联系与四个产品详情。证据只保留公开事实，主动剔除官网页脚私人邮箱/电话，不向公开稿复制个人联系方式。
- 19 个资产都是官网公开位图/照片的展示优化或透明化派生，包含官方 Logo 的位图派生变体。官网未提供本轮可取得的 Logo 矢量源，本稿不声称是官方矢量。品牌、Logo、产品图和摄影版权归 FlexTherm 及原权利人，仅用于本重设计展示；不虚构素材来源或授权。详见 `ASSETS.md` 与 `evidence/website-downloads.json`。

## 6. 仅英文主稿时，中文版如何排

本轮六个画板是英文主稿，没有伪称中文成品页；中文版不建议在英文画板上逐句覆盖后直接交付，而是在同一个 `.fig` 中复制桌面/移动画板建立 `zh-CN` 版本，复用同一套颜色、圆角、间距标尺、按钮/输入/卡片变体与响应式栅格。具体排版：

1. **先定字体与字阶。** 中文正文/标题采用可商用且字重完整的中文无衬线（如 Noto Sans SC / Source Han Sans SC 的客户端可用版本），CNT、OEM/ODM、CE/RoHS、USD 与型号保留拉丁字母 Inter 或等价技术无衬线；中文标题行高比英文 Display/H1 约放 8–12%，字距由英文的大负字距改为近 0，中文标签不做 +2.4 宽字距；正文中文行高建议约 1.7，避免英文 Body 的 1.625 直接套用产生拥挤。
2. **导航与 hero。** 官网 `/cn/` 及中文栏目名称作为最终标签依据；桌面导航保持 Logo 左、栏目居中、CTA 右的骨架，中文栏目通常仅 2–4 字，需适当留白而非拉宽字间距。Hero 三行英文可改为两行中文主标题 + 一行副标题，保持左侧文案与右侧真实暖光图的 12 栏分割；关键词可换色，禁止为塞满行宽而压缩字号。
3. **产品卡与详情。** 产品名按官网中文名，不以直译替代；卡片保持 3×3 桌面和单列移动，短标题最多两行，超出用中文信息层级重排，不缩小到难读。详情页面价保留 USD 并沿用中文站实际币种/价格口径；规格表的英文参数值保留数字与单位一下标，中文标签左对齐，长参数换行不截断。
4. **技术与应用/关于/联系。** 深色 CNT 章节保持核心技术词的中英对照，首次出现给中文释义；四项应用卡中文标题≤8字、说明 2–3 行，保留“应用场景非客户案例”的中文声明。公司主张、认证缩写、角色联系路径与表单提示需业务/法务最终本地化；输入提示不照抄英文，隐私同意文案用中文正式版，无真实后端时持续标注为设计稿。
5. **移动端中文重排。** 390 宽页边距不变，高标题改两行、正文按语义断行；2×2 证据块中文标签可降一行，产品卡用横向/紧凑布局防挤字；底部 CTA 全宽按钮保持 48 高以上触控区域，字号不随视口无限缩小。对中文细笔画在暖纸底上适当提高字重或对比，逐页检查标点避头尾、孤字和溢出。

## 7. 交付边界与使用建议

本轮交付的是可编辑视觉源稿与真实设计系统，不是已开发网站。`.fig` 含状态变体与属性，但没有点击跳转原型连线、其他中间断点或中文成品画板；没有上线代码、CMS、支付/库存、后端表单或第三方商标授权。请在验收时用 Figma Desktop 打开六个画板与两页规范，在 `reports/verification.log` 查看 35 项实测，再把型号文案、价格/库存、认证主张与品牌素材授权交品牌方做上线前终审。需要继续返修时，以同一 `.fig` 与基础组件为单一源编辑，确保后续视觉、代码或本地化不回到互不对应的 SVG/tokens。
