# qiaomu-cover-designer

> 把文章变成公众号横封和分享方图，或生成多风格 5:2 概念封面。
> Turn an article, idea, or headline into multiple 5:2 cinematic concept-cover candidates.

<p align="center">
  <a href="https://github.com/joeseesun/qiaomu-cover-designer/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/joeseesun/qiaomu-cover-designer?style=for-the-badge&logo=github" /></a>
  <a href="https://github.com/joeseesun/qiaomu-cover-designer/issues"><img alt="Issues" src="https://img.shields.io/github/issues/joeseesun/qiaomu-cover-designer?style=for-the-badge&logo=github" /></a>
  <a href="https://github.com/joeseesun/qiaomu-cover-designer/commits/main"><img alt="Last commit" src="https://img.shields.io/github/last-commit/joeseesun/qiaomu-cover-designer?style=for-the-badge&logo=git" /></a>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-blue.svg?style=for-the-badge" /></a>
</p>

```bash
npx skills add joeseesun/qiaomu-cover-designer
```

<p align="center">
  <img src="docs/assets/demo-cover.png" alt="qiaomu-cover-designer generated 5:2 concept cover example" width="100%" />
</p>

## 给公众号做封面

说“给这篇文章做公众号封面”，附上定稿标题和正文。默认出一套 [公众号封面](references/wechat.md)，检查横图居中裁方后是否保留标题和关键动作。可与 [乔木博客发布 Skill](https://github.com/joeseesun/qiaomu-blog-opensource/tree/main/ecosystem/qiaomu-blog-publish-skill) 一起使用。

- [ ] 启用智能体内置生图工具。只有链接时另需 qiaomu-markdown-proxy，粘贴正文可直接使用。
- [ ] 安装 [ImageMagick 7](https://imagemagick.org/script/download.php)，在终端运行 `magick -version` 确认版本。macOS 可执行 `brew install imagemagick`。

1. 在目标项目运行上面的安装命令，选择使用的智能体。
2. 提供文章，说明“做公众号封面”。结果包含 1800×766、900×383 和 1:1 方图。
3. 已有本轮横图时也可以本地检查裁切，在技能目录运行 `bash scripts/wechat-export.sh wide.png export`。新目录中可查看 `auto-crop.png`。如提示目录已存在，请改用新目录。

以下多风格规则仅适用于通用封面。

## 为什么值得用

普通封面生成很容易落进两个坑：要么只是漂亮插画，要么只是把标题放大。

`qiaomu-cover-designer` 的目标不是套模板，而是先读懂内容背后的含义、情绪、隐喻和传播张力，再把它转译成极简、有力、清晰、有记忆点的视觉概念。

它尤其适合：

- 公众号首图、X/Twitter 封面、博客头图
- 技术观点、AI 产品分析、商业洞察
- 需要多风格候选，而不是单张抽卡碰运气的封面工作流

## 核心能力

- **全文理解再出图**：URL 输入必须先读取完整 Markdown，不能只看标题或摘要。
- **多风格覆盖**：默认覆盖高级概念封面、展览级主题海报、语义隐喻图形海报。
- **快慢两种模式**：`full` 默认 6 张；`quick` 默认 3 张，适合先看方向。
- **文字优先**：主文字必须来自用户输入或原文理解，要求大、清晰、醒目、无裁切、无乱码。
- **审查闸门**：`design_reviewer` 只做 `pass` / `fail` / `redraw` 质检，不写冗长审美作文。
- **只重抽失败候选**：二轮默认保留通过候选，只重抽 `redraw` 候选，减少无效等待。

## 快速开始

安装后，在 Codex / Claude Code 中直接用自然语言触发：

```text
生成封面：https://example.com/article
```

```text
快速生成封面：这篇文章讲的是 AI 工具从聊天窗口走向组织工作系统
```

```text
做一张 5:2 横向高级概念海报，内容如下：……
```

## 输出是什么

第一轮默认输出：

1. `full` 模式：6 张 5:2 候选图，每个启用设计风格 2 张。
2. `quick` 模式：3 张 5:2 候选图，每个启用设计风格 1 张。
3. 每张图对应的概念方向和真实图片路径。
4. 审查者推荐的最优候选，以及 `pass` / `fail` / `redraw` 状态。

如果继续迭代，默认只重抽失败候选，不整轮重来。

## 工作流

```mermaid
graph LR
    A[输入 URL 或正文] --> B[读取全文]
    B --> C[提炼 source_brief]
    C --> D[规划多风格 prompts]
    D --> E[生成候选图]
    E --> F[Gatekeeper 审查]
    F --> G{是否有 redraw?}
    G -->|有| H[只重抽失败候选]
    G -->|无| I[展示全部候选和推荐图]
```

## 前置要求

- [ ] 已安装 Codex / Claude Code，并具备可用的生图能力。
- [ ] 如果输入 URL，需要安装或可用 `qiaomu-markdown-proxy`，用于抓取完整 Markdown。
- [ ] 如果要发布或验证这个 skill，需要安装 GitHub CLI 和 Node.js/npm。

## 目录结构

```text
qiaomu-cover-designer/
├── SKILL.md
├── agents/interface.yaml
├── evals/trigger_eval.py
├── scripts/wechat-export.sh
├── references/
│   ├── design-styles.md
│   ├── wechat.md
│   ├── generation-workflow.md
│   ├── review-rubric.md
│   ├── source-intake.md
│   └── style-combinations.md
└── docs/assets/demo-cover.png
```

## 验证

```bash
python3 evals/trigger_eval.py
```

发布者可额外验证安装发现：

```bash
npx skills add joeseesun/qiaomu-cover-designer --list
```

## Troubleshooting

| 问题 | 原因 | 处理 |
| --- | --- | --- |
| 只生成了一张图 | 公众号默认一套，或用户明确要求单张 | 使用 `full` 模式，或明确说“生成多风格候选” |
| 图中文字错了 | 生图模型对长中文标题不稳定 | 缩短主文字，删除小字，只重抽该候选 |
| 候选里混入上一轮图片 | 没有建立本轮 manifest 或用 `find` 猜最新文件 | 使用 `run_id` 绑定本轮路径，交付前核对 source_title |
| URL 只读到标题 | 抓取结果是摘要、目录、登录墙或错误页 | 使用 `qiaomu-markdown-proxy` fallback；仍失败则停止生成 |

## 隐私说明

- Skill 规则本身不包含 API Key、账号密码或私有 token。
- URL 抓取和图片生成会依赖当前 Codex / Claude Code 环境中可用的工具。
- 发布仓库不应包含本地运行产物；`outputs/` 已被 `.gitignore` 排除。

<!-- qiaomu-profile:start -->
## 关于向阳乔木

向阳乔木（乔向阳 / Joe）是一位实践型 AI 产品与内容创作者，长期把前沿 AI 变化转译成可复用的工作流、产品判断、AI 编程实践、AI 搜索实践和 GEO/AI 营销方法。

- 个人网站: https://qiaomu.ai
- 博客: https://blog.qiaomu.ai
- X: https://x.com/vista8
- GitHub: https://github.com/joeseesun/
- 微信公众号: 向阳乔木推荐看

### 支持与关注

| 打赏支持 | 微信公众号 |
|---|---|
| <img src="assets/qiaomu-profile/qiaomu_reward_qr.png" alt="向阳乔木打赏二维码" width="180" /> | <img src="assets/qiaomu-profile/qiaomu_wechat_public_account_qr.jpg" alt="向阳乔木推荐看公众号二维码" width="180" /> |
| 感谢支持乔木持续分享 AI 实践 | 扫码关注「向阳乔木推荐看」 |

<!-- qiaomu-profile:end -->

## English

`qiaomu-cover-designer` is a reusable agent skill for generating multiple 5:2 concept-cover candidates from an article, URL, headline, or pasted content.

It reads the source first, extracts the central claim and emotional tension, plans several visual metaphors across registered design styles, generates candidates, then uses a gatekeeper reviewer to mark each image as `pass`, `fail`, or `redraw`.

Install:

```bash
npx skills add joeseesun/qiaomu-cover-designer
```

Natural-language examples:

```text
Generate a 5:2 concept cover for this article: https://example.com/post
```

```text
Quick cover preview: AI tools are becoming workplace systems
```

## 版权信息

Copyright (c) 向阳乔木.

- X: https://x.com/vista8
- GitHub: https://github.com/joeseesun/
