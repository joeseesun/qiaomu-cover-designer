# 原文读取流程

URL 是内容入口，不是封面文字。收到 URL 后必须先读原文，再进入生图提示词阶段。

## 使用 qiaomu-markdown-proxy

遵循 `qiaomu-markdown-proxy` 的 URL 路由规则。当前可用路径：

- `~/.claude/skills/qiaomu-markdown-proxy`，本机是到 `~/.agents/skills/qiaomu-markdown-proxy` 的符号链接
- `~/.agents/skills/qiaomu-markdown-proxy`

优先复用该 Skill 的脚本：

| URL 类型 | 读取方式 |
| --- | --- |
| `mp.weixin.qq.com` | `python3 ~/.claude/skills/qiaomu-markdown-proxy/scripts/fetch_weixin.py "URL"` |
| `feishu.cn/docx/` / `feishu.cn/wiki/` / `larksuite.com/docx/` | `python3 ~/.claude/skills/qiaomu-markdown-proxy/scripts/fetch_feishu.py "URL"` |
| `huggingface.co/papers/` | 先找到 arXiv 链接，再走 `extract_tex.py` |
| `arxiv.org/abs/` / `arxiv.org/pdf/` | `python3 ~/.claude/skills/qiaomu-markdown-proxy/scripts/extract_tex.py "URL"` |
| `.pdf` URL 或本地 PDF | `extract_pdf.sh` 或 r.jina.ai PDF 代理 |
| 其他网页 | `bash ~/.claude/skills/qiaomu-markdown-proxy/scripts/fetch.sh "URL"` |

这里把 `qiaomu-markdown-proxy` 当作内部读取步骤。不要执行完“保存 Markdown”就停止；抓到原文后继续做封面分析。

## 完整性验证

生成封面前必须判断 `full_text_status`。

`complete` 的最低标准：

- 有正文段落、章节、线程内容、论文结构或公众号正文，而不只是标题/摘要。
- 抓取内容能支持判断核心论点、情绪、隐喻和传播张力。
- 对普通文章，正文通常应明显超过标题和元信息；如果只有几行，除非原文就是短帖，否则视为 `partial`。

`partial` 的常见信号：

- 只有网页 `<title>`、H1、description、OpenGraph 摘要或搜索片段。
- 输出包含登录墙、权限提示、反爬错误、404、Access Denied。
- 抓取结果只有目录、推荐列表、导航、评论区或广告。
- PDF 只抓到封面/摘要，没有正文。

处理顺序：

1. 换 `qiaomu-markdown-proxy` 的 fallback 路由重试。
2. 对特殊来源使用对应脚本，例如 WeChat、Feishu、arXiv、PDF。
3. 仍无法读到原文时停止，告诉用户“无法读取原文正文”，并说明缺少什么。

## 阅读输出

`source_reader` 必须输出：

```yaml
source_type: url
original_url: "https://..."
title: "原文标题"
full_text_status: complete
evidence_read: "已读取正文的哪些部分，例如开头、关键小节、结尾/全文结构"
core_claim: "核心论点"
emotional_tone: "情绪状态"
visual_tension: "最适合转译成画面的张力"
cover_text: "画面主文字"
source_notes: "用于提示词导演的补充信息"
```

## 主文字选择

主文字必须服务传播，而不是机械复制长文。

优先级：

1. 用户显式给出的短句或标题。
2. 原文标题或 H1，前提是它能代表全文。
3. 原文中的核心金句。
4. 基于全文提炼的一句封面主标题。

如果原文标题太长，提炼为更适合封面的短句，但必须保持原文精神。中文建议 6-18 字；英文建议 2-7 个词。不要为了短而改变事实。
