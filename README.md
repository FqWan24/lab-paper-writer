# Lab Paper Writer

**把技术报告写成一篇有明确研究判断的论文。** 面向机器学习研究者的 Codex Skill。用中文讨论研究动机、检验已有分析，主线确认后写英文论文，并逐句解释写作选择。

[22 篇论文与逐句精读](lab-paper-writer/library/README.md) · [逐篇查看 PDF](lab-paper-writer/library/papers/README.md) · [完整 Skill 与离线精读室](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/lab-paper-writer.zip) · [打包下载 22 篇 PDF](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/group-papers.zip)

[使用教程](docs/usage.md) · [项目模板](project-template/) · [在线查看 Skill](lab-paper-writer/SKILL.md) · [虚构练习](examples/annotation/) · [下载](https://github.com/FqWan24/lab-paper-writer/releases/latest) · [许可与材料说明](lab-paper-writer/library/NOTICE.md)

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

**3. 在新项目里打开 Codex，发送第一条消息。**

```text
$lab-paper-writer
先读技术报告、方法代码和实验结果，独立构思后再检查已有分析。
旧分析可能有误，请保留有依据的部分，也可以推翻原来的故事。
推荐最有价值的发现，给出最强的替代解释和一项能区分它们的动机实验。
先用中文讨论四段引言如何衔接，等我确认后再写论文。
```

如果只有技术报告，直接提供报告即可。需要严格盲测、限制联网、整稿写作或逐段改稿时，参见[可直接复制的分阶段指令](docs/usage.md)。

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
