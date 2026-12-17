# 在 DeepSeek 用 mini

## 普通聊天网页或手机

在一个新对话中发送[通用指令](universal.txt)全文，等确认后说“开始上课”。下次回到这个对话即可。若换了新对话或早期内容已超出上下文，重新载入指令。要迁移进度，把上次的简短记录一起发过去，再说“继续学习”。

## DeepSeek Harness

使用支持本地技能发现的预设。将技能文件夹放到项目的 `.agents/skills/mini-teacher/` 下，确认其中直接包含 SKILL.md，保留配套目录。检查可用技能列表，识别后说“开始上课”。若没有触发，明确要求使用 mini-teacher，仍不可用就采用上面的文字方式。

[DeepSeek 产品入口](https://www.deepseek.com/) · [Harness 技能发现规则](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/subsystems/skills.md)
