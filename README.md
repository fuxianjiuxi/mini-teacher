# mini 老师

**v4.2.0 · 互动探索版**　中文一对一全科教学技能

[下载 v4.2.0 技能包](downloads/mini-teacher-v4.2.0.zip) · [下载离线资料馆](downloads/mini-library-v4.2.0.zip) · [复制通用指令](platforms/universal.txt)

三个阶段合并发布。本版支持直接讲题、8 种教学方式、课堂成就、互动知识地图和 18 个新实验。上一个公开版本 v4.0.2 的更新名称为「理工科完善版 1.0」。

> **你**　开始上课  
> **mini**　今天想学什么？  
> **你**　我想学一元一次方程。  
> **mini**　三本同价的本子加一支 2 元的笔，一共 14 元。用 x 表示一本的价格，你会怎样列等式？

学生选题，老师跟着回答调整难度。允许跨级，遇到卡点再补基础。可以直接说“开始上课，今天学圆的面积”。只有在你希望老师安排时，才由老师帮你选。

## 三种试学方法

- 发一道题问“这道题怎么做”。没有题面时 mini 只请你补题。想自己想就说“给个提示”，不想玩就说“直接讲”。一次性答疑不自动记分。
- 打开解压后的 `mini-library.html`，点“换个挑战”，或搜 `JM5.4` 试外角侦探。选密码后再打开本课实验，拖动角度比较 55° 与 72°。资料馆可独立试玩 8 个挑战，其他学习点的互动由对话中的老师生成。
- 在“知识地图”选学段和学科，点知识点进入题目。自评仅保留在当前页面，换设备前可复制地图码，下一次粘贴合并。地图码只含知识点编号与自评，和记录实际表现的课后卡分开。成就需要可描述的学习证据，猜中或点过实验不会自动升级。

## 第一次使用

| 使用环境 | 入口 |
| --- | --- |
| Codex | [安装项目技能](platforms/codex.md) |
| Claude | [导入技能 ZIP](platforms/claude.md) |
| DeepSeek | [手机、网页及 Harness](platforms/deepseek.md) |
| ChatGPT | [设置学习项目](platforms/chatgpt.md) |
| 豆包、千问、Kimi、元宝、Gemini 等文字对话 | 将[通用指令](platforms/universal.txt)复制到专用对话或可用的自定义指令里 |

支持 [Agent Skills](https://agentskills.io/specification) 的客户端可使用包含 [SKILL.md](SKILL.md) 的完整技能目录。其他客户端用单文件文字版即可上课。文字版本身没有附带整套地图。普通对话若忘了规则，请重新载入。GitHub 负责分发文件，各平台独立加载，更新时按原方式安装新版。

也可以解压离线资料馆，用浏览器打开 `mini-library.html`。搜课名、学科或编号，先试一题，再按需展开讲解。点「复制题目，交给 AI 老师」，粘贴到任意支持长文本的对话即可从这一课开始。资料馆本身能离线查阅和做实验，对话由所选的 AI 提供。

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

**知识从哪里来？** [来源记录](curriculum/sources.md)区分课标、教材线索、专业资料和原创练习。已为[圆](knowledge/mathematics/circle.md)和[分数、比、百分数及衔接内容](knowledge/mathematics/bridge.md)制作 12 张各含 24 项的备课卡，核对了对应的课标或原理。其余 634 项保留“待核验”标记。4.0.2 对其中 347 项理工科讲练做了 AI 审查，修订 49 项。本版对这 347 项再次逐条检查，补齐 148 项追问核对，另有 10 项补足条件或澄清表达。9 条配套数学简题也补了核对。文科 287 项留待后续检查。未逐页比对学生手中的教材，原创题未经过任课教师签审。

**先试一课。** 搜「圆的面积」或 `PM8.9`，可以从周长回顾到拼圆推导，再拓展到圆柱。[固定题库](questions/circle.md)有 D1 到 D7 七档。离线资料馆内可打开拼圆与圆柱实验，调节半径、等分数、高度和视角，另有 70 种换数练习。技能包内也能单独打开 [circle.html](visualization/circle.html)。

## 动手实验室

技能包沿用 [visualization/circle.html](visualization/circle.html) 入口，离线资料馆也内嵌完整实验。选实验、做预测、改条件，点「记下本次读数」再改一个变量作比较。读数只在当前实验中保留。纯文字平台可以让 mini 给同一个模型的对照数据。

| 学科 | 新增互动内容 |
| --- | --- |
| 数学 | 分饼、三角形内外角、方程天平、一次函数、搭积木、抛硬币 |
| 物理 | 反射、折射、杠杆与动滑轮、串并联、浮沉、平抛 |
| 化学 | 原子结构、水分子模型、方程式配平 |
| 生物 | 光合与呼吸、血液循环、食物网 |

## 隐私与记录

技能不需要 API 密钥、服务器或本地数据库，不会自动同步学习档案。记录随你所用的平台和对话而定。换平台时只分享必要的下一步。需要手动记录时在私人空间另存[偏好](templates/student.md)、[进度](templates/progress.md)和[错题](templates/mistakes.md)的副本。不要把已填的资料、真实作业照片或课堂历史提交到公开仓库。

## 维护

完整仓库可用 Python 3.10 及以上版本。运行 `python -B -X utf8 tools/lesson.py PM8.9` 查课，或 `python -B -X utf8 tools/lesson.py --html` 将离线资料馆输出到标准输出。运行 `python -B -X utf8 tests/check.py` 检查讲练、图谱、分层题、内部链接、示例卡和发布文件范围。教学行为用[课堂场景](tests/scenarios.md)逐项检验。正常上课不需要 Python。

[MIT 许可证](LICENSE)
