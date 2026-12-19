# Lab Paper Writer

**把技术报告写成一篇有明确研究判断的论文。** 面向机器学习研究者的 Codex Skill。用中文讨论研究动机、检验已有分析，主线确认后写英文论文，并逐句解释写作选择。

[安装与项目准备](#开始使用) · [三条消息从构思到全文](#workflow) · [完整教程](docs/usage.md#workflow)

[改稿手册 · 36 个问题与英文改写](lab-paper-writer/library/references/editing.md) · [下载离线改稿手册](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/paper-editing.html) · [按场景选指令](docs/usage.md#拿到一段初稿怎么改)

[22 篇论文与逐句精读](lab-paper-writer/library/README.md) · [逐篇查看 PDF](lab-paper-writer/library/papers/README.md) · [完整 Skill 与离线精读室](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/lab-paper-writer.zip) · [打包下载 22 篇 PDF](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/group-papers.zip)

[使用教程](docs/usage.md) · [项目模板](project-template/) · [在线查看 Skill](lab-paper-writer/SKILL.md) · [虚构练习](examples/annotation/) · [下载](https://github.com/FqWan24/lab-paper-writer/releases/latest) · [许可与材料说明](lab-paper-writer/library/NOTICE.md)

<a name="workflow"></a>

## 从技术报告到完整论文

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

## 一句话能说清，为什么写了三句？

> We kept the training pairs fixed. We reversed their presentation order. Fusion accuracy fell below that obtained with a random ordering.

这三句只描述一次比较。让读者一眼看到**固定什么、改变什么、与谁比、结果怎样**。

> With the training pairs fixed, reversing their presentation order lowered fusion accuracy below the random-order baseline.

反过来，如果下一句告诉读者“联合准确率提高时，两种模态单独预测的准确率都没提高”，这句就值得保留。删掉它，读者会错过对涨幅最直接的一种解释为何站不住。以上为教学改写，可对读 [BSS 的句子密度](lab-paper-writer/library/references/voice.md#怎样仿写句子的信息密度)和 [TCMax 的主表](lab-paper-writer/library/references/experiments/09.md)。

想看一整段怎样取舍，可以跟着[七句改成三句的练习](docs/usage.md#实战演练--七句怎样改成三句)试一遍。在[改稿手册](lab-paper-writer/library/references/editing.md)里按症状找例子，或把原段附在这条指令后面。

```text
$lab-paper-writer
这段写得太碎。先交一段可替换的英文，再按原句编号说明哪些能合，
哪些该删，哪一句看似多余却必须留。保留参照、条件、时点和反例。
```

| 你遇到的情况 | 手册里的例子 |
|---|---|
| 想把英文写得更紧凑 | [三句合一句](lab-paper-writer/library/references/editing.md#q01) · [六个动作压成三句](lab-paper-writer/library/references/editing.md#q04) · [短句为什么要留](lab-paper-writer/library/references/editing.md#q06) |
| 段落散，转折套在别人的论文上也成立 | [短段合并](lab-paper-writer/library/references/editing.md#q10) · [However 怎么落到后果](lab-paper-writer/library/references/editing.md#q15) · [区分两篇的卖点](lab-paper-writer/library/references/editing.md#q17) |
| 摘要、综述或方法读起来像清单 | [摘要中的发现](lab-paper-writer/library/references/editing.md#q19) · [一句写清代表作](lab-paper-writer/library/references/editing.md#q22) · [两部分方法怎么衔接](lab-paper-writer/library/references/editing.md#q27) |
| 实验只报涨幅，结论经不起追问 | [读数能排除什么](lab-paper-writer/library/references/editing.md#q31) · [消融换了基线](lab-paper-writer/library/references/editing.md#q33) · [可视化能说明什么](lab-paper-writer/library/references/editing.md#q34) |

## 先跟着组里的论文读一遍

从[论文索引](lab-paper-writer/library/README.md)选一篇，点标题读原稿，点同一行的摘要、引言、相关工作、方法或实验读讲义。共 22 篇论文、110 份分章讲义。下载完整包解压后，在浏览器打开 `lab-paper-writer/library/index.html`，可以离线检索、对照图表、练习续写。只想读论文的同学也可以单独下载 PDF 包。

例如，同样是想更早纠正训练偏差，[BSS](lab-paper-writer/library/references/introductions/12.md) 为什么要换样本顺序，[IPRM](lab-paper-writer/library/references/introductions/14.md) 为什么要在同一批样本上重新计算融合结果？读到两篇引言转折处，先各写一句能解释这个选择的话，再对读讲义。也可以让 Skill 带你练。

```text
$lab-paper-writer
请对读 BSS 和 IPRM 的引言。先告诉我两篇的共同目标和各自的观察，
把提出问题的关键句留给我写。等我写完，再逐句讲哪里能把两篇区分开。
```

## 已经想过一个故事，但不确定它对不对？

一个方法让三次实验的平均准确率从 72% 提高到 74%。作者猜测原因是标到了更多尾类样本。逐组核对却发现，提升最多的那组反而少标了两个尾类样本。现在应该把什么写进论文？

这是[示例项目](examples/annotation/)中的虚构材料。这个 Skill 会先看方法和结果，提出能被不同实验区分的解释，再对照作者原来的想法。你可以要求先盲测，也可以直接带着一段稿件来修改。

## 开始使用

**1. 安装一次。** 在 Codex 对话框发送下面这句。已装过同名 Skill 时，先看[更新说明](docs/usage.md)，保留自己的改动。

```text
请使用 $skill-installer 从 https://github.com/FqWan24/lab-paper-writer/tree/main/lab-paper-writer 安装 lab-paper-writer。
```

也可以[下载 Skill 压缩包](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/lab-paper-writer.zip)手动安装。安装位置及识别问题见[详细教程](docs/usage.md)。

**2. 为每篇论文复制一份项目。** [下载空白项目模板](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/paper-project-template.zip)并解压到自己的工作目录。也可以直接复制仓库里的 [project-template](project-template/) 文件夹。不要在公开仓库里填写真实研究内容。

```text
我的论文/
├── 技术报告.md        方法、事实、已完成的实验
├── 实验结果/          主表、原始图、日志及指标口径
├── 方法代码/          代码入口或必要的伪代码
├── 已有分析.md        旧观点与待验证的解释，可以留空
└── README.md          项目内的启动提示
```

**3. 在新项目里打开 Codex。** 复制[第一条消息](#workflow)，先讨论故事线。需要严格盲测、限制联网或逐段改稿时，参见[使用教程](docs/usage.md)。

## 合作的四个阶段

| 阶段 | 希望解决的问题 | 交付 |
|---|---|---|
| ① 选故事 | 哪个发现能解释本稿独有的操作？以前的分析站得住吗？ | 中文判断、反例、证据缺口和动机实验。此处等你确认 |
| ② 写引言 | 为什么选这条路线，为什么一定要改这一步？ | 英文四段引言与逐句说明 |
| ③ 写全稿 | 如何把同一个判断贯穿各节？ | 相关工作、方法、实验、结论，回写题目和摘要 |
| ④ 改稿与练习 | 问题出在研究依据、推理还是表达？ | 定位第一处断点，给出可替换段落和写作依据 |

## 通用指南与虚构练习

| 从哪里开始 | 练习内容 |
|---|---|
| [构思卖点](lab-paper-writer/references/story.md) · [动机实验](lab-paper-writer/references/motivation.md) | 从已有解释再追一层，区分表面提升、被掩盖的代价与真正改变的决定 |
| [Introduction](lab-paper-writer/references/introduction.md) · [Related Work](lab-paper-writer/references/related-work.md) | 同一个虚构案例的四段引言、路线演进与代表作比较 |
| [Method](lab-paper-writer/references/method.md) · [Experiments](lab-paper-writer/references/experiments.md) | 从研究问题引出公式和两个相连的操作，再用有参照的读数回答问题 |
| [Abstract](lab-paper-writer/references/abstract.md) · [句间节奏](lab-paper-writer/references/style.md) · [逐句改稿](lab-paper-writer/references/revision.md) | 练习压缩篇幅、保留发现、限定结论和解释句间关系 |

## 许可与材料范围

原创写作工具、模板与教学说明采用 [MIT 许可](LICENSE)。论文原文、图表和版面截图保留各自的署名与使用条件，详见[材料使用说明](lab-paper-writer/library/NOTICE.md)。[项目示例](examples/annotation/)中的数字为练习编写。实际研究资料请放在自己的项目目录。
