# ThermaCARE Medical 企业官网 UI 视觉改版 · 交付说明

订单 #4592。虚构品牌 ThermaCARE Medical（医用升温与体温管理设备）官网视觉体系：设计 token、组件库、分层可编辑矢量源、五张桌面高保真、一张移动端高保真、规范文档与自检脚本。全部文案、产品、案例、联系人、电话与邮箱均为虚构；未使用客户真实名称、真实 Logo 或任何第三方图片。

视觉方向：简约、克制、仪表盘式的科技感。单一深青主色 #0B6B78，深墨色 #0A141C 承载数据带，其余大面积留白，靠发丝线、等宽数字与几何线框建立秩序，不用照片堆砌，也不用行业常见的蓝绿渐变模板。

## AC1 可编辑设计源（Figma 等价物）

**依据**：本单技术约定明确写「无 Figma 授权环境：以分层 SVG + design tokens JSON + 组件规范作为源文件等价物，并在正文如实说明」，因此本单按该等价物交付，不产出 .fig 二进制（.fig 无法在无 Figma 账号的环境里校验）。

**做法**：本机无 Figma 授权，交付 Figma 可编辑源的等价物，同一份信息可无损导入：① 每页一张分层 SVG，图层按区块命名（`nav` / `hero` / `section-*` / `footer`），文字是真正的 `<text>` 元素而不是轮廓化的路径，导入后逐条可改；② `design/tokens.json` 收录颜色、字号阶梯、间距、圆角、阴影与栅格，可直接在 Figma 里建成 Color/Text/Effect styles；③ 七张组件状态表，作为组件库的视觉依据；④ 导入步骤文档。

**证据文件**：`design/pages/` 六个 SVG；`design/tokens.json`；`design/components/` 七个 SVG；`design/components.md`；`docs/figma-import.md` 与随图走的 `design/figma-import.md`。

**可复现命令**：`node tools/export_svg.mjs` 由 `site/*.html` 生成页面 SVG；`python tools/build_components.py` 生成组件表。

**实测数字**：

| 页面源 | 画布 | 分组 | 可编辑文本节点 | 命名区块 |
|--------|------|------|----------------|----------|
| home.svg | 1440 x 3397 | 251 | 159 | 7 |
| products.svg | 1440 x 2430 | 187 | 119 | 6 |
| product-detail.svg | 1440 x 3187 | 243 | 159 | 8 |
| cases.svg | 1440 x 2492 | 177 | 112 | 7 |
| about-contact.svg | 1440 x 2833 | 173 | 127 | 6 |
| home-mobile.svg | 390 x 1812 | 81 | 49 | 6 |

`node tools/export_svg.mjs` 逐张打印的真实输出（节选）：

```
home  1440x3397  groups=251  text=159  kb=50
products  1440x2430  groups=187  text=119  kb=39
product-detail  1440x3187  groups=243  text=159  kb=45
cases  1440x2492  groups=177  text=112  kb=32
about-contact  1440x2833  groups=173  text=127  kb=34
home-mobile  390x1812  groups=81  text=49  kb=16
```

SVG 头部与文字节点的实际片段（design/pages/home.svg）：

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="3397" viewBox="0 0 1440 3397" font-family="system-ui, ...">
  <g id="page-home">
<text x="162" y="45.9" font-family="system-ui" font-size="14" font-weight="600" fill="#101c24" letter-spacing="2.5" xml:space="preserve">Therma</text>
<text x="240" y="45.9" font-family="system-ui" font-size="14" font-weight="600" fill="#0b6b78" letter-spacing="2.5" xml:space="preserve">CARE</text>
```


token 共 22 个颜色、12 级字号、11 级间距、5 档圆角、4 组阴影、12 列栅格（1200 容器 / 120 边距 / 24 栏距）。组件表七类：Button 5 态、Input 5 态、Card 4 态、Tag 4 态、Nav 3 态、Footer 3 态、ProductCard 4 态。

## AC2 五页桌面高保真

**做法**：页面以静态 HTML + CSS 手写，不引外部 CDN、不加载网络字体，字体栈为 system-ui 系；器械示图、地图、图标全部用内联 SVG 与 CSS 渐变绘制。用 Playwright 自带 Chromium 以 1440×900 视口、deviceScaleFactor=2 截首屏，再截整页版本。

**证据文件**：`shots/desktop/*-1440x900.png` 五张，`shots/full/*-full.png` 六张；渲染源为 `site/index.html`、`products.html`、`product-detail.html`、`cases.html`、`about.html` 与 `site/assets/css/site.css`。

**可复现命令**：`node tools/capture.mjs`（输出目录 `shots/`，逐张打印宽高与页面高度）。

**实测数字**：五张首屏均为 2880×1800；整页分别为 home 2880×6794、products 2880×4860、product-detail 2880×6374、cases 2880×4984、about-contact 2880×5666，与对应 SVG 画布高度严格成 2 倍关系（自检脚本逐张核对）。

## AC3 移动端适配

**做法**：首页单独出 390×844 版式，不是桌面版的等比缩小：导航压到 64px 高、汉堡按钮 44×44 触控区、主标题 34px/1.08 两行断句、按钮满宽纵向排列、产品卡改为横向滑动卡带、指标改为两列网格、结尾 CTA 为深色圆角块。

**证据文件**：`site/mobile.html`；`shots/mobile/home-mobile-390x844.png`；`shots/full/home-mobile-full.png`；`design/pages/home-mobile.svg`。

**实测数字**：首屏 780×1688（390×844 的 2 倍），整页 780×3624；移动端外边距 20px、4 列、栏距 12px；小节纵向内距 40px；正文 15px/1.6，卡片正文 12px/1.55；主按钮高 48px、次按钮 48px、汉堡 44px，均不小于 44px 触控尺寸。断点表：mobile 390 / tablet 768 / laptop 1280 / desktop 1440 / wide 1680。

## AC4 颜色、字体与组件规范

**做法**：`docs/spec.md` 由 `tools/build_spec.py` 从 `design/tokens.json` 生成，不是手抄，所以文档与 token 不会漂移。内容含：22 个颜色的 HEX/RGB/用途/实测对比度；拉丁字号阶梯 12 级（字号、行高、字距、字重、用途）与中文版字号阶梯（含字体回退与每行字数）；8pt 间距阶梯与语义间距；12 列栅格与 1200 容器换算；圆角与四级阴影；七类组件规格表（尺寸、内距、状态、交互尺寸）；可访问性判定与断点。

**证据文件**：`docs/spec.md`；`design/tokens.json`；`docs/checks/contrast.log`。

**可复现命令**：`python tools/build_spec.py`；`python tools/contrast_audit.py`。

**实测数字**（WCAG 2.1 相对亮度公式在自己写的脚本里重算，阈值硬编码为正文 4.5:1、非文本 3.0:1）：正文 #3E5261 / 白 8.13:1，在浅灰 #F4F7F8 上 7.55:1；标题 #101C24 / 白 17.30:1；次要文字 #647585 / 白 4.75:1（全站正文类最低值）；深底正文 #E6EDF1 / #0A141C 15.71:1，深底次要 7.40:1；警示 #945522 / 暖底 #FBF1E7 5.26:1；交互边框 #7E8D99 / 白 3.41:1、/ 浅灰 3.17:1（非文本最低值，仍高于 3.0:1）。

过程中据此改过两处真实缺陷：警示色原 #A9642A 在暖底上只有 4.15:1，改为 #945522；输入框与幽灵按钮描边原 #C9D4DA 只有 1.51:1，新增 `neutral.uiBorder` #7E8D99 专用于可交互边界，浅色发丝线降级为纯装饰。两处都是改色板而不是改阈值。

## AC5 风格与去模板化

**概念**：把官网当成一台临床仪器的前面板来做——深青是唯一的彩色，其余由墨黑、白与三级冷灰构成；数字用等宽字，右侧对齐、带单位；分区靠发丝线与留白，不靠阴影卡片堆叠；器械与场景用几何线框、同心圆、渐变热区来示意，避免图库照片带来的通用感。

**三个设计决策**：

1. 单一主色 + 深墨数据带。医疗行业常见蓝绿渐变与圆角卡片，这里只用一支深青，并用整幅墨色区块承载指标与结尾 CTA，页与页之间靠明暗节奏区分。理由是让 6500 分档的视觉一眼可辨，同时让深色区块承担强调而不额外增加第三种颜色。
2. 数据优先的排版。所有关键数字走等宽字体、单独一行、配小号大写标签；正文控制在 1–2 句、行长 46–56 字符。理由是采购与临床读者先看参数再看叙述，等宽数字在截图与打印里也更稳。
3. 每页独立骨架。首页是分栏 hero + 指标带 + 三卡体系；产品页是左侧常驻目录 + 右侧产品卡阵列；详情页是器械大图 + 规格表 + 字段说明；案例页是错位网格 + 大引语 + 汇总带；关于页是时间轴 + 双栏联系表单。理由是同模板换标题最容易被判模板化，五页各有自己的网格与阅读顺序。

此外全站共用一套 12 列栅格、统一的 84px 导航与发丝线规则，保证五页仍是同一个品牌。

## AC6 两轮集中修改

**流程**：第一轮收结构性意见（区块顺序、页面构图、字号阶梯、组件形态），第二轮收收尾意见（间距、颜色权重、文案删减、示图处理）。每轮一次性收齐意见、一次性改完、一次性交付刷新后的截图与 SVG，并在 `CHANGELOG.md` 追加一条记录。范围内的小修改直接改，不额外计轮；方向性变更按新范围处理，不塞进第三轮。

**证据文件**：`CHANGELOG.md`（含 2026-12-13 对比度修复与 2026-12-14 间距对齐两条实际修改记录）；`README.md` 的「两轮修改」小节。

## 自检

`python tools/check_delivery.py` 用标准库独立断言：六张首屏截图的精确像素、六张整页截图与 SVG 画布高度的 2 倍关系、六个页面 SVG 的 XML 合法性与命名区块、token 分组与「间距全为 4 的倍数」、从 token 重算的对比度、七张组件表与文档表格互相对应、六个 HTML 的样式表与 viewport、站点与设计文件里不出现客户名、真实邮箱、真实手机号、裸 IP 与模板填充词，以及交付文档齐备。失败时打印文件名与原因并以非零码退出，日志写入 `docs/checks/check_delivery.log`。当前结果 PASS，退出码 0。

## 自检输出摘录

`python tools/check_delivery.py` 的实际输出尾部（完整日志在 docs/checks/check_delivery.log）：

```
PASS  design/pages/home.svg is well-formed, 7 named sections, 159 editable text nodes
PASS  shots/desktop/home-1440x900.png is 2880x1800; full page 2880x6794 = 2x canvas 3397
PASS  22 colours, 12 type steps, 11 spacing steps, 5 radii, 4 shadows -- all spacing multiples of 4
PASS  7 component sheets match the tables in docs/spec.md
PASS  21 site and design files scanned: no client name, no real email, phone or IP
RESULT: PASS (all assertions passed)
```
### 从干净克隆复现（真实执行，非转述）

```
$ git clone --depth 1 https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui clean
$ cd clean && npm install
added 1 package in 1s
$ node tools/export_svg.mjs
home  1440x3397  groups=251  text=159  kb=50
products  1440x2430  groups=187  text=119  kb=39
product-detail  1440x3187  groups=243  text=159  kb=45
cases  1440x2492  groups=177  text=112  kb=32
about-contact  1440x2833  groups=173  text=127  kb=34
home-mobile  390x1812  groups=81  text=49  kb=16
export exit=0
$ python tools/build_components.py
components written: 7
$ python tools/check_delivery.py
RESULT: PASS (all assertions passed)
```

即：全新目录、无本地缓存状态下，靠仓库自身与一条 `npm install` 就能重建 6 张分层 SVG、7 张组件表并让全部断言通过。
## 仓库

全部源码、设计源（分层 SVG + tokens）、截图、规范文档与自检脚本都在 https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui （公开仓库，README 含从零复现的命令）。

## 与提案的差异

1. **Figma 源文件 → 分层 SVG + token + 组件库**。提案写的是 Figma 可编辑源；本机无 Figma 授权，因此交付等价物：图层命名、文字可编辑、颜色与字号由 token 定义，并给出一次性导入 Figma 的步骤。导入后即可继续在 Figma 内编辑，不需要重画。
2. **不使用客户真实名称与素材**。交付物中品牌、产品、案例医院、联系人、电话、邮箱全部虚构，站内不出现客户真实名称与 Logo，也不复制其官网文案与图片，仅参考其信息结构。
3. **不含前后端开发**。本单为视觉设计，交付的是设计源、规范与高保真稿，页面 HTML 仅作为矢量源与截图的渲染载体，不含业务逻辑、接口或部署配置。

## 已知边界

- 没有 `.fig` 文件：Figma 内的一键换色、组件变体需要按 `docs/figma-import.md` 导入后自行建立，导入本身是一次性操作。
- 字体为系统字体栈，不是商用字体授权；换品牌字体只需改 `typography.families` 与 CSS 变量各一处。
- 交付为静态视觉稿，按钮与输入框展示状态但不含交互逻辑与原型连线；可点击原型属于另一范围。
- 截图由本机 Chromium 渲染，不同版本可能存在 1px 级换行差异，但页面高度与自检断言均以本次导出的文件为准。