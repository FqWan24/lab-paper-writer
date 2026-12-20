# Lab Paper Writer

在 Codex 里用 `$lab-paper-writer` 从技术报告写英文论文，或直接修改现有稿件。用中文讨论研究主线，确认后再写正文。

[安装和排错](docs/usage.md#install) · [已有初稿，重构新版](#rebuild) · [从报告写新稿](#workflow) · [只改一句](#edit) · [一轮改一句](docs/usage.md#one-by-one) · [下载 Skill](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/lab-paper-writer.zip) · [空白项目模板](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/paper-project-template.zip)

**一次安装就包含[组内 22 篇论文原稿](lab-paper-writer/references/originals/README.md)、五个章节的原文索引和方法、实验的原版页面。** 只需提供你自己的项目材料。写稿时，Skill 会按当前研究问题和章节选两篇对读，检查前后句如何推进、每句提供了什么信息、实验是否支持前文的判断。改一句时只改指定范围。

安装包约 110 MB，包含全部论文。已有旧版请按[更新步骤](docs/usage.md#upgrade)换成最新版本。

## 安装一次

在 **Codex 对话框** 发送下面这条消息。

```text
请用 $skill-installer 从 https://github.com/FqWan24/lab-paper-writer/tree/main/lab-paper-writer 安装 lab-paper-writer，供我的所有项目使用。安装后告诉我 SKILL.md 的实际路径。
```

安装后打开自己的论文项目，新建对话，输入 `$` 并选择 `lab-paper-writer`。如果找不到，重启 Codex 再试。需要手动安装、更新旧版或确认安装路径，见[详细步骤](docs/usage.md#install)和 [Codex 官方说明](https://developers.openai.com/codex/skills/)。

| 你手头的材料 | 下一步 |
|---|---|
| 只有技术报告，或已有方法和实验 | 在 Codex 打开报告所在的文件夹，直接发[从技术报告写到全文](#workflow)中的第一条。也可以[下载空白模板](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/paper-project-template.zip)，解压后填入自己的材料。 |
| 已有初稿，准备重选卖点、重写整篇 | [从归档旧稿开始](#rebuild) · [完整指令与目录说明](rebuild-template/README.md) · [下载初稿重构模板](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/paper-rebuild-template.zip) |
| 已有初稿，只改句子或处理导师批注 | 直接[指定句子](#edit)或[逐句处理一段](docs/usage.md#one-by-one)，无需重新构思。 |
| 上次已经定好主线 | 在原对话发第二条或第三条。新对话请附上已确认主线、当前稿件和本次要改的范围。 |

把稿件留在自己的项目目录。只写文件名时，请确保已在 Codex 打开对应的项目。

<a name="rebuild"></a>

## 已有初稿，保留 V1 后重新构思

**在 Codex 打开原论文项目，先只发下面这一条。** 无需先建目录。也可以把[重构模板](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/paper-rebuild-template.zip)中的 `论文重构/` 放在原项目下，已有同名目录请保留。

```text
$lab-paper-writer

请把当前论文初稿整理为 V1，准备在“论文重构/”里重新构思 V2。
本轮只整理，保留所有原文件，不移动、不覆盖、不删除、不上传。

1. 识别主稿，把稿件、参考文献、图表、样式和必要依赖按原层级复制到
   “论文重构/旧版存档/V1/”。排除重构目录自身。核对副本，记录入口和缺失项。
2. 在“论文重构/”内填写“技术报告.md”，只写任务、基线、方法、符号、
   训练与推断、实验条件、指标、读数和出处。保留反例的原始读数与数值冲突，
   区分稿件报告值、原始记录和未做实验。缺材料就标待核，不猜测。
3. 在“方法代码/README.md”和“实验结果/README.md”写事实清单和来源。
   将旧标题、动机、问题定义、insight、贡献和批注单独存入“已有分析.md”。
   检查三份事实材料，即使旧观点被结果反驳，也不要在其中复述旧观点。
   旧结论和读数哪里矛盾，只写入“已有分析.md”。
4. 预留“研究主线.md”，标为待讨论，并创建“新稿/”。
   缺目录就创建，已有模板只填空白。已有存档和已填写内容不要覆盖。

最后报告文件位置、冲突和缺失项。不要选故事线，不要写论文。
```

整理后在原项目**另开新对话**，先发[② 只看事实](rebuild-template/README.md#independent)，等模型独立提出主线后，再发[③ 对照旧稿](rebuild-template/README.md#compare)。确认主线后按照[④ 写新版引言](rebuild-template/README.md#intro)和[⑤ 完成全文](rebuild-template/README.md#full)继续。只改已写好的句子可直接使用[⑥ 逐句修改](rebuild-template/README.md#edit)。

<a name="workflow"></a>

## 从技术报告写到全文

**在同一个项目对话里依次发送。先发第一条，确认方向后再发第二条。** 只有技术报告也可以开始。讨论可以持续多轮。

### 1　先讨论故事线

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

这一轮先讨论最值得写的主线。即使前人已经实现了原先的目标，什么问题仍然存在？读者最先会想到的简单办法够不够？Skill 会说明哪项证据能回答这两个问题，比较最强备选，交代四段引言怎样接起来。如果关键突破就在一个具体操作，也会说明它第一次满足了哪项约束。旧分析有充分依据时会保留。

### 2　主线确定后写引言

```text
我认可这个故事线。现在进入第二阶段，
按照组内论文的写作逻辑和风格写 Introduction。
先只给我四段连续的英文正文。
```

有多条候选时，把“这个故事线”换成选中的编号或一句明确的判断。可以直接指定哪一句要改，等引言满意后再继续。

### 3　沿用主线完成全文

```text
按照已经确定的研究主线，继续完成整篇论文。
```

如有投稿模板，在同条消息中附上 LaTeX 入口、参考文献库和篇幅要求。注明是直接修改工程，还是先在对话里看稿。核对摘要、引言、方法、实验和结论中的术语、数字与引用。未完成的实验不会当作结果填入。

<a name="edit"></a>

## 已有论文，直接改句子

**只改一句。** 把位置换成自己的文件、段号或原句开头，也可以直接把原句连同上下文贴在指令后。

```text
$lab-paper-writer
只改 Introduction 第 3 段中以 “However,” 开头的那一句。
参考前后各一句，写清哪类方法在什么条件下出了什么问题，直接后果是什么。
只给一句可替换的英文。保留引用和限定条件，不动其他句子，先不改文件。
```

**一轮只改一句。** 适合逐条消化导师批注。

```text
$lab-paper-writer
逐句修改下面这段。先按原稿标为 S1、S2、S3……，编号只显示在对话里。
每轮只处理一句，从 S1 开始，给我原句、建议改句和一句简短理由，然后停下。
我说“采用，下一句”再继续。后续沿用原编号，不改已经确认的句子。
需要合句时先告诉我涉及哪些编号。先不改文件。
【在这里粘贴原段，或写文件路径、章节和段落位置】
```

| 你想怎么处理 | 在同一对话里回复 |
|---|---|
| 接受并往下改 | 采用，下一句。 |
| 暂时不满意 | 重改当前句。只压缩重复信息，保留原有比较对象和条件。 |
| 不改这句 | 保留原句，下一句。 |
| 三句其实讲的是同一次比较 | 把 S2–S4 合成一句，保留固定条件、改动、基线和结果。先给我看。 |
| 想撤回已选的版本 | 恢复 S2 原句，其余已采用修改不动。 |
| 结束并看完整段落 | 整合本段，只用已采用的修改，其余保留原文。 |

完整操作见[使用教程](docs/usage.md)。其中有引言、相关工作、公式、实验和摘要的针对性指令，以及[如何只写回指定句子](docs/usage.md#apply)。已有同名版本时先看[升级步骤](docs/usage.md#upgrade)。

## 许可

本仓库原创的 Skill、教程和项目模板采用 [MIT 许可](LICENSE)。论文 PDF、原文摘录和图表保留原有权利声明，详见[论文版本与使用范围](lab-paper-writer/references/originals/NOTICE.md)。
