# 使用教程

[返回仓库首页](../README.md) · [模板](../project-template/) · [虚构示例](../examples/annotation/) · [22 篇论文与讲义](../lab-paper-writer/library/README.md) · [阅读完整 Skill](../lab-paper-writer/SKILL.md)

[三条消息从构思到全文](#workflow) · [按症状改稿](#拿到一段初稿怎么改) · [36 个常见问题与英文改写](../lab-paper-writer/library/references/editing.md) · [离线查找并复制提问](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/paper-editing.html)

## 1　安装和检查

在 Codex 中可以通过对话安装。安装目标是仓库内部含 `SKILL.md` 的 `lab-paper-writer/` 文件夹。复制整个仓库到技能目录会多出一层。

```text
请使用 $skill-installer 从 https://github.com/FqWan24/lab-paper-writer/tree/main/lab-paper-writer 安装 lab-paper-writer。
```

手动安装时，下载 [Skill 包](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/lab-paper-writer.zip)，解压并把内层 `lab-paper-writer` 文件夹放在个人技能目录。确认目录如下。

```text
~/.agents/skills/lab-paper-writer/
├── SKILL.md
├── agents/openai.yaml
├── references/
└── library/
    ├── index.html
    ├── guide.md
    ├── papers/
    ├── references/
    └── assets/
```

Windows 上 `~` 表示你的用户主目录，通常对应 `%USERPROFILE%`。也可以把目录放进单个项目的 `.agents/skills/`。已有同名版本时先查看内容和位置，尤其要保留个人扩充过的版本。两份同名 Skill 可能会同时出现在选择器中。

打开项目并在输入框键入 `$`，选择 `lab-paper-writer`。若未出现，核对目录层级、名称和文件是否齐全，然后重新启动 Codex。安装路径和调用方式可查 [Codex 官方技能指南](https://learn.chatgpt.com/docs/build-skills)。

**已有旧版时**，先备份原有的 `lab-paper-writer` 文件夹到技能目录外，再把完整新版放在原位置。核对自己的增补内容后按需迁移。看到 `library/index.html` 和 `library/papers/` 后，打开新对话调用 Skill。

### 不安装也能读论文

在线打开[逐篇索引](../lab-paper-writer/library/README.md)，在同一行切换原文和五部分讲义。离线使用时解压完整 Skill 包，保留目录结构，在浏览器打开 `lab-paper-writer/library/index.html`。从标题、方法名或写作问题搜索，按领域筛选，选择某一部分精读。只需要原文时可[单独下载 22 篇 PDF](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/group-papers.zip)。

安装后，正常写作会按任务选读讲义，无需再提供组里的 PDF。要练习某个环节，可以直接指定论文和章节。

```text
$lab-paper-writer
请对读 GR-LoRA 和 IntS² 的方法部分。分别指出第一步留下了什么问题，
哪一句把这个问题交给下一步，公式前后的句子又各自解决了什么疑问。
最后给我一道改写练习，等我交答案再点评。
```

## 2　复制一份空白项目

**最省事的方式**是下载[项目模板](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/paper-project-template.zip)，解压后将文件夹改为自己的论文名。使用已有项目时，只拷贝需要的空白文件，避免覆盖同名材料。

如果你使用 Git 和 Python 3.9 或更高版本，也可以在终端中执行以下命令。若已经克隆仓库，从仓库根目录执行最后一行。

```bash
git clone https://github.com/FqWan24/lab-paper-writer.git
cd lab-paper-writer
python tools/new_project.py ../my-paper
```

部分系统的 Python 命令为 `python3` 或 `py`。工具只复制五份模板文件，不联网，不安装 Skill，不移动研究数据。目标路径已经存在时会退出，不会覆盖内容。项目默认示例放在仓库外，之后在 `my-paper` 中工作。

| 材料 | 最少提供什么 | 先不要混入什么 |
|---|---|---|
| [技术报告.md](../project-template/技术报告.md) | 任务、基线、方法究竟改了哪一步、训练和推断可见信息 | 尚未验证的原因、投稿用修辞 |
| [实验结果/](../project-template/实验结果/) | 表头、配置、单位、基线、原始读数和例外 | 未完成实验的预期数字 |
| [方法代码/](../project-template/方法代码/) | 入口、版本、关键函数或伪代码 | 私钥、令牌、整套权重或无关数据 |
| [已有分析.md](../project-template/已有分析.md) | 原先最认可的故事、什么会推翻它、旧稿位置 | 当前已经确认的写作指令，建议在对话中明确 |

材料不需要齐全。如果报告中已经夹杂分析，照常提供，助手会把观察与解释分开。严格盲测需要另给仅含获准信息的材料。涉及未公开研究时，使用符合所在机构要求的环境并限定访问范围。模板与示例本身不包含上传工具。

<a name="workflow"></a>

## 3　从技术报告到完整论文

**在同一个项目对话里，按进度分别发送。第一次只复制第一条。** 讨论可以持续多轮，后两条留到确实想推进时再发。只有技术报告也可以开始。

### 第一条　先讨论故事线

```text
$lab-paper-writer

请阅读当前项目的技术报告、方法、实验结果以及已有分析。

之前的研究动机、问题定义、insight 和故事线都不一定正确，
请将其视为待验证的假设，不要受到已有分析的限制。

先独立理解方法和实验，充分调研领域已有工作，
主动发散、挖掘更深层的 insight，设计动机实验，
然后批判性地审视我之前的分析。

允许推翻原有故事线，重新定义研究问题和核心贡献。
最后推荐你认为最有说服力的故事线，并解释为什么。

目前只进行第一阶段，先和我讨论，不要开始写论文。
```

先看方法与实测结果，查领域原作、比较不同解释并设计动机实验，再对照已有分析。第一阶段用中文说明推荐哪条主线、它比其他解释多解释了什么、哪些旧判断需要改，以及什么结果会让推荐失效。此时只讨论。

### 第二条　认可主线后写引言

如果还有多个候选，把“这个故事线”换成选中的编号或一句明确的研究判断。

```text
我认可这个故事线。现在进入第二阶段，
按照组内论文的写作逻辑和风格写 Introduction，
并逐句解释为什么这样写。
```

先读四段连续的英文引言，再看逐句中文讲解。重点核对第二段如何引出第三段的反常发现，第四段的方法为什么能回应它。需要修改引言时直接继续讨论。

### 第三条　沿用主线完成全文

```text
按照已经确定的研究主线，继续完成整篇论文。
```

沿用已定引言和术语，完成相关工作、方法、实验和结论，回写题目与摘要，并通读全文。缺失的结果和待核引文另列在稿外。

**换了对话时**，重新调用 `$lab-paper-writer`，附上已确认的主线、已有引言或相应文件路径，再发送所需阶段的指令。旧分析里没有确认过的观点仍可推翻。

第一条适合允许查阅公开文献、希望重新评估旧判断的项目。检索时用公开任务和技术术语，保留项目内部名称、未发表结果与原始文件在本地。旧分析单独存放时，等独立构思和动机实验设计完成再读。若报告中已混有解释，先分开实测与推断。需要完全隔离旧观点时，用下面的严格盲测指令。

### 其他启动方式

### 只有技术报告

```text
$lab-paper-writer
请从这份报告的实际操作和结果独立构思。允许用公开任务词查原论文，
不要对外提交报告内容、内部方法名或实验读数。
找一项最值得写的判断和最强的竞争解释，告诉我哪组证据能区分它们。
先讨论主线，不写论文正文。
```

### 严格盲测

在新目录只放脱敏后的报告和结果，先移除能泄露答案的标题、文件名、图注、代码注释和自我评价。使用新对话，按实际相对路径修改清单。

```text
$lab-paper-writer
严格盲测，只允许读取 技术报告.md 和 实验结果/results.csv。
不联网，不读旧稿、已有分析、答案、内置精读库或其他文件，不全局搜索。
提交一份独立的中文判断、备选解释和拟议动机实验后停止。
```

第一轮完成后再加入旧文件，并发送下句。

```text
现在允许读取已有分析.md。请对照刚才独立形成的判断，
找出双方最强的论据和反例。明确哪一句要改，理由是什么。
暂时不要生成英文稿。
```

如果完全禁止外查，在请求里写明“不联网，仅使用本次提供的材料”。此时新意和前人覆盖程度仍有待核实。

## 4　第一阶段怎么判断值不值得继续

先要求自己能回答三个问题。哪个判断最反直觉？它是否足以解释为什么要做这个具体操作？哪一组可获得的结果会让自己改主意？

例如[虚构练习](../examples/annotation/)中，作者只看一个划分便认为新选样方法增加了尾类标注。先核对三组读数，再决定是保留解释、收窄范围，还是追问同一批样本的冗余。拟议实验只代表下一步要测什么。

若现有分析还没有让你信服，可以直接继续追问。

```text
假设审稿人已经知道这个现象，还用过最接近的解决办法。
我们新增了哪个判断？把能互换方法名的句子删掉。
给我一个不依赖本方法跑分的动机实验，说明哪些结果会推翻你的推荐。
```

## 5　确认后怎样细化要求

通常直接发送上面的[第二条或第三条](#workflow)就够了。需要指定篇幅、写作重点或工程时，可以改用下面的指令。

**写 Introduction**

```text
我确认主线是“在这里写入你认可的判断”。保留我们讨论中的适用条件和例外。
先写四段英文 Introduction。第三段先亮出发现，用已有证据解释，再落到必要条件。
正文后按实际句序用中文讲解，尤其说明为什么从第二段转到第三段。
```

**写全文**

```text
引言已确认，请沿用当前术语和比较对象，按现有 LaTeX 工程完成全文。
相关工作展开技术路线，方法归纳为两个相连的部分，实验解释引言提出的判断。
最后回写题目和摘要。缺失的实验或来源只在稿外说明，别补造数据和引用。
```

**只改一段或练写作**

```text
$lab-paper-writer
只修改我贴出的这一段。定位第一处读者接不下去的地方，
判断原因在证据、逻辑还是表达。先给可替换的连续英文，
再逐句讲明改了哪个词、保留了什么条件、下一句为什么能接住。
```

只要英文时补一句“只交成稿，必要的待核事实另列”。想自己练习时补一句“先遮住关键句，给我前后文和证据，等我试写”。

### 拿到一段初稿怎么改

**只觉得读不顺**，先让 Skill 定位。**已经知道具体问题**，打开[手册](../lab-paper-writer/library/references/editing.md)，按下表挑一条，直接复制“这样问”。完整包解压后，在 `lab-paper-writer/library/index.html` 点“改稿手册”，也可以单独下载 `paper-editing.html`，用浏览器打开。离线页面只负责查例子与复制指令。把稿件贴在自己的 Codex 对话里。

| 遇到的问题 | 先看 | 随原稿给什么 |
|---|---|---|
| 句子又碎又长，想合句但怕丢信息 | [01–06 句子与信息密度](../lab-paper-writer/library/references/editing.md#q01) | 要改的原段，必要时加一句段落目标 |
| 连接词很多却读不顺，段落像提纲 | [07–12 衔接与段落](../lab-paper-writer/library/references/editing.md#q07) | 上一段末句、本段、下一段开头 |
| 第二段没串起路线，第三段没有发现 | [13–18 选题与引言](../lab-paper-writer/library/references/editing.md#q13) | 领域目标、近邻方法、关键对照及条件 |
| 摘要超字数，综述变成方法名清单 | [19–24 摘要与相关工作](../lab-paper-writer/library/references/editing.md#q19) | 摘要字数限制，或引言第二段和原作出处 |
| 方法堆模块，公式与符号讲不清 | [25–30 方法与公式](../lab-paper-writer/library/references/editing.md#q25) | 前文的问题、当前公式、前后定义和关键伪代码 |
| 主表只报涨点，消融与可视化过度解读 | [31–36 实验与证据](../lab-paper-writer/library/references/editing.md#q31) | 表头、对照行、评价单位、重复次数和图注 |

**想看作者如何取舍**，直接给一段原稿，不必先给整篇论文。

```text
$lab-paper-writer
这段原稿有些句子本来可以一句讲完。只改本段，先给能直接替换的英文。
附一份原句到新句的对应，指出合、删、分、留、移、补的理由。
逐项检查原稿的比较对象、条件、范围、方向、先后顺序和引文。
如果有句子需要补证据，先把能写的部分改好，待核项单列。
```

**想先自己学会改**，换一种用法。

```text
$lab-paper-writer
请从这段里挑两处，一处值得合成一句，一处有理由保留句界。
若找不到两种情况就只挑真实存在的。先给我上下文，暂时别给答案。
等我试写后，用证据说明我改掉了哪些冗余，又漏掉了什么。
```

### 实战演练 · 七句怎样改成三句

**已知条件**　两种打分规则共用同一个冻结分类器，同一测试集，各自保留 80% 的预测。未做显著性检验。这是虚构练习。

**学生原稿**

> We used the same evaluation set. We fixed coverage at 80%. The baseline error rate among retained predictions was 8%. Our scoring rule reduced this error rate to 6%. This is an effective method. The accuracy on the full set remained unchanged. The improvement therefore demonstrates that our classifier became more accurate.

**可替换段落**

> On the same evaluation set, both scoring rules retained 80% of the predictions from a single frozen classifier. Among the retained predictions, the error rate fell from 8% under the baseline rule to 6% under ours. Accuracy on the full evaluation set remained unchanged.

| 原稿 | 决定 | 读者从这里知道了什么 |
|---|---|---|
| 第 1、2 句 | 合成第 1 句，补入已知的冻结条件 | 同一批预测、相同保留比例。两种规则选中的具体样本可以不同。 |
| 第 3、4 句 | 合成第 2 句 | 在各自保留的预测中，错误率相差 2 个百分点，参照与方向完整。 |
| 第 5 句 | 删除 | “方法有效”只重复评价。 |
| 第 6 句 | 独立保留为第 3 句 | 分母切换成全测试集。这句防止把筛选收益误读成整体分类能力提高。 |
| 第 7 句 | 撤回结论 | 与全测试集准确率不变直接矛盾。给它加上 may 也修不好。 |

**下一次自己试**　如果把 80% 改成两条规则分别保留 80% 和 60%，还能沿用第一句吗？先写出自己的答案，再看下方说明。

<details>
<summary>展开核对</summary>

第一句要分别报出覆盖率，第二句不能把差异全归给打分规则。保留更少的预测本身就可能降低错误率。公平比较需要同一覆盖率下的读数。在拿到之前，只报告各自条件和观察值。

</details>

**第一次改坏了怎么办？** 在原对话里指出具体偏差。比如“原第 4 句说的是相对各自独训的降幅，你改成了两组的绝对差。恢复各自参照，再查摘要与图注是否有同样问题。”更多追问见[手册开头](../lab-paper-writer/library/references/editing.md#自己验收改稿)。如果只想检查措辞，明确写“保持研究判断不变，逻辑或证据问题请在稿外指出”。

## 6　换对话或有新实验怎么办

另存一份本地工作记录，写上已确认的核心判断、对应证据、未解决的替代解释和允许继续的阶段。新对话中明确指出使用哪一版。旧对话整理的草稿不会自动代表这次选择。

```text
$lab-paper-writer
上次确认的主线见我附上的工作记录。新增结果在本次提供的表格中。
先检查新结果是否改变原判断和适用范围。若冲突，先解释冲突，
等我决定是否改主线。否则继续实验部分。
```

## 7　把生成的论文留在自己的项目里

仓库公开提供写作工具、空白模板和[组内论文精读库](../lab-paper-writer/library/README.md)，材料的使用范围见[许可说明](../lab-paper-writer/library/NOTICE.md)。把真实结果、代码、引用库和稿件放在自己的工作目录。分享教学问题时，用虚构数字和匿名文件复现。向 GitHub 提交改进前检查待提交的文件与完整差异，避免把真实材料带入公开历史。
