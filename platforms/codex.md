# 在 Codex 用 mini

选一种方式。若本机已经安装带个人档案的同名技能，保留原技能。需要对照通用版时用单独的测试环境，避免两份同名技能竞争。

- 从 GitHub 安装时，在 Codex 里对技能安装器说“请用 $skill-installer 安装当前 mini-teacher 仓库根目录的技能，安装名 mini-teacher”，并附仓库 URL。
- 从下载包安装时，把解压出的 mini-teacher 文件夹放在目标项目的 `.agents/skills/` 下。检查路径为 `.agents/skills/mini-teacher/SKILL.md`。技能目录内的 references、knowledge 和 templates 要一起保留。

在项目中新开对话，说“开始上课”。若没有选中技能，输入“$mini-teacher 开始上课”。项目已有指令时保留原文，可追加一行“学生明确开课、续课或下课时使用 $mini-teacher”。仅限学习项目。

[OpenAI 技能说明](https://learn.chatgpt.com/docs/build-skills) · [官方安装器](https://github.com/openai/skills/blob/main/skills/.system/skill-installer/SKILL.md)
