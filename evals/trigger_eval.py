#!/usr/bin/env python3
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def require(path: str, needle: str) -> None:
    text = (ROOT / path).read_text(encoding="utf-8")
    if needle not in text:
        raise SystemExit(f"Missing required text in {path}: {needle}")


def main() -> None:
    require("SKILL.md", "qiaomu-cover-designer")
    require("SKILL.md", "生成封面")
    require("SKILL.md", "qiaomu-markdown-proxy")
    require("SKILL.md", "禁止只读网页标题")
    require("SKILL.md", "6 张")
    require("SKILL.md", "向阳乔木")
    require("SKILL.md", "交付闸门")
    require("SKILL.md", "Markdown 图片语法")
    require("SKILL.md", "不得复用上一轮图片")
    require("README.md", "https://x.com/vista8")
    require("README.md", "https://github.com/joeseesun/")
    require("agents/interface.yaml", "forbidden_shortcut")
    require("agents/interface.yaml", "delivery_presenter")
    require("agents/interface.yaml", "delivery_rule")
    require("agents/interface.yaml", "image_manifest")
    require("agents/interface.yaml", "show all current-run candidates")
    require("references/source-intake.md", "URL 是内容入口，不是封面文字")
    require("references/source-intake.md", "qiaomu-markdown-proxy")
    require("references/source-intake.md", "partial")
    require("references/design-styles.md", "设计风格注册表")
    require("references/design-styles.md", "concept_cover_5x2")
    require("references/design-styles.md", "exhibition_theme_poster_5x2")
    require("references/design-styles.md", "semantic_metaphor_poster_5x2")
    require("references/design-styles.md", "基于词语含义自动构建视觉隐喻")
    require("references/design-styles.md", "每个启用的设计风格都必须生成对应图片")
    require("references/design-styles.md", "默认让主标题和小字在生图阶段直接成为画面的一部分")
    require("references/design-styles.md", "不要先生成无字底图再用本地脚本把文字贴上去")
    require("references/style-combinations.md", "视觉风格组合参考库")
    require("references/style-combinations.md", "日系明亮动漫感")
    require("references/style-combinations.md", "童趣绘本质感")
    require("references/style-combinations.md", "复古港风霓虹")
    require("references/style-combinations.md", "宋代美学")
    require("references/style-combinations.md", "不局限于这里列出的 20 种")
    require("references/review-rubric.md", "隐喻来自全文精神")
    require("references/review-rubric.md", "风格覆盖")
    require("references/review-rubric.md", "文字融合")
    require("references/review-rubric.md", "风格组合")
    require("references/generation-workflow.md", "发散原则")
    require("references/generation-workflow.md", "设计风格覆盖")
    require("references/generation-workflow.md", "style-combinations.md")
    require("references/generation-workflow.md", "semantic_metaphor_poster_5x2")
    require("references/generation-workflow.md", "克制原则")
    require("references/generation-workflow.md", "不要默认科技界面")
    require("references/generation-workflow.md", "默认不要生成无字底图后再用本地脚本叠加文字")
    require("references/generation-workflow.md", "本轮产物隔离")
    require("references/generation-workflow.md", "Image Manifest")
    require("references/generation-workflow.md", "最终回复必须展示图片本身")
    require("references/generation-workflow.md", "A/B/C/D/E/F")
    require("references/review-rubric.md", "发散质量")
    print("trigger_eval: ok")


if __name__ == "__main__":
    main()
