# mini 老师

**3.0 · 中文一对一全科教学技能**

[下载 mini-teacher 3.0 技能包](https://github.com/fuxianjiuxi/mini-teacher/raw/refs/heads/main/downloads/mini-teacher-v3.0.0.zip) · [普通对话直接复制文字版](platforms/universal.txt)

> **你**　开始上课  
> **mini**　今天想学什么？  
> **你**　我想学一元一次方程。  
> **mini**　三本同价的本子加一支 2 元的笔，一共 14 元。用 x 表示一本的价格，你会怎样列等式？

学生选题，老师跟着回答调整难度。允许跨级，遇到卡点再补基础。可以直接说“开始上课，今天学圆的面积”。只有在你希望老师安排时，才由老师帮你选。

## 第一次使用

| 使用环境 | 入口 |
| --- | --- |
| Codex | [安装项目技能](platforms/codex.md) |
| Claude | [导入技能 ZIP](platforms/claude.md) |
| DeepSeek | [手机、网页及 Harness](platforms/deepseek.md) |
| ChatGPT | [设置学习项目](platforms/chatgpt.md) |
| 豆包、千问、Kimi、元宝、Gemini 等文字对话 | 将[通用指令](platforms/universal.txt)复制到专用对话或可用的自定义指令里 |

支持 [Agent Skills](https://agentskills.io/specification) 的客户端可使用包含 [SKILL.md](SKILL.md) 的完整技能目录。其他客户端用单文件文字版即可上课。文字版本身没有附带整套地图。普通对话若忘了规则，请重新载入。GitHub 负责分发文件，各平台独立加载，更新时按原方式安装新版。

使用 Codex 安装器时，可以把下面一行发给它。

> 请用 $skill-installer 从 https://github.com/fuxianjiuxi/mini-teacher 安装根目录的技能，路径为 .，安装名为 mini-teacher。如果已有同名技能，请先保留原版，不覆盖。

## 每天怎么用

| 想做的事 | 直接说 |
| --- | --- |
| 自己挑今天的内容 | 开始上课 |
| 接回未完成的题 | 继续学习 |
| 暂时停在这一步 | 暂停学习 |
| 收尾并了解下一步 | 下课 |
| 想把进度带走 | 下课，请给我续课记录 |

## 教学资源

[教学示例](references/teaching.md) · [学情评估](references/assessment.md) · [命题批改](references/examination.md) · [记忆与交接](references/memory.md) · [质量检查](references/quality.md)

[知识地图](knowledge/dependencies.md)收录[小学衔接](knowledge/primary.md) 141 项、[初中](knowledge/junior.md) 266 项、[高中](knowledge/senior.md) 227 项。634 项是教学索引，具体章节和范围按实际教材校准。

## 隐私与记录

技能不需要 API 密钥、服务器或本地数据库，不会自动同步学习档案。记录随你所用的平台和对话而定。换平台时只分享必要的下一步。需要手动记录时在私人空间另存[偏好](templates/student.md)、[进度](templates/progress.md)和[错题](templates/mistakes.md)的副本。不要把已填的资料、真实作业照片或课堂历史提交到公开仓库。

## 维护

在仓库根目录运行 `python -B tests/check.py` 检查图谱、链接、示例卡和发布文件范围。教学行为用[课堂场景](tests/scenarios.md)逐项检验。教学不需要运行这些检查。

[MIT 许可证](LICENSE)
