# Abstract · 怎样让读者用一句话记住这篇论文

[22 篇原文、删句试读与续写](../assets/abstracts.html) · [引言逐句指南](intro-guide.md) · [主实验与证据](experiment-guide.md) · [完整稿件](manuscript.md) · [回到协作流程](../guide.md)

**先拿掉方法名、模块表和最好成绩。读者能否说出一个原先没分清的关系，以及这个关系要求改变的决定？** 先把这两件事说清，再选哪些背景、操作与结果值得占一行。一个研究已有若干成果时，只让最能贯通任务、发现和主实验的一项统领摘要。

收到技术报告、主线尚未确定时，在中文讨论中检验这句话，先不代写摘要。主线已定或明确单独改摘要时，读本指南及两份讲义。一篇看相近困难如何提出，另一篇看不同稿件如何压缩同类推理。全文写完后回查引言、方法和主表再定稿。指定范围与盲测优先，避免读取泄题讲义。

## 先选能让同行改变判断的那句话

在稿外分别试写“最反常的比较”“解释比较的理由”“换了一个什么决定”。再用事实筛一次。若第一句已经是同行常识，继续找第二句。若解释还不确定，直接写成立的比较，并让第三句说明为何要据此行动。若真正的新意在对已有技术的重新使用，写出旧操作在新任务中保住了哪种原本会失去的信息。

| 看到的报告内容 | 只说到这里仍不够 | 哪一个关系最值得留下 | 它迫使方法做什么 |
|---|---|---|---|
| [BSS 第 3 句](../assets/abstracts.html#12/3~compare) 有评分和调度 | 样本顺序影响训练 | 在引言的顺序对照中，先学平衡样本与先学失衡样本带来相反变化 | 估计每个样本的平衡程度，安排它何时出现 |
| [IPRM 第 4 句](../assets/abstracts.html#14/4~compare) 多做一次前向 | 模态权重要动态变化 | 从融合结果估计强弱时，产生这次结果的权重已经用过 | 将估计与学习分开，在更新前重算同一批 |
| [ANGA 第 3 句](../assets/abstracts.html#04/3~compare) 有检索和校正 | 缺失输入导致学习困难 | 高缺失率下，离各自独训表现更远的是完整样本 | 在补全之后，仍要校正两组样本的更新方向 |
| [GR-LoRA 第 3 句](../assets/abstracts.html#11/3~compare) 有投影与额外参数 | 旧知识与新学习冲突 | 投影为保护旧任务舍弃的分量，对新类别仍有用 | 保留共享更新约束，另行利用被舍分量 |
| [PAF 第 3 句](../assets/abstracts.html#05/3~compare) 有两阶段训练 | 扰动能帮助筛选 | 保持语义时，置信度变化小的样本仍会出现表示变化 | 比较表示稳定性，再决定哪些未标注样本参与学习 |

**一个直接的检验。** 把 BSS 和 IPRM 的方法名互换。若卖点仍是 *We dynamically rebalance multimodal learning throughout training.*，读者不知道为何一篇要重排训练数据，另一篇要重算融合结果。分别保留 *which examples enter training first* 和 *whether the estimate affects the current update*，方法便有了各自的来由。若对照尚未分离样本次序和曝光次数，写具体比较，勿把顺序宣称为唯一原因。

## 背景写到通用任务，哪些词还得保留

**先按问题定义来命名研究。** 技术报告按数据集、应用或代码目录组织，论文按希望实现的共同能力组织。先问去掉这个名词后，训练能看到的信息、评价目标或观察成立的条件有没有改变。三者都没变化，就把它挪到需要举证或复现的地方。再问换一个符合这些条件的数据集，开头是否仍讲同一个问题。

| 报告怎么写 | 适合的英文开头或承接 | 保留与后移 |
|---|---|---|
| 动作、情感等分类，分别列音频和视频分支 | Multimodal classification relies on complementary information from different modalities. | 归到多模态分类。若关键是某一侧长期占主导，接 *Joint training, however, often favors the more predictive modality.* |
| 某个视频分类器比音频分类器差 | Matching learning progress across modalities leaves a gap in classification accuracy. | 有对照支持时放发现句。保留过程和能力的区别，删应用、模态名称和分类头配置。见 [AUG](abstracts/19.md)。 |
| 某系统中完整图文和检索补全文本混训 | Learning with missing modalities often involves training on both complete and reconstructed examples. | 缺失及两组共训是判断前提。具体缺哪种输入和检索实现往后放。见 [ANGA](abstracts/04.md)。 |
| 某一类识别器在具体部署环境遇到新类 | Out-of-distribution detection aims to reject inputs outside the training distribution. | 只有任务确为检测时这样概括。若还要利用混有未知类的无标签数据学习，保留开放集半监督学习。见 [PSKD](abstracts/10.md) 和 [MDCEE](abstracts/18.md)。 |
| 物种逐批到达，要保留旧类识别能力 | Class-incremental learning requires learning new classes while retaining knowledge of earlier ones. | 物种是实例，逐批新增类别决定学习约束。见 [IntS²](abstracts/16.md)。 |
| 一张图片中同时出现多个目标 | In multi-label classification, the number of correct labels varies across inputs. | 多标签描述正确答案的结构，多模态描述信息来源。不能为了概括而把前一个词换成后一个。见 [BEM](abstracts/02.md)。 |
| 图找文、文找图，评价相似性排序 | Cross-modal retrieval ranks candidates in one modality by their relevance to a query in another. | 两个检索方向可以合写。改成分类会丢失邻近关系和排序目标。见 [图文检索](abstracts/20.md)。 |

**同一事实在全文怎样换说法。** 标题和引言第一段用任务名与能力。引言第二段和综述写共同做法。发现句写谁在什么条件下受到什么影响。方法解释该关系后再落到参数、分支与公式。实验用实际模态、数据和评测对象复核发现。比如 *the strongest individual modality* 是判断融合有没有收益的参照，可以留在摘要。*the audio branch of a two-stream action classifier* 则含应用和结构，在跨任务通用背景中通常可以省去。讨论普遍需求，不把一个数据集的现象推广成普遍定律。

## 每一句怎样决定下一句

22 篇共 177 句论述，另有 14 句独立代码说明。去掉代码说明，每篇中位数 8 句、约 168 词，每个论述句中位数 21 词，中间一半约 16–25 词。15 篇从任务或背景开始，3 篇先写主流做法，4 篇直接写问题。22 篇最后一句论述都回到实证。**开头可以快慢不同，结尾必须把证据还给开头的承诺。** 以下是功能顺序，允许相邻职责合句，不规定每篇照抄八句。

| 读者需要的下一步 | 这句写什么 | 怎么写，怎么接 | 原稿对读 |
|---|---|---|---|
| 1　领域目标 | 哪个任务在什么约束下要达到什么目标 | 以任务或研究对象作主语，谓语落到识别、拒绝、保留、适应。摘要第一句可以同时给出障碍。 | [15.1](../assets/abstracts.html#15/1) 一句话同时放进适应和排除干扰 |
| 2　现有选择 | 为实现目标，最近一类方案做了什么有用的事 | 只从引言第二段抽出下一句会检验的动作。让其宾语成为转折的主语，删去发展史与代表作清单。 | [16.2](../assets/abstracts.html#16/2) 为稳定而累计统计 |
| 3　问题和代价 | 哪个选择在何种条件下漏掉什么，损害哪种能力 | 用 However、Yet 或让步从句直接立论。主语要能覆盖被批评的做法，条件放在最接近判断的地方。后果较长时留给相邻一句。 | [02.2](../assets/abstracts.html#02/2) 只抬高一项会牺牲其他正标签 |
| 4　本文真正改变的判断 | 说出反常比较、原因，或旧选择中尚可利用的信息 | 若上句已展示反差，这里补解释。若反差和解释一句已足，直接接解法。把证明过程、图号与多次排查留给引言。 | [06.4–5](../assets/abstracts.html#06/4) 把不同速度追到标签难度 |
| 5　总体回答 | 一句话讲清方法改变的决定 | We propose 后面接可辨认的动作或关系，by、which 或动词本身承接上句。读到名称时读者应能预测它为什么有用。 | [11.3](../assets/abstracts.html#11/3) 回收的恰是刚被丢掉的梯度 |
| 6　必要操作 | 需要先获得的状态、信息或判断 | Specifically / Concretely 后写动词、对象和必要依据。若全文只有一个关键动作，和上一句合写。 | [14.5](../assets/abstracts.html#14/5) 先测各模态的相对强度 |
| 7　交接与用途 | 前一步产生什么，后一步凭它怎样改变模型行为 | 用 these estimates、given this ordering 等短语回指，或用 while 对齐并行关系。需写理论时明确分析的对象与条件。设计目的和实测结果分清。 | [14.6](../assets/abstracts.html#14/6) 估计值赶上同一批更新，[16.7](../assets/abstracts.html#16/7) 共享判断引导专属证据融合 |
| 8　最有用的证据 | 谁相对谁在何种条件下表现怎样，是否实现第一句的目标 | 一项方向明确的主比较，必要时用同条件下的两个结果守住双重目标。正文已给均值就按均值写，不把它扩大为每项领先。 | [20.12](../assets/abstracts.html#20/12) 跨模态与同模态检索共同改善 |

**转折要有力度。** 14 篇有 However，17 篇有 we propose，17 篇有 Specifically 或 Concretely。它们是常用选择。原文中的语气如实保留。成稿按本组当前偏好用限定范围的确定陈述。比如 [ITP 原句 4](../assets/abstracts.html#17/4) 含 may，教学改写为 *Some parameters selected for their importance on known classes inflate known-class scores on individual out-of-distribution inputs.* 用 some 限定确实观察到的参数，用 inflate 写出后果。若没有这项观察，就回到已证实的前提，不把猜测改成断言。

**卖点有三种放法。** [SPCP 第 2–3 句](../assets/abstracts.html#03/2) 先说少数参数主导，再说异常触发会怎样，适合需要中间解释的发现。[IntS² 第 3 句](../assets/abstracts.html#16/3) 用一个主语带出反向变化及其代价，适合比较对象清楚的发现。[GR-LoRA 第 3 句](../assets/abstracts.html#11/3) 直接把被舍弃的信息写进回收动作，适合从旧约束自然导出新用法的论文。方法句如果仅有名称，就不能承担第三种功能。

## 读完整段，再动手压缩

以下全段是根据组内引言、方法和主表另写的教学稿。数值沿用对应论文。讲义保留原摘要，便于分清组内原本怎样写、此处为突出卖点又怎样取舍。练习中的新写法不能当成导师已逐字确认的版本。

### 练习一 · BSS 的先后顺序为什么值得占一句

对读 [原稿第 3 句和引言 3.4](../assets/abstracts.html#12/3~compare)、[评分与两种调度](methods/12.md)及[主表 1](../assets/experiments.html#12/6.6~T1)。原稿第 3 句写了顺序不当的代价。教学稿把引言的正反次序对照带回来，让读者在看到方法名以前就能猜到该改什么。

> Multimodal classification benefits from complementary information, yet joint training often favors one modality over others. Existing rebalancing methods adjust how the model learns from a given example through changes to optimization or architecture. These approaches leave the order in which training examples reach the model largely unexplored. In an ordering experiment, presenting balanced examples first improved accuracy over random ordering, whereas presenting imbalanced examples first reduced it. Motivated by this finding, we propose Balance-aware Sequence Sampling (BSS) to guide training through the order of examples. BSS estimates how balanced each example is using both the agreement between modality predictions and the loss against the true label. A curriculum uses these estimates to introduce progressively less balanced examples, and a learned alternative adapts sampling probabilities to the current model. The learned sampler surpassed the strongest baseline on each of four bimodal benchmarks by 0.10 to 3.37 percentage points in accuracy.

| 句 | 写作决定 | 省略后会损失什么 |
|---|---|---|
| 1 | 用 complementary 和 favors 把互补预期接到训练偏向。 | 只谈准确率，读者没理由关心模态之间是否失衡。 |
| 2 | 用 a given example 把看似不同的优化和结构调整归到同一前提。 | 下一句突然讲顺序，缺少与前人做法的关系。 |
| 3 | 沿用 example，把问题从如何学习一个已给样本移到它何时出现。 | 可以与第 2 句合并，但要保留这个转向。 |
| 4 | 给随机次序作为参照，两个谓语分别交代顺排和逆排的方向。 | 一旦删掉这句，按平衡程度排序就退回一个待猜的技巧。 |
| 5 | this finding 只指上一项比较。方法的直接职责是决定先后。 | 方法名不能独自承担这句的解释。 |
| 6 | agreement 说明各模态是否一致，loss 防止一致地预测错误也得到同样评价。 | 删掉第二项就无法回答为什么只测一致性还不够。 |
| 7 | 用 these estimates 收回评分。a learned alternative 说明两种调度是变体。 | 写成 then 会误导读者将两个方案顺次运行。 |
| 8 | learned sampler 指定报告哪个方案。each 限定逐项比较，区间对应四个双模态基准。 | 泛称显著提升既没参照，也说不清哪个变体有用。 |

**如果只剩约 65 词，试着保留这四句。**

> In multimodal classification, training on balanced examples first improved accuracy, whereas reversing the order reduced it. We therefore propose Balance-aware Sequence Sampling (BSS), which estimates the balance of each example from prediction agreement and training loss. BSS uses these estimates to schedule examples or adapt their sampling probabilities as training progresses. The learned sampler outperformed the strongest competing baseline on each of four bimodal benchmarks.

短版把领域和顺序对照合写，拿掉前人路线、评分解释、结果幅度与附加方案的内部细节。若目标摘要允许常规长度，优先恢复前人留下的决定和随机参照。若论文真正贡献在调度器内部，就应作相反取舍，留下反馈如何改变下一轮采样。删句练习让读者看到丢了哪一步，成稿还要重写代词和承接。

### 练习二 · IPRM 也谈失衡，为什么不写上面那条故事

对读 [摘要第 4 句](../assets/abstracts.html#14/4~compare)、[两次前向的计算](methods/14.md)和[主表 1](../assets/experiments.html#14/6.5~T1)。

> In multimodal classification, combining several modalities sometimes yields lower accuracy than using the strongest modality alone. Rebalancing methods often estimate the strength of each modality from the current prediction. However, when training uses that same prediction, the estimated strengths arrive too late to change the fusion used for the current update. We propose instantaneous probe-and-rebalance multimodal learning (IPRM) to apply the adjustment before the current update. A first pass estimates modality strengths without updating the model. IPRM then recalibrates the fusion weights and recomputes the prediction for the same batch. Only this second prediction supplies the training loss. On NVGesture, IPRM achieved 85.89% accuracy, exceeding both weighted fusion (78.42%) and the strongest individual modality (81.54%).

1. 先立融合和最佳单模态的性能参照。这里不需要应用例子，结尾会交回同一个参照。
2. 让 current prediction 成为测量依据。若只写动态调节，下一句无法解释哪里晚了。
3. that same prediction 让读者看到同一次计算既暴露问题又承担学习。when 只批评沿用该预测的做法。先讲清这个时间关系，two passes 才有必要。
4. before the current update 给出设计必须满足的时间条件。它与 BSS 第 4 句的 early 并不等价。
5. without updating 写出第一次只测不学。删掉后很容易被理解为做两次参数更新。
6. recalibrates 接刚得到的判断，recomputes 说明权重怎样生效，same batch 防止被读成下一批才使用。
7. Only 标明哪次预测进入训练损失，补齐操作顺序。赶字数可与上句合写。
8. 主表中加权融合低于最强单模态，本文高于两项。要单独解释时点的贡献，再看 [One-Pass 与同批更新的比较](../assets/experiments.html#14/9.4~T3)。不能把主表全部收益归给重算。

### 练习三 · PSKD 把引言里被压掉的一步找回来

[原摘要第 2–5 句](../assets/abstracts.html#10/3~compare) 说明遗忘有代价，随即提出从训练历史里选教师。审稿人还缺一条理由。过去的模型在何时、哪种能力上值得后来的模型向它学习？[引言 3.2](../assets/introductions.html#10/3.2) 给出更早的检测峰值。原稿也说明前人已观察过该现象。把它当动机，贡献落在如何利用历史信息。

> Out-of-distribution detection requires rejecting unfamiliar inputs while retaining accuracy on known classes. Detection performance often peaks before classifier training converges. Forgetting atypical training examples helps recover earlier detection performance but also sacrifices accuracy on known classes. We use this early detection ability to guide continued training through Progressive Self-Knowledge Distillation (PSKD). Using synthetic outliers, PSKD selects an earlier model that provides reliable uncertainty estimates. The selected model then guides training through distillation of its features and predictions. With energy scoring on CIFAR-10, PSKD improved classification accuracy from 92.33% to 95.14% and reduced the mean false positive rate at 95% recall on near-distribution outliers from 33.12% to 31.67% relative to Unleashing Mask.

第 1 句给双目标。第 2 句只交代两个时点错开。第 3 句承认遗忘带来的检测收益，同时交代分类代价。第 4 句让 early detection ability 成为可以传授的信息。第 5 句讲选择依据，避免把任一早期模型都叫好教师。第 6 句才说明选中之后传递什么。第 7 句在[主表 1](../assets/experiments.html#10/8.4~T1)固定打分方式和数据，用已知类准确率和近域外误报一起收束。若再压篇幅，合并 5、6 句，保住第 2 句和第 7 句的双结果。

### 练习四 · IntS² 把相反趋势压成一句

[引言 3.3 与摘要第 3 句](../assets/abstracts.html#16/3~compare) 中的两类知识，在方法和推理中都有不同用途。[主表 1](../assets/experiments.html#16/5.5~T1) 支持两种准确率的比较。

> Class-incremental learning requires models to recognize new classes while retaining knowledge of earlier ones. To preserve this knowledge, recent methods accumulate cross-modal statistics in a shared space. However, as tasks accumulate, recurring associations gain influence while task-specific associations fade, limiting adaptation to new classes. We propose Integrating task-Specific and Shared cross-modal knowledge (IntS²) to preserve both forms of knowledge and combine their predictions according to task relevance. IntS² estimates a shared projection from accumulated statistics and a separate projection from the statistics of each task. At inference, the shared projection provides global class scores and determines how much each task contributes to the final prediction. Across 18 settings on nine benchmarks, IntS² outperformed CCA-CL in both average and final accuracy.

第 1 句定下新类与旧类。第 2 句先承认累计统计对保持知识的价值。第 3 句把同一条件放在句首，用 while 连起相反变化，句尾落到适应新类受阻。第 4 句的 both forms 只有在上句分清两类知识后才成立。第 5 句平行写累计与单任务统计，省去求解算法。第 6 句从如何保存推进到如何调用。第 7 句给平均和最终准确率的直接比较。二者并不分别等于稳定性和可塑性，后两个判断还要另查分任务证据。

## 篇幅紧时按什么顺序删

1. 先划出三处不能丢的内容。哪项观察使已有判断不够用，哪个动作直接响应，哪组实证最接近开头的目标。再保留这三处所依赖的最低限度前提。
2. 删通用成就、应用名单、反复出现的任务全名、无依据的最高级和只重复目的的总结。例如 [TAI++ 第 3 句](../assets/abstracts.html#21/3) 在两种具体代价之后泛称应用受限，篇幅可让给视觉知识的来源。[TaAM-CPT 第 6 句](../assets/abstracts.html#22/6) 再次强调可扩展，保留接入新模态所需的对齐条件更有用。
3. 只保留最能解释选择的操作。若两个动作在计算上依赖，复用前句宾语作下句依据。若只是并行、可选或两个变体，按真实关系写。方法里的两个核心部分无需在摘要里各报一个模块全名。
4. 条件与后果可合，动词有不同主语或不同参照就分开。不要把“做了什么、为何有效、经何推导、实验表现”全部压进一条多重定语从句。不同目标在同一参照下变化，才适合用 while 并列。
5. 字数仍超时合并目标与路线、命名与第一步、主比较与适用条件。给每个 this、these、such 找到唯一的前件，再从头朗读。目标期刊或会议的字数、结构、匿名和缩写要求优先。没有另行规定时按单段成稿，先把理由讲全，再用本组的节奏回看。
6. 修改已有稿件时交出连续英文段落以及按实际句序对齐的中文教学。每句话说明接了哪个词、增加什么事实、为何在这里、从正文裁掉什么。标出一句删后卖点会掉、另一句删后仍成立的地方。用户只要成稿时省略讲解。对缺少实证的报告先写有依据的部分，在稿外说明还缺哪项比较。

## 结果句的选择决定读者记住什么

**先选参照，再选数字。** 贡献在纠正一种取舍，找同一条件下两项目标的读数。贡献在适用范围，报告真实覆盖的组合。贡献在一个具体干预，主表先说明方法在任务上有价值，能隔离干预的对照另作支撑。理论或可视化不能替代主实验。遇到原摘要和表格的比较口径不同，先核实变体、脚注、单位、方向和平均方式。

| 情形 | 摘要宜保留的区别 | 最容易越过的证据 |
|---|---|---|
| [TCMax](abstracts/09.md) 的联合收益 | 同一数据上，各模态分别略低于对照，联合准确率却从 75.0% 到 77.6% | 这组结果不能单独证明某一个对齐机制 |
| [AOE](abstracts/07.md) 的双重目标 | 联合训练版相对 OE 的平均误报率与域内准确率一起报 | 不把不同训练版本、近远组和整体平均混成一列 |
| [GR-LoRA](abstracts/11.md) 的长序列 | 比较 20 与 50 个任务下相对同一对手的领先幅度 | 差距扩大时两个方法自身仍可能都下降 |
| [ITP](abstracts/17.md) 的跨数据集比较 | 在同一骨干上报告四组的均值及直接对照 | 均值更优不能改成四组全胜 |
| [图文检索](abstracts/20.md) 的结构保护 | 同一底座上跨模态和模态内检索各给一项 | 不同指标相减没有意义，排名改善也不能独自证明结构保持 |

**证据写到能辨认比较的最低层级。** 汇总多项基准时，优先保留数量、平均口径、参照与重要例外。某项例外能用 *on one of the three benchmarks* 说清，就不展开具体分类场景。若要引用某个基准独有的一组精确数值，须把验证对象与数值绑在一起。希望继续保持通用时，换成有依据的汇总或不带局部数值的关系，切勿只删数据集名。以下三种写法均须先核过表格。

- [IPRM](abstracts/14.md) 中若只想强调反转，可写 *On a benchmark where weighted fusion fell below the best individual modality, IPRM outperformed both.* 若保留 85.89% 的具体成绩，再补对应的基准名。
- [AUG](abstracts/19.md) 的范围可写 *Our boosting approach achieved the highest classification accuracy among the evaluated methods on all six multimodal benchmarks.* 省掉任务名单，留下六项、比较对象和准确率。
- [ITP](abstracts/17.md) 可写 *ITP reduced the mean false positive rate at 95% recall relative to DICE across four test sets, although DICE performed better on one.* 保住均值与例外。若要点名例外，再用原表的具体设置。

**把训练、推断和实证分开看。** 训练用的真实标签、未来样本或教师信息在推断时还可见吗？方法实际估计的量与最后报告的指标有何区别？如果删去 training、estimated 或 on average 会让句子变成更强的结论，就保留这些词。

### 组外迁移练习 · 用一句话讲清为何需要新的选择依据

以下为虚构材料，只用于检验写法。三个分类应用共享同一多模态方法，训练时可算真实类别的概率变化，测试时只有估计值。重点是相近的原始置信度掩盖了方向相反的结果。

> In multimodal classification, a confidence-based policy uses the current prediction score to decide whether to incorporate another modality. However, for two examples with nearly identical initial confidence, adding a modality corrected one prediction and turned the other into an error. We therefore estimate the benefit of adding each modality. During training, we supervise this estimate with the change in probability assigned to the true class. At inference, the predicted change guides fusion without access to labels. Across three benchmarks, mean accuracy reached 78.5%, compared with 76.1% for confidence-based selection and 74.8% for full fusion, although full fusion performed better on one benchmark.

第 1 句用 a confidence-based policy 限定比较对象，不把单项基线写成领域通行方案。 第 2 句报告方向相反的对照，只需写两例具有什么共同条件。第 3 句把当下的把握程度换成增加另一种模态的收益。第 4 句限定监督量来自带标签的训练数据。第 5 句把推断依据改为 predicted change。第 6 句交代平均表现和一个例外，不复述三个应用，也不声称概率变化总能预测分类对错。

## 11 组对读

- [AMSS 第 5 句](../assets/abstracts.html#01/5~compare) 和 [IGM 第 3 句](../assets/abstracts.html#13/3~compare)　**都改梯度，该强调选择还是方向？** AMSS 用朴素抽样说明更新哪些参数重要，IGM 解释反复投影怎样限制下一轮的更新方向。遮住方法名，保留各自不可互换的谓语。
- [BEM 第 2 句](../assets/abstracts.html#02/2~compare) 和 [ADTE 第 4 句](../assets/abstracts.html#08/4~compare)　**两篇都改熵，受影响的决定相同吗？** BEM 改变哪些标签共同参与优化，ADTE 改变哪些视图值得用。保留标签数量与类别偏差各自的因果位置。
- [SPCP 第 3 句](../assets/abstracts.html#03/3~compare) 和 [ITP 第 4 句](../assets/abstracts.html#17/4~compare)　**同样有过度自信，什么时候需要干预？** SPCP 在训练中改变贡献集中程度，ITP 在测试时重新检查已被保留的参数。少写一条通用背景，给时点留一句。
- [ANGA 第 3 句](../assets/abstracts.html#04/3~compare) 和 [NISP 第 5 句](../assets/abstracts.html#15/5~compare)　**哪一次补救又给训练带来什么问题？** ANGA 解释补全后哪组样本承担了代价，NISP 追踪初筛错误怎样进入更新。比较前者的显式发现和后者省略的理由。
- [PAF 第 3 句](../assets/abstracts.html#05/3~compare) 和 [MDCEE 第 1 句](../assets/abstracts.html#18/1~compare)　**同一任务，什么信息能够区分未知样本？** PAF 施加保留语义的扰动，MDCEE 从图像中找出类名遗漏的属性。只写更好的表示，读者无法推断两个操作有何不同。
- [LFM 第 4 句](../assets/abstracts.html#06/4~compare) 和 [AUG 第 2 句](../assets/abstracts.html#19/2~compare)　**训练速度是要解释的现象，还是判断成功的标准？** LFM 沿收敛差距追问标签拟合的难度，AUG 则检查训练调平后是否真的具备相近的分类能力。同一背景下用两种观察导出不同方法。
- [AOE 第 4 句](../assets/abstracts.html#07/4~compare) 和 [PSKD 第 3 句](../assets/abstracts.html#10/3~compare)　**如何写清保留一种能力时牺牲了什么？** AOE 追到平滑监督中丢失的类别关系，PSKD 指出遗忘非典型样本牺牲已知类泛化。结果句各自需要不同的指标与参照。
- [TCMax 第 5 句](../assets/abstracts.html#09/5~compare) 和 [图文检索 第 7 句](../assets/abstracts.html#20/7~compare)　**都关心跨模态关系，作用方向为何不同？** TCMax 用跨模态关系解释联合预测收益，图文检索指出强行匹配对模态内结构的代价。任务目标决定摘要中该强调哪种关系。
- [GR-LoRA 第 3 句](../assets/abstracts.html#11/3~compare) 和 [IntS² 第 3 句](../assets/abstracts.html#16/3~compare)　**同为稳定性和可塑性，何处丢了信息？** GR-LoRA 把舍弃的梯度直接放进回收动作。IntS² 用一整句对比反复累积与逐步稀释，再解释两种知识如何分开保留。
- [BSS 第 3 句](../assets/abstracts.html#12/3~compare) 和 [IPRM 第 4 句](../assets/abstracts.html#14/4~compare)　**同样在调整时间，提前的究竟是什么？** BSS 改变样本在训练中出现的顺序，IPRM 让刚估计的权重赶上同一批的更新。两句只剩 timely rebalancing 时就要重写。
- [TAI++ 第 2 句](../assets/abstracts.html#21/2~compare) 和 [TaAM-CPT 第 5 句](../assets/abstracts.html#22/5~compare)　**只用文本，究竟消除了哪一种限制？** TAI++ 要补回类内视觉变化，TaAM-CPT 处理换模态时的重复定制。前者要交代视觉知识从哪里来，后者要交代共享和保留什么。

## 22 篇逐句讲义

[打开离线页](../assets/abstracts.html)，点英文原句或按作用选句。用“引言与摘要对读”看原文与改写，“PDF 摘要”核首页版面，“删句试读”看删减后词数与上下文。用“自己试写”遮住原句，先根据前后文续写，再揭晓并导出笔记。笔记仅在当前页暂存。

| 逐篇讲义 | 论述句数 | 约词数 | 重点句与引言 | 最值得学的一步 |
|---|---:|---:|---|---|
| [01 AMSS](abstracts/01.md) | 10 | 200 | [第 5 句与引言 3.15](../assets/abstracts.html#01/5~compare) | 同一模态内，参数也有轻重之分 |
| [02 BEM](abstracts/02.md) | 8 | 210 | [第 2 句与引言 3.5](../assets/abstracts.html#02/2~compare) | 最高分之外，还有其他正确标签 |
| [03 SPCP](abstracts/03.md) | 7 | 152 | [第 3 句与引言 3.4](../assets/abstracts.html#03/3~compare) | 少数参数主导预测，给异常输入留下机会 |
| [04 ANGA](abstracts/04.md) | 8 | 160 | [第 3 句与引言 3.8](../assets/abstracts.html#04/3~compare) | 补全缺失信息后，完整样本反而受损 |
| [05 PAF](abstracts/05.md) | 5 | 139 | [第 3 句与引言 3.3](../assets/abstracts.html#05/3~compare) | 保持语义，比较表示和置信度的变化 |
| [06 LFM](abstracts/06.md) | 9 | 183 | [第 4 句与引言 4.12](../assets/abstracts.html#06/4~compare) | 从收敛速度追到同一标签的拟合难度 |
| [07 AOE](abstracts/07.md) | 10 | 257 | [第 4 句与引言 3.6](../assets/abstracts.html#07/4~compare) | 压低置信度时，保留类别间的差别 |
| [08 ADTE](abstracts/08.md) | 7 | 209 | [第 4 句与引言 3.8](../assets/abstracts.html#08/4~compare) | 类别偏差也会改变视图筛选 |
| [09 TCMax](abstracts/09.md) | 8 | 167 | [第 5 句与引言 3.3](../assets/abstracts.html#09/5~compare) | 联合预测的收益从哪里来 |
| [10 PSKD](abstracts/10.md) | 8 | 151 | [第 3 句与引言 3.2](../assets/abstracts.html#10/3~compare) | 分类收敛前，检测能力已达峰值 |
| [11 GR-LoRA](abstracts/11.md) | 6 | 128 | [第 3 句与引言 2.6](../assets/abstracts.html#11/3~compare) | 被投影舍弃的梯度仍有学习价值 |
| [12 BSS](abstracts/12.md) | 8 | 169 | [第 3 句与引言 3.4](../assets/abstracts.html#12/3~compare) | 先学哪些样本，也会改变失衡程度 |
| [13 IGM](abstracts/13.md) | 8 | 184 | [第 3 句与引言 3.9](../assets/abstracts.html#13/3~compare) | 本轮减少干扰，下轮还剩多少更新空间 |
| [14 IPRM](abstracts/14.md) | 8 | 159 | [第 4 句与引言 4.4](../assets/abstracts.html#14/4~compare) | 让刚测出的模态强弱影响当前更新 |
| [15 NISP](abstracts/15.md) | 9 | 149 | [第 5 句与引言 2.6](../assets/abstracts.html#15/5~compare) | 初筛的错误怎样进入后续更新 |
| [16 IntS²](abstracts/16.md) | 8 | 166 | [第 3 句与引言 3.3](../assets/abstracts.html#16/3~compare) | 反复累积如何改变两类知识的权重 |
| [17 ITP](abstracts/17.md) | 10 | 185 | [第 4 句与引言 3.5](../assets/abstracts.html#17/4~compare) | 保留下来的参数也会推高未知样本得分 |
| [18 MDCEE](abstracts/18.md) | 6 | 123 | [第 1 句与引言 3.6](../assets/abstracts.html#18/1~compare) | 从图像中补回类名没有表达的属性 |
| [19 AUG](abstracts/19.md) | 8 | 176 | [第 2 句与引言 4.1](../assets/abstracts.html#19/2~compare) | 训练进度接近，分类能力仍有差距 |
| [20 图文检索](abstracts/20.md) | 12 | 219 | [第 7 句与引言 3.9](../assets/abstracts.html#20/7~compare) | 配对更紧，检索所需的关系却受损 |
| [21 TAI++](abstracts/21.md) | 7 | 162 | [第 2 句与引言 4.9](../assets/abstracts.html#21/2~compare) | 文本监督省了标注，还缺哪些视觉知识 |
| [22 TaAM-CPT](abstracts/22.md) | 7 | 168 | [第 5 句与引言 3.6](../assets/abstracts.html#22/5~compare) | 只用文本训练，怎样扩展到新模态 |

### 统计说明

- 按组内 22 份 PDF 首页摘要区域逐句整理，共 191 句。保留英文原有措辞、用法和部分语病，处理排版断行、连字符、字形和链接换行。14 句独立代码声明归为“代码”，不计入论述句数和词数。IntS² 的 Code 单列在摘要段外，未混入正文。标题、索引词、页脚和作者信息不计入。各篇均附首页摘要区域的原版截图。
- 论述共 177 句，按主要职责计背景 16、路线 18、问题 18、洞察 15、方法 25、操作 45、作用 12、理论 4、结果 24。一句话兼有多项任务时按主要功能归类。问题句、方法句也能传达发现，不能据此推断只有 15 处洞察。作用指说明设计用途、兼容性或预期收益，结果指实际比较与报告的效果。分工和关键句选择属于教学判断。
- 以连续英文或数字词估算，词内连字符、短横、撇号和小数按一词处理。论述部分每篇约 123–257 词、5–12 句，词数中位数 167.5。符号和缩写等引起的计数差异以投稿系统为准。用数据体会信息密度，避免机械凑句数。
