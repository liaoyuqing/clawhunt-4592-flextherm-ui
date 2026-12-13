# Self-review

这份记录是交付前我自己跑过的东西和看到的结果，不是对设计的主观评价。所有数字来自本机最近一次运行。

## 环境

Windows + PowerShell；Python 3（仅标准库，PNG 尺寸直接读 IHDR，不依赖 PIL）；Node 20 与 playwright-core（Chromium 由 Playwright 自带，无网络请求、无外部 CDN、无网络字体）。

## 跑过的命令与结果

| 命令 | 结果 |
|------|------|
| `python tools/build_components.py` | 7 张组件表写出：button 720x470、input 720x580、card 720x440、tag 720x330、nav 720x486、footer 720x580、product-card 720x830 |
| `python tools/build_spec.py` | `docs/spec.md` 写出，11499 字符 / 176 行，内容全部取自 `design/tokens.json` |
| `node tools/export_svg.mjs` | 6 个页面 SVG，退出码 0；home 1440x3397 / 251 组 / 159 文本，products 1440x2430 / 187 / 119，product-detail 1440x3187 / 243 / 159，cases 1440x2492 / 177 / 112，about-contact 1440x2833 / 173 / 127，home-mobile 390x1812 / 81 / 49 |
| `node tools/capture.mjs` | 12 张 PNG，退出码 0；五张桌面首屏 2880x1800，移动首屏 780x1688；整页 home 2880x6794、products 2880x4860、product-detail 2880x6374、cases 2880x4984、about-contact 2880x5666、home-mobile 780x3624 |
| `python tools/contrast_audit.py` | 全部组合通过；正文类最低 4.75:1，非文本最低 3.17:1 |
| `python tools/check_delivery.py` | 全部断言 PASS（日志逐条列出），RESULT: PASS，退出码 0（日志 `docs/checks/check_delivery.log`） |

## 逐项核对

| 要求 | 核对方式 | 结论 |
|------|----------|------|
| 可编辑设计源 | 六个 SVG 逐页 XML 解析；每组命名区块（nav/hero/section-*/footer）存在；文本节点 49–159 个；tokens 五组齐备且颜色全为六位 HEX | 通过（以 SVG+tokens 等价物替代 .fig，文档已注明） |
| 五页桌面高保真 | 逐张读 PNG 头，全部 2880x1800；整页高度与 SVG 画布严格 2 倍 | 通过 |
| 移动端 | 780x1688 首屏；汉堡 44x44、按钮 48 高；断点与栅格写入 spec | 通过 |
| 规范 | spec 由 token 生成；对比度按 WCAG 公式重算，阈值硬编码在脚本内（正文 4.5、非文本 3.0） | 通过 |
| 去模板化 | 五页各自骨架（分栏 hero / 左侧目录 / 器械大图 / 错位网格 / 时间轴），无重复版式 | 通过（主观项，已写入 spec 的视觉概念与三条决策） |
| 两轮修改 | 范围与流程写入 README 与 SOLUTION，CHANGELOG 保留实际修改记录 | 通过 |
| 内容合规 | 扫描 21 个站点与设计文件：无客户真实名称、无真实邮箱/手机号/裸 IP、无占位词 | 通过 |

## 途中修掉的问题

- 警示色 #A9642A 在暖底 #FBF1E7 上只有 4.15:1 → 改为 #945522（5.26:1）。
- 输入框/幽灵按钮描边 #C9D4DA 只有 1.51:1 → 新增 `neutral.uiBorder` #7E8D99（3.41:1 / 3.17:1），浅发丝线降为纯装饰。
- 布局里 10 处 22px 间距不是 4 的倍数 → 统一为 24px，`spacing.semantic.cardPadding` 同步为 24。
- 联系表单占位邮箱 `name@hospital.org` 是真实域名 → 改为 `name@hospital.example`，组件表重建。
- 四个页面缺 viewport meta → 补齐并重新截图。
- 一次用 PowerShell 整文件重写 `tools/build_components.py` 时把非 ASCII 字符写坏，导致脚本语法错误；已修复（`·`、`✓`、`↑` 三处）并全量重建七张组件表，重建后逐张确认无乱码。

## 风险与边界

- 没有 `.fig`：Figma 内的组件变体与样式需按导入文档一次性建立；这是本单最主要的替代说明，已在 SOLUTION 的「与提案的差异」首条写清。
- 字体是系统栈：不同机器上字形略有差异，截图以本机 Chromium 为准。
- 页面 HTML 只作为矢量源与截图的渲染载体，不含任何业务逻辑；若客户后续要可点击原型，属于新范围。
- 两轮修改流程尚无真实客户意见检验，只能保证流程与范围写清、改动可追溯（CHANGELOG）。
- `node_modules/` 不入库（`.gitignore` 已排除），复现需先 `npm install`。