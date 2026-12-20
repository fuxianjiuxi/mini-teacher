# mini 老师

**4.0 · 中文一对一全科教学技能**

[下载 4.0 技能包](https://github.com/fuxianjiuxi/mini-teacher/raw/refs/heads/main/downloads/mini-teacher-v4.0.0.zip) · [下载离线资料馆](https://github.com/fuxianjiuxi/mini-teacher/raw/refs/heads/main/downloads/mini-library-v4.0.0.zip) · [复制通用指令](platforms/universal.txt)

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

也可以解压离线资料馆，用浏览器打开 `mini-library.html`。搜课名、学科或编号，先试一题，再按需展开讲解。点「复制本课，交给 AI 老师」，粘贴到任意支持长文本的对话即可从这一课开始。资料馆本身能离线查阅和做实验，对话由所选的 AI 提供。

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

[知识地图和分科讲练](knowledge/dependencies.md)收录[小学衔接](knowledge/primary.md) 145 项、[初中](knowledge/junior.md) 270 项、[高中](knowledge/senior.md) 231 项。646 个学习点都附有题目和讲解，包含信息科技与信息技术。地图覆盖常用主题，具体范围要对照实际教材。

**知识从哪里来？** [来源记录](curriculum/sources.md)区分课标、教材线索、专业资料和原创练习。已为[圆](knowledge/mathematics/circle.md)和[分数、比、百分数及衔接内容](knowledge/mathematics/bridge.md)制作 12 张各含 24 项的备课卡，核对了对应的课标或原理。其余 634 项有原创讲练，尚待逐项核验。未逐页比对学生手中的教材，原创题未经过任课教师签审。

**先试一课。** 搜「圆的面积」或 `PM8.9`，可以从周长回顾到拼圆推导，再拓展到圆柱。[固定题库](questions/circle.md)有 D1 到 D7 七档。离线资料馆内可打开拼圆与圆柱实验，调节半径、等分数、高度和视角，另有 70 种换数练习。技能包内也能单独打开 [circle.html](visualization/circle.html)。

## 隐私与记录

技能不需要 API 密钥、服务器或本地数据库，不会自动同步学习档案。记录随你所用的平台和对话而定。换平台时只分享必要的下一步。需要手动记录时在私人空间另存[偏好](templates/student.md)、[进度](templates/progress.md)和[错题](templates/mistakes.md)的副本。不要把已填的资料、真实作业照片或课堂历史提交到公开仓库。

## 维护

完整仓库可用 Python 3.10 及以上版本。运行 `python -B -X utf8 tools/lesson.py PM8.9` 查课，或 `python -B -X utf8 tools/lesson.py --html` 将离线资料馆输出到标准输出。运行 `python -B -X utf8 tests/check.py` 检查讲练、图谱、分层题、内部链接、示例卡和发布文件范围。教学行为用[课堂场景](tests/scenarios.md)逐项检验。正常上课不需要 Python。

[MIT 许可证](LICENSE)
