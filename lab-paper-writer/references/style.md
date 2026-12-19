# 英文写作的尺度与节奏

[回到流程](../SKILL.md) · [逐句改稿](revision.md) · [什么时候合句、分句或补句](../library/references/editing.md)

保持任务范围和句间逻辑，比复用某个句型更重要。下面的统计来自构建这套写作方法时对 22 篇英文稿件的内部整理，只用于描述写作样本。可以从[逐篇索引](../library/README.md)回到原稿与讲义，结合[逐篇语言统计](../library/references/voice.md)对照阅读。

| 整理时看到的现象 | 把它用在新稿上 |
|---|---|
| 英文摘要剔除代码说明后，篇幅中位数约 168 词，每篇论述句中位数 8 句。单个论述句中位数 21 词。 | 先保证发现清楚。压缩优先合并已有做法和适用条件、依据和动作。篇幅遵从投稿要求。 |
| 22 篇中有 14 篇摘要用 However。 | 核心关系可以借转折、让步、相反趋势或直接比较表达。不要为出现一个固定词而制造局限。 |
| 相关工作 60 段中，51 段先定位、概括或分类。代表作介绍句去引文后长度中位数约 19 词。 | 在第一句给出共同问题。每个代表作挑一项信号和一项动作，让相邻方法形成可读的差别。 |

这些数字不构成论文质量的判断标准。四段引言、方法的两个主要部分和一个实验问题一个段落，都是便于保持论证连贯的写作偏好。需要适配论文类型与模板时保留功能关系。

## 从任务到证据，用词一层层具体

**背景**写任务成功需要什么能力。**问题**写已有做法在哪个条件下做错了哪一步。**发现**要分清过去被混同的两种情况。**方法**写改变了什么判断。**实验**再精确到数据、设置、数字和对手。一个上位词要是取消了问题成立的前提，就不能继续概括。

以下是虚构的标签获取练习，展示相邻句如何接住同一个对象。

> In pool-based active learning, a model must choose which examples to label under a fixed annotation budget. Ranking examples by uncertainty allocates the budget to predictions the model finds difficult. However, many of these predictions concern nearly identical inputs, leaving other uncertain regions of the pool unrepresented.

1. *under a fixed annotation budget* 提出有限资源，下一句可以直接使用 the budget。尚不必列具体分类应用。
2. *Ranking* 指出决策，*by uncertainty* 给出依据。难样本优先有道理，读者才会关心它在哪种条件下不够。
3. *these predictions* 接住上句的难例，后半句从单个样本转到整个集合的覆盖代价。要把这句写进真实论文，先在数据中确认重复和覆盖。若仅看到覆盖变化，就不声称模型一定学得更好。

## 把一句空泛评价改成一个可以比较的判断

| 原句的问题 | 英文改写练习 | 写作选择 |
|---|---|---|
| “Existing methods ignore important information.” 没指明哪个选择遗漏什么。 | A ranking based on individual uncertainty assigns the same priority to two equally uncertain examples even when one duplicates an earlier selection. | 主语限定到具体排序规则，even when 写出相同分数掩盖的区别。 |
| “We use clustering to improve performance.” 从工具直接跳到效果。 | We group similar inputs and retain the most uncertain candidate in each group before allocating the remaining budget. | 把聚类放回避免重复选样的决定，说明先选什么、后分配什么。 |
| “The proposed method performs consistently better.” 只有均值领先。 | Mean accuracy improved across the three splits, although the baseline remained stronger on one split. | 保留平均口径和例外，避免读者误以为每一项都赢。 |

## 让段落保持完整

用同一个名词追踪问题，靠动词推进。连续几句若只是重复模型可靠、准确或鲁棒，把它们换成一次有条件的比较。两项操作都服务于同一个判断时，保留在同段并说明依赖。上一句提出约束，下一句解释为什么它要求某个动作，读者才不会在公式前丢失思路。

交稿前做一次替换检查。若把“选择下一批标注样本”换成“选择要拒答的预测”后整段都成立，至少缺了每个选择对其他样本产生的影响。回到本稿实际的资源、参照和时点，找出决定性区别。
