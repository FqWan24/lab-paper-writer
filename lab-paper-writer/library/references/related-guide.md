# Related Work · 怎样让下一篇文献接得住上一句

[22 篇逐句对读](../assets/related-work.html) · [引言第二段的写法](intro-guide.md) · [方法怎样接住前文](method-guide.md) · [全篇写作](manuscript.md) · [协作阶段](../guide.md)

**写完一段，读者应该能说出这些方法在解决哪一个共同问题、具体在哪一步分开，以及本文接着改变哪个决定。** 先把作者名、年份和形容词遮住。只剩“改进、增强、取得更好效果”时，回到原作找它读取的信号、动手的位置和改变的结果。若剩下的全是并列事实，找出相邻两项共同保留的条件与刚换掉的操作。

## 60 段里，方法名放在什么位置

按每句在原段中的主要作用统计，60 段里有 51 段先定位、分类或概括，另 6 段承接前文，3 段直接评价已有研究。**没有一段一开头就单独介绍某篇代表作。** 有些首句带人名或引文，首要任务仍是让读者知道接下来比较什么。段末则有 19 段评析、16 段交代本文、14 段停在代表作，其余 11 段用概括、过渡或分类收束。句子职责由讲义按上下文判断，原文没有标注这些类别。

读最后一句时把下一段首句也打开。对照以下三种位置，决定评价写在哪里。

| 原文相邻位置 | 为什么能接上 | 新稿怎么处理 |
|---|---|---|
| [ITP 2.8 到 3.1](../assets/related-work.html#17/2.8) | 上一段末尾追到影响输出的参数，下一段首句就讲如何剪去权重。 | 若上一类暴露出一个可改变的对象，让下句对它施加操作。 |
| [AUG 2.7 到 3.1](../assets/related-work.html#19/2.7) | 前段停在 IGM 的梯度修正，下一段才把评价从训练过程移到弱模态的分类能力。 | 若评价要同时覆盖两组，等两组都交代完再写。篇幅紧时直接在同一段的末尾完成。 |
| [TAI++ 1.4 到 2.1](../assets/related-work.html#21/1.4) | 前段点出标注不足的几种情形，下一段先定义部分标注，再讲具体做法。 | 分类名容易混淆时，把定义放在第一项例子之前。 |

22 篇里有 11 篇的相关工作恰好两个自然段，另外 11 篇有一段或三至五段。**两部分是论述分工，分段看问题是否发生变化。** 一类中的几个例子尽量连写。若读者仍在等第一句承诺的比较结果，暂不插入可独立搭配的辅助技术。

## 引言第二段与综述怎样分工

同一篇论文允许出现两次。引言第二段用一句话交代一类办法的共同思想，紧跟半句边界，让下一类做法有出现的理由。末尾要让人理解为什么选择这条路线。综述展开这条路线上的技术差别，交代最近工作已经解决到哪一步。**重复提及同一文献时，至少换掉它承担的问题。**

| 写作位置 | 读者此刻想知道什么 | 句子保留什么 | 留到别处的内容 |
|---|---|---|---|
| Introduction 第二段 | 为什么有必要研究这一类解法 | 任务条件、共同动作、阻碍下一步的具体限制 | 多个实现分支、训练细节 |
| Related Work 第一部分 | 这一类里谁做了什么，几种设计到底差在哪 | 共同标准、代表作的信号与动作、直接近邻的覆盖范围 | 对本稿新发现的长篇实验解释 |
| Related Work 第二部分，按需写 | 借来的技术在原场景做什么，来到这里改了什么 | 原用途、技术变体、迁移后新的对象或约束 | 本稿完整公式和执行步骤 |
| Introduction 第三段及实验 | 为什么这个区别会危及任务目标 | 本稿可检验的判断、对照、真实后果 | 对整个领域未经验证的泛称 |

**一份材料，先写两种尺度。** 以下英文均为依据组内材料的教学改写。保留的编号只指向相应组内稿，作者年份或书目以原稿和项目文献库为准。原句、语气和引文可在各篇讲义逐一核对。示范用于学习组织，不用于替新稿做文献核验。

### 同一批方法怎样写两次 · BSS

对读 [引言 2.2 与综述 1.4](../assets/related-work.html#12/1.4~compare) 和 [综述第 1 段](related/12.md)。引言要让读者理解，看似不同的处理都在样本已经出现之后起作用。可将这一部分压成以下几句。

> To rebalance multimodal learning, existing approaches adjust the updates of individual modalities or introduce auxiliary networks to strengthen unimodal representations. Both strategies intervene after a training example has been selected. The order in which examples first shape the model remains a separate design choice.

第一句保留两条路线的必要动作。第二句用 after 给出共同的时间参照。第三句接住 selected，留下先后次序这个未决变量。关于什么样的样本应该先出现、为何影响早期训练，交给引言第三段和动机证据。这里的范围只覆盖所讨论的两条路线。若已查到调顺序的直接近邻，就要继续比较排序依据。

**综述第一部分可写成一个完整段落。**

> One line of work rebalances multimodal training by modifying the updates of individual branches. OGM [Peng et al., 2022] monitors the discrepancy between modality contributions to the objective and adjusts each branch’s gradients accordingly. PMR [Fan et al., 2023] uses class prototypes to guide the direction of these updates. A second line supplies additional supervision through auxiliary networks. UMT [Du et al., 2021], for example, distills features from pretrained unimodal teachers into the multimodal model. These approaches change how the model learns from a selected example. We examine which examples should be presented first.

| 句位 | 这一句怎样接 | 留下什么给下一句 |
|---|---|---|
| 1 | 一句给各分支的更新这个共同宾语，读者知道同类方法要在哪一步比较。 | 更新由什么决定？ |
| 2 | monitors 给出判断依据，adjusts 给出动作，accordingly 把两者连成因果方向。 | 有了梯度调节这条参照，另一个方法如何干预？ |
| 3 | these updates 保留上句宾语，只换原型与方向。 | 前两项都调更新，若改成增加监督怎么办？ |
| 4 | A second line 换干预位置。给出额外监督的提供者，避免只写 another method。 | 谁教谁、传什么？ |
| 5 | distills、from、into 依次落到知识载体、教师、接收方。 | 两条路线虽不同，什么前提相同？ |
| 6 | a selected example 把三项工作拉回同一时间点。 | 前文都预设这个样本已入选。 |
| 7 | which examples 和 first 分别说出选择与时间，交给下一段的排序准则。 | 需要和既有顺序学习比较。 |

原稿 [1.8](../assets/related-work.html#12/1.8) 讲额外计算。若保留成本判断，主语要限定为新增教师等具体方案。上例采用贯穿样本次序的共同前提，避免把辅助网络的成本套给前两项。

**第二部分换一个问题。** 读[原稿 2.3–2.9](../assets/related-work.html#12/2.3)。这里已有独立的样本选择研究，不能说过去无人考虑次序。

> Training examples can be prioritized according to different criteria. Curriculum learning ranks examples by difficulty and uses a schedule to determine when harder examples enter training. In noisy-label learning, sample selection instead favors examples likely to have reliable labels. For multimodal rebalancing, we prioritize examples according to how evenly the modalities contribute early in training.

首句给共同动作。第二句把评分和调度分开。第三句保留选择、更换判断依据，不把筛除噪声写成一定按难度排序。第四句让“平衡”成为优先级依据，清楚说明和两类相邻技术的区别。成稿需为课程学习和噪声标签选择分别配原始依据。无需再讲 OGM、PMR、UMT，也无需在这里推评分公式。

## 先决定分类，再决定放哪几篇

动笔前按本稿已有证据，用一句话完成“当……相同时，各方法究竟在哪个决定上不同”。从与本文最近的两项已有工作开始，倒推能把它们区分开的标准。再加入更早或更一般的路线。把方法名当叶子，先写每组共享的判断。若两种分类都成立，优先选能解释本稿贡献且可以由原作核对的那种。

| 当本稿改动的是 | 第一层先问 | 下一层才问 | 原稿里可对读的地方 |
|---|---|---|---|
| 异常检测依靠的证据 | 保持已训模型还是改变训练 | 固定模型后改输出分数、权重还是激活 | [SPCP 1–2 段](related/03.md)、[ITP 2–4 段](related/17.md) |
| 训练时获取的额外信息 | 是否用额外异常数据 | 在异常值暴露中，怎样构造样本、怎样赋予监督 | [AOE 2.1–2.8](../assets/related-work.html#07/2.3)、[PSKD 2.6–2.9](../assets/related-work.html#10/2.6) |
| 测试时适应 | 预测下一个样本前保留什么 | 当前样本的视图怎样选、历史信息怎样存 | [BEM 1.2–1.9](../assets/related-work.html#02/1.2)、[ADTE 1.3–1.5](../assets/related-work.html#08/1.3) |
| 多模态训练失衡 | 改已有分支的优化、增加监督，还是改变输入顺序 | 依据哪个信号、何时作用、作用于谁 | [LFM 第 2 段](related/06.md)、[BSS 第 1 段](related/12.md)、[IPRM 第 3 段](related/14.md) |
| 预训练模型持续学习 | 改视觉端、文本端还是两端关系 | 关系通过目标约束还是统计投影保持 | [IntS² 1.3–1.12](../assets/related-work.html#16/1.3) |
| 图文检索 | 两路信息在哪一阶段交互 | 比较全局表示、区域和词，还是直接联合编码 | [图文检索第 1 段](related/20.md) |
| 多标签识别 | 已有图片缺标签，还是新类缺样本 | 给定这种监督，能利用哪些关系或训练材料 | [TAI++ 1–2 段](related/21.md) |

**同一层只改变一个可比条件。** 例如把后处理、训练正则、OE、温度缩放直接列为四个互斥类别，会同时混用时点、数据来源和算子。先按时点分，再在训练路线中明确是否使用额外异常样本。温度若承担独立的校准用途，再单列。引言可以按写作需要连续走过三类方法，综述需交代它们的上下位关系。若采用领域已有并列命名，说明具体口径。

**允许交叉，交代归类理由。** [ITP 3.3](../assets/related-work.html#17/3.3) 的 LINe 涉及剪枝与激活裁剪。按剪枝准则比较时保留 Shapley 值，在激活处只补和该组有关的差别，无需重复整套描述。[AMSS](related/01.md) 和 [LFM](related/06.md) 都先讲融合位置，再讲如何调整训练。换了问题，才能换分类标准。

**优先选能区分路线的工作。** 每类通常两三项，一项建立共同做法，一项改变关键条件，必要时加最接近本文的强对手或真实反例。远端路线可由一组引文和一个动作压缩，近邻值得单独一句。再添一篇前，先问它是否引入新对象、改换判据或收窄边界。没有新增区别就合并能支持同一命题的引文。别用数量决定重要性，也别为了让前史更顺而省略已经解决该问题的近邻。

## 一句话把一个方法写清

在稿外给每个代表作填四格。它看到什么信息？据此改变哪个对象？改变后产生什么直接结果？这个动作比前一个例子多解释了哪一点？正文一般保留能区分相邻方法的两三格。同样的任务目标由段首承担，例句中直接用技术动作作谓语。

| 要强调的差别 | 一句英文改写 | 留住的词和省掉的内容 |
|---|---|---|
| 信号与调节 | Gradient Blending weights each branch’s contribution to the update according to its tendency to overfit. | according to 连测量和调节，省掉泛泛的最优效果。[AMSS 2.3](../assets/related-work.html#01/2.3) |
| 两路输出怎样变成同一个目标 | IOMatch combines closed-set and multi-binary predictions to assign open-set pseudo-labels with a shared class for outliers. | combines 带两个输入，to assign 给输出，最后交代未知类的去处。[PAF 2.6](../assets/related-work.html#05/2.6) |
| 用谁教谁 | Yang et al. transfer knowledge from an earlier stage of the network to a later stage of the same network. | from 和 to 限定时间，same 防止误读为两个独立模型。[PSKD 3.7](../assets/related-work.html#10/3.7) |
| 谁产生标签、谁被更新 | AdaND obtains pseudo-labels from a vision-language model and updates only the OOD detector at test time. | only 限定更新边界。若下句追问标签噪声，保留 pseudo-labels，损失缩写可以省。[NISP 1.6](../assets/related-work.html#15/1.6) |
| 同一种技术的新对象 | TUNA uses prediction entropy to select a task-specific expert at inference time. | select 使熵从通用不确定性变成选择专家的依据。[GR-LoRA 2.6](../assets/related-work.html#11/2.6) |
| 需要两次操作才能识别 | CCA-CL accumulates visual–textual covariance statistics across tasks and derives a shared projection through canonical correlation analysis. | 第一个动词说明积累什么，第二个动词交代如何使用，便于下句检查累积的代价。[IntS² 1.10](../assets/related-work.html#16/1.10) |

**把一条没有信息的句子改到有辨识度。** “OGM proposes an effective strategy to alleviate modality imbalance.” 读完只知道任务。“OGM adaptively modulates gradients during training.” 有动作，还分不清调节依据。改成 “OGM scales each branch’s gradient according to the discrepancy between modality contributions.” 再接 “PMR uses class prototypes to guide the update direction.” 两句合起来能说清先比较哪些信息，后改变哪一部分更新。若第二句仍能原封不动替换第一句的方法名，重新找区分两者的名词或动词。

**保留必要的两句例外。** [AUG 2.4–2.5](../assets/related-work.html#19/2.4) 先说 MLA 的交替日程，再说如何交流。若读者必须先理解参与者，第二句才能交代谁给谁传递信息，就保留。若两句只是一项操作和空泛赞美，合成一句。反过来，[图文检索 1.3](../assets/related-work.html#20/1.3) 和 [GR-LoRA 1.8](../assets/related-work.html#11/1.8) 把多个不同层次的代表作放在长句内，仿写时按比较维度重排，各取一个最有区分力的动作。不要把表格名词连成长句。

## 方法之间怎样连接

**连接词由关系决定。** 先口头说出第二句保留什么、改变什么。两种方案并行，保留共同宾语，改动词或状语即可。前一方案真正留下限制，才让后一方案以该限制为起点。没有原作依据时，不写第二篇直接继承或解决第一篇的问题。年份只能证明发表先后。

| 关系 | 前句留什么，后句接什么 | 两句放在一起怎样读 |
|---|---|---|
| 同组内换判据 | 保留调节对象，换判断信号 | [AMSS 2.3–2.5](../assets/related-work.html#01/2.3) 先看过拟合行为，再看强弱分支受到什么干预。无需每项前面都加 Moreover。 |
| 继承后修改 | 原分数成为下一句的输入 | [PSKD 1.2–1.4](../assets/related-work.html#10/1.2) 先给最大概率，ODIN 保留分数并加扰动和温度，Energy 另换分数来源。后一项用另一种打分思路，不能写成继续修改 ODIN。 |
| 已有前提失效 | 上一组依赖的条件成为下一句主语 | [PAF 1.8–2.1](../assets/related-work.html#05/1.8) 先收在无标注池的类别假设，下一段只改未知类是否混入。 |
| 平行分支 | 用相同句位对齐观察条件和变化对象 | [ANGA 2.2–2.4](../assets/related-work.html#04/2.2) 对照完整输入与缺失输入，前者讨论模态间优化，后者讨论完整和重建样本怎样影响训练。 |
| 重新确定范围 | 在一组选项中按本稿条件重新筛选 | [BEM 1.5–1.9](../assets/related-work.html#02/1.5) 区分依赖历史与逐例重置，留下同设置方法。要说清被保留的条件。 |
| 技术迁移 | 上段末尾需要控制的量，变成下段首句的宾语 | [AOE 2.8–3.1](../assets/related-work.html#07/2.8) 先写监督分布过平，再说明温度控制分布尖锐程度。 |
| 同一任务的不同粒度 | 共用目标，技术差别只落在一个尺度上 | [图文检索 1.2–1.4](../assets/related-work.html#20/1.3) 先以双编码器建立匹配参照，再说 SCAN 如何利用区域和词。数据规模不与交互粒度并列。 |

**用后一句检验前一句有没有写对。** 同一个 ReconBoost，[TCMax 1.8–1.10](../assets/related-work.html#09/1.9) 正在区分同步与交替优化，[AUG 2.4–2.7](../assets/related-work.html#19/2.6) 则要解释不同分支怎样交流信息。下列两组均可成立。

> MLA alternates between modalities and exchanges information through a shared head. ReconBoost also alternates between modalities, using a boosting strategy to incorporate information from earlier updates.

> Several methods promote interaction between modalities during training. ReconBoost uses gradient boosting to incorporate information from other modalities, whereas IGM modifies gradients using information from the other branch.

第一组的 also 需要已有的交替学习参照，第二组的 whereas 需要两种不同的交互机制。后一写法在只比较两项简明动作时可以合句。若需解释每种操作所依赖的额外条件，就拆成相邻两句，保持同一段。不要把不同任务里可套用的 “further improves performance” 当作递进。

### 每篇都写对了，为什么读起来仍像目录

取 [TAI++ 第 2 段](related/21.md)的四项工作做个改稿练习。先看打乱次序的教学稿，英文示范省去引文，归属见讲义原句。

> Lee et al. use a knowledge graph to model relationships among labels. LaSO exploits relationships among label sets for few-shot recognition. SARB learns representations of instances and prototypes to infer missing labels. Chen et al. learn an embedding matrix with a tailored loss.

**第一处断在 LaSO。** 两句都有 relationships，看似连贯，实际已经从一张图上缺少部分标注跳到新类只有少数样本。第三句又跳回来。把 LaSO 移到 SARB 后面，先问缺什么，再问怎样补。两组中间的句子就有了明确任务。

> Two common settings in multi-label recognition differ in what supervision is missing. Given images with incomplete annotations, Lee et al. use a knowledge graph to model dependencies among labels. SARB draws on instance and prototype representations to infer the missing labels. In few-shot recognition, only a handful of labeled images are available for each novel class. LaSO exploits relationships among label sets to extract semantic information for these classes. Chen et al. train the principal vectors of an embedding matrix with a task-specific loss.

第一句预告两种情形。第二、三句保留同一张图，换掉可用线索。第四句把缺失对象换成新类样本，读者知道后面两篇为何出现在这里。第五、六句再比较语义从哪里来、如何表示。原稿第 2.6 句对任务和损失写得很短，正式写新稿时应查 Chen 等的原作，决定要不要继续交代损失约束了哪种关系。若这篇无法帮助区分路线，宁可省去。

## 怎么评价一个方法家族，又不越过证据

先问每个例子是否都执行了要评价的操作，再把出现该问题的条件贴在主语或状语上。保留反例，主动限定所指。评价可以落在共同前提、处理粒度、未覆盖的对象或适用条件。若两组工作只是互补，就以可组合性或研究范围收尾，不硬造失败。

### AOE · 一段里分清样本构造和样本监督

对读[引言 2.6、综述 2.3](../assets/related-work.html#07/2.3~compare)及[第 2 段末尾](../assets/related-work.html#07/2.8)。引言只需说明选择异常值暴露的理由。综述可以对比每个方法拿什么来构造样本，随后单独检查训练监督。

> Outlier exposure uses auxiliary outliers to discourage confident predictions outside the known classes. Several extensions change how these outliers are constructed. MixOE [27] interpolates between in-distribution samples and outliers to diversify the training set. DOE [5] generates difficult outliers through model-driven transformations. A separate design choice concerns the target assigned to each outlier. OCL [28] assigns outliers to an additional class, whereas standard OE [14] encourages a uniform distribution over the known classes. Under uniform supervision, outliers with different affinities to the known classes receive the same target.

首句说明共同目的。第二句选定第一组的比较对象。第三、四句分别突出多样性和难度。第五句用同一个 outlier 从样本构造转到标签。第六句把额外类和均匀目标分开。第七句只对均匀监督作判断，直接点出“关系不同、目标相同”。这一句足以接回本文的问题，过度平滑怎样出现交给引言证据和后文分析。不要写成以上方法都使用均匀标签。

**第二条技术线就从上一句的 target 出发。**

> Temperature scaling controls the sharpness of a probability distribution by rescaling its logits. Standard calibration applies a shared temperature to model outputs [29]. T-CIL [32] estimates the temperature by minimizing a calibration loss on adversarially perturbed examples. In our setting, temperature controls the distribution used to supervise each auxiliary outlier during training.

第一句只解释所借技术的可用性质，第二句给出常见使用位置，第三句说明如何估计参数，最后一句把技术从校准输出接回训练监督。共享参数和校准损失描述的维度不同，不能据此断言两者一定互斥。没有必要在此推导温度公式。

### IntS² · 一条路线也能把最近邻讲透

看 [1.3 的分类句](../assets/related-work.html#16/1.3) 及 [1.10 的最近邻](../assets/related-work.html#16/1.10~compare)。下例压缩了视觉端较远的工作，把空间留给跨模态关系。

> CLIP-based incremental learning methods differ in where they adapt the pretrained representations. On the visual side, DualPrompt organizes prompts into shared and task-specific components, while CODA-Prompt composes prompts through attention. On the text side, ENGINE introduces external knowledge to enrich class descriptions. A third family explicitly models the relationship between the two modalities. MG-CLIP imposes a contrastive alignment objective. CCA-CL instead accumulates visual–textual covariance statistics across tasks and derives a shared projection. Pooling these statistics into one projection obscures correlations specific to individual tasks. IntS² preserves task-specific projections alongside the shared one and combines their evidence at inference.

第一句设定适配位置，第二、三句平行处理视觉和文本，第四句把双方关系本身提升为对象。第五、六句在关系建模内部区分训练目标和统计量。第七句重新说出 pooling these statistics，限定评价对象，不能让前三组都承担统计累积的缺点。第八句只交代保留什么和何时组合。若新稿尚未证实相关性被遮蔽，就陈述“共享投影没有单独存储各任务的投影”，再把性能后果交给证据。求解器仅需方法部分定义时，一节已经够用。

### 段末未必要批评

- **范围不同。** [SPCP 1.6](../assets/related-work.html#03/1.6) 说明训练约束与测评分数能在实测条件下合用。到同为训练期约束的[第 2 段](../assets/related-work.html#03/2.7)才指出现有范数控制与参数贡献集中之间的区别。
- **达到同一目标，机制不同。** [IPRM 第 4 段](../assets/related-work.html#14/4.5) 从输入到隐层再到跨模态混合。若照原稿写到外部技术为止，容易只剩技术背景。可补一句说明本稿用当前批次估计的模态强度定混合权重。公式留在方法。
- **条件已经被近邻补上。** [NISP 1.4–1.7](../assets/related-work.html#15/1.6) 不能停在“尚未结合视觉语言模型和检测”。AdaND 已同时涉及两者。需要追问伪标签不可靠时，受监督的检测器会学到什么，并用相应实证限定结论。
- **只需要一条技术线。** [IntS²](related/16.md) 一个自然段完成领域定位。[ADTE](related/08.md) 需要分别交代如何改变熵、如何获得逐类校正信息。新稿仍按领域路线加可选技术部分组织。相邻的技术条件若共同决定一个量，放在技术部分连续讲清即可，不按模块逐项设节。

## 从技术报告到成稿的执行顺序

1. **选主线时只做中文讨论。** 把已有工作中最接近本稿的动作挑出来，在同一条件下追问还有哪个决定没有被覆盖。真实近邻已解决的问题移回背景。只向作者呈现支撑选题的关键差别和动机实验，不提前交英文综述。盲测不打开含答案的示范或混有相邻章节的整页。
2. **动笔前读本项目证据。** 在作者允许的范围内核查代表作、强近邻、后续反例与项目文献库。内部记录每篇原作的任务、训练或测试可见信息、动作、直接产物、证据位置，以及本段为什么需要它。学组内论文的写法，事实回原作。二手综述不能单独支持优先性、全面缺陷或精确的机制归因。
3. **对齐引言。** 先列引言第二段已经交代的共同目标、转向理由、选定路线，保留同一条发展逻辑。再为每个需重复的工作指定一个综述新增量。若第二段已经讲清机制，综述可以补可比条件、一个有区分力的邻居或更精确的边界。若引言本身混淆了类别，先修正那一步，不能盲从旧顺序。
4. **写完后做四次检查。** 遮住方法名，代表动作能否认出来？互换两项，是否破坏时间、因果或前后参照？若完全平行，是否可压成一个共用谓语的比较？将段尾的 these methods 逐个代回，是否存在不满足谓语的反例？若删去该段，只留引言，读者会失去哪一个实质区别？
5. **逐句教学与正文分离。** 按本稿句序解释为什么用这个主语、关键动词从哪项事实来、本句与上句共享什么及替换什么、为何在此处换组、与引言的哪一句分工。原稿的过渡若缺理由，补一个确有证据的中间条件。只要成稿时直接交连贯正文。若只改局部，先指出问题属于文献事实、分类逻辑还是英文表达，给能直接替换的整段。

**引文处理。** 每个方法的关键动作旁放最直接来源。若两项工作各承担一个不同判断，分开挂引文。一句并列两项时，确保主谓和引用一一对应。讲义标的原稿编号不能移植。举例说，IOMatch 在 [PAF](related/05.md) 是第 23 条，在 [MDCEE](related/18.md) 是第 19 条。[TaAM-CPT 的 PVP](related/22.md) 指向 [TAI++](related/21.md) 中的方法。核对作者、年份、题名、版本与文献库键后再写入 LaTeX。原作没核到的事实留在稿外，并告知缺哪条依据。

## 11 组跨篇练习

- [AMSS 2.3](../assets/related-work.html#01/2.3~compare) 与 [LFM 2.8](../assets/related-work.html#06/2.8~compare)　**同一项工作能否出现两次？** 先解释特征或预测在哪里融合，后解释各路更新按什么加权。两句的谓语和比较对象都应不同。
- [BEM 1.3](../assets/related-work.html#02/1.3~compare) 与 [ADTE 3.3](../assets/related-work.html#08/3.3~compare)　**同为测试时适应，什么差别决定谁值得展开？** BEM 的近邻由跨样本历史能否保留决定，ADTE 追问依据什么选当前视图。同名方法应截取不同环节。
- [SPCP 2.7](../assets/related-work.html#03/2.7~compare) 与 [ITP 3.2](../assets/related-work.html#17/3.2~compare)　**同样处理过度自信，究竟按什么分类？** SPCP 先问训练时还是推断时介入。ITP 已选定推断阶段，继续按打分、权重或激活分组。前者的一个分支能成为后者的整节。
- [ANGA 1.6](../assets/related-work.html#04/1.6~compare) 与 [NISP 1.6](../assets/related-work.html#15/1.6~compare)　**把完整输入换成缺失或混杂输入后，哪里需要重分？** 前者换掉平衡的对象，后者检查适应前的伪标签来源。先找新输入条件让原办法失去的前提，再选比较对象。
- [PAF 2.6](../assets/related-work.html#05/2.6~compare) 与 [MDCEE 1.5](../assets/related-work.html#18/1.5~compare)　**IOMatch 在两段中为何不必写成一样？** PAF 借它说明怎样赋予未知标签，再追问扰动下如何筛选。MDCEE 把它放在实例加权、显式未知类和不确定性之间，转向文本语义粒度。
- [AOE 2.3](../assets/related-work.html#07/2.3~compare) 与 [PSKD 3.7](../assets/related-work.html#10/3.7~compare)　**同写 OOD，第二条技术线怎样选？** AOE 的未决量是监督分布的尖锐程度，自然接温度。PSKD 的未决量是历史能力如何保留，接教师来源与传递时点。
- [TCMax 1.10](../assets/related-work.html#09/1.10~compare) 与 [AUG 2.6](../assets/related-work.html#19/2.6~compare)　**两篇都写 ReconBoost，该用哪个谓语？** 讨论单模态与联合学习的关系时突出 alternates，讨论路间信息交换时突出 uses gradient boosting。相邻句决定哪一个动作有区分力。
- [GR-LoRA 2.6](../assets/related-work.html#11/2.6~compare) 与 [IntS² 1.10](../assets/related-work.html#16/1.10~compare)　**持续学习综述何时需要独立的第二节？** GR-LoRA 在训练后还须决定由谁预测，单独追溯专家选择有必要。IntS² 只需沿关系如何建模追到统计累积，单节已经能完成比较。
- [BSS 1.4](../assets/related-work.html#12/1.4~compare) 与 [IPRM 4.5](../assets/related-work.html#14/4.5~compare)　**同写训练时机，为什么要选不同的前人？** BSS 问哪些样本先出现，后接课程学习。IPRM 问测到的强弱何时进入融合，后接表示混合。两个时间点不能互换。
- [IGM 3.7](../assets/related-work.html#13/3.7~compare) 与 [图文检索 1.3](../assets/related-work.html#20/1.3~compare)　**从外领域借来的是技术，还是同一种困难？** IGM 借平坦性约束，要交代它作用于哪个目标。图文检索借分类研究理解不平衡，要说明互补和匹配的不同要求。
- [TAI++ 4.3](../assets/related-work.html#21/4.3~compare) 与 [TaAM-CPT 4.5](../assets/related-work.html#22/4.5~compare)　**同一项组内方法怎样从本文变成前作？** TAI++ 结尾引出伪视觉提示，TaAM-CPT 把它压成学习对象不同的一句。对读时检查作者做法、技术名称和原论文标题之间的区别。

## 22 篇综述逐句目录

打开[离线阅读页](../assets/related-work.html)，选择论文和句子作用，点段中任一句查看批注、上一句和下一句。用“和引言对读”看本篇选定的一组原句与英文改写，点“PDF 版面”核原稿。试写模式遮住当前句，刷新前可导出笔记。各篇开头都给出分类依据、引言分工和改稿建议。要学单个代表作如何写，先读同段第一句与段末评析，再回到该句看为什么选这个谓语。

| 逐篇讲义 | 段 | 句 | 引言与综述对读 | 最值得借鉴的组织方式 |
|---|---:|---:|---|---|
| [01 AMSS](related/01.md) | 3 | 24 | [引言 3.3 与综述 2.3](../assets/related-work.html#01/2.3~compare) | 把调节依据写进句子。先按特征和预测在哪一步汇合分早期、晚期、混合融合，再按怎样调节强弱模态比较梯度干预和额外网络。最后换到子网络优化，按前向裁剪还是反向屏蔽区分两类办法。 |
| [02 BEM](related/02.md) | 2 | 17 | [引言 2.2 与综述 1.3](../assets/related-work.html#02/1.3~compare) | 先分可用信息，再写适应动作。先在测试时适应里按是否保留历史信息挑出单样本后重置的工作，再沿 CLIP 提示学习追到零样本和部分标注的多标签任务。两段合起来限定测试时可用什么信息、一次处理多少样本。 |
| [03 SPCP](related/03.md) | 2 | 15 | [引言 2.6 与综述 2.7](../assets/related-work.html#03/2.7~compare) | 同一种约束落在哪个量上。第 5 节在实验之后，按介入时点分后处理与训练时正则。前者从输出打分走到调整激活，后者从引入异常样本转到给已有模型加约束。两个段末分别说本文能和谁合用、解决近邻遗漏的什么问题。 |
| [04 ANGA](related/04.md) | 2 | 13 | [引言 2.5 与综述 1.6](../assets/related-work.html#04/1.6~compare) | 把上位类展开成输入和来源。第一段按缺失信息怎样处理分三路，从共享语义、迁移预训练知识到重建缺失模态。第二段把重建引出的失衡放回完整与不完整两种设置，比较优化中失去平衡的是不同模态还是两组样本。 |
| [05 PAF](related/05.md) | 2 | 15 | [引言 2.4 与综述 2.6](../assets/related-work.html#05/2.6~compare) | 把新增一类写成目标构造。先按怎样利用无标签数据区分一致性正则与伪标签，再按未知类能否进入无标签池转向开放集。第二段沿着怎样决定样本去留，从交替打分与选样讲到学习判别边界、构造额外类别。 |
| [06 LFM](related/06.md) | 2 | 20 | [引言 3.4 与综述 2.8](../assets/related-work.html#06/2.8~compare) | 把辅助网络写成信息流向。先按各模态在哪里融合分早期、晚期与混合三类，再问各模态能否充分参与训练，转向调节学习速度和引入辅助网络两种补救。 |
| [07 AOE](related/07.md) | 3 | 17 | [引言 2.6 与综述 2.3](../assets/related-work.html#07/2.3~compare) | 先分样本从哪里来，再分标签怎么给。由推断打分与训练正则转向引入离群样本，先比较怎样得到这些样本，再审视给它们什么标签。第二小节沿温度如何改变分布尖锐程度，追到离群标签校准。 |
| [08 ADTE](related/08.md) | 3 | 17 | [引言 2.4 与综述 3.3](../assets/related-work.html#08/3.3~compare) | 给第二条技术线一个明确用途。先限定测试时适应的设置与操作，再追两条技术线。熵最小化说明为何要换不确定性度量，长尾学习里的 logit 调整说明逐类参数能从哪里估计。 |
| [09 TCMax](related/09.md) | 2 | 18 | [引言 2.7 与综述 1.10](../assets/related-work.html#09/1.10~compare) | 同一方法在两处换观察尺度。第一段按训练目标组织，先调联合训练的梯度，再加入单模态目标。第二段按参与度量的变量数推进，从两变量互信息、神经估计与 InfoNCE 转到多变量总相关。 |
| [10 PSKD](related/10.md) | 3 | 23 | [引言 2.7 与综述 3.7](../assets/related-work.html#10/3.7~compare) | 同一网络的教师来自哪里。先按改变分数还是改变模型分组，训练阶段再看是否引入真实离群样本。转到知识蒸馏后，分别按传递的内容和师生所在层次或训练时点组织。 |
| [11 GR-LoRA](related/11.md) | 2 | 19 | [引言 2.2 与综述 2.6](../assets/related-work.html#11/2.6~compare) | 把外领域读数映到本任务。先按可训练参数以何种结构接入预训练模型，分提示、适配器与 LoRA。再按推断打分和训练正则两路讲分布外检测，每一路都接回增量学习如何选对模块。 |
| [12 BSS](related/12.md) | 2 | 18 | [引言 2.2 与综述 1.4](../assets/related-work.html#12/1.4~compare) | 让每个算法读一个具体信号。先看解决模态失衡时改动什么，从调节各模态的优化到增加辅助模块，再转到安排训练顺序。沿样本选择这条线，比较课程学习按难度排、噪声标签学习按洁净度选，最后换成按模态平衡度排。 |
| [13 IGM](related/13.md) | 3 | 14 | [引言 3.7 与综述 3.7](../assets/related-work.html#13/3.7~compare) | 技术先例只背负实际做过的事。先按模态失衡时调梯度还是加辅助网络分组，再改看参数是否同时更新，转到 MLA 的交替学习。第二条线围绕损失曲面，先解释 SAM 同时控制哪两个量，再举半监督应用。 |
| [14 IPRM](related/14.md) | 4 | 19 | [引言 4.2 与综述 4.5](../assets/related-work.html#14/4.5~compare) | 保留动作，改变作用位置。围绕融合收益未实现，先分理论解释和算法干预。理论从总体风险走到训练竞争，算法按梯度、学习率、逐元素更新和交替学习展开。另起 Mixup 一节，从输入、隐层走到跨模态融合空间。 |
| [15 NISP](related/15.md) | 2 | 13 | [引言 2.1 与综述 1.6](../assets/related-work.html#15/1.6~compare) | 同一流程具体更新谁。用两个条件交叉比较测试时适应方法，先看有没有处理分布外样本，再看是否借助视觉语言模型。两项都做的 AdaND 仍依赖伪标签，第二节回到模型本身，解释零样本能力从何而来。 |
| [16 IntS²](related/16.md) | 1 | 12 | [引言 2.6 与综述 1.10](../assets/related-work.html#16/1.10~compare) | 让最近邻留在评析之前。全节只有一个自然段，从免微调的 Continual-CLIP 出发，按预训练表征在何处适配分成视觉、文本和跨模态关系三支。最后一支再分目标约束和统计投影，只追问跨任务累积的后果。 |
| [17 ITP](related/17.md) | 4 | 21 | [引言 3.3 与综述 3.2](../assets/related-work.html#17/3.2~compare) | 区分先验筛选与当下贡献。先按检测时改动的对象分为打分、权重稀疏化和激活校正。打分再按信号来源细分，由输出受哪些参数影响转到剪枝，最后用激活异常和参数异常的粒度差别限定本文位置。 |
| [18 MDCEE](related/18.md) | 2 | 16 | [引言 2.2 与综述 1.5](../assets/related-work.html#18/1.5~compare) | 给同一方法换一个相邻参照。先在开放集半监督学习内部按模型怎样处理未标注样本组织，再转入视觉语言底座的预训练与下游适配。两条线在类别文本能否区分近邻未知类上相交。 |
| [19 AUG](related/19.md) | 5 | 19 | [引言 3.4 与综述 2.6](../assets/related-work.html#19/2.6~compare) | 把路间交互写成具体机制。先按干预对象分成调节各路学习进度与加强路间交互，提炼两者共同作用于学习过程。再单列提升法，按后一轮把注意力放在哪里区分样本重加权与损失负梯度。 |
| [20 图文检索](related/20.md) | 2 | 15 | [引言 2.3 与综述 1.3](../assets/related-work.html#20/1.3~compare) | 拆开一长串不同层次的例子。先按图文信息何时交互，比较分别编码后匹配和联合交互两条路线。再换到模态不平衡，说明分类中的互补与检索中的对应为何要求不同。 |
| [21 TAI++](related/21.md) | 5 | 21 | [引言 2.5 与综述 4.3](../assets/related-work.html#21/4.3~compare) | 同一近邻先写前提再写实现。第一节沿标注缺在哪里区分部分标签和零或少样本，再在每种条件下选例。第二节沿提示学习使用哪种输入推进到图文提示与纯文本训练。 |
| [22 TaAM-CPT](related/22.md) | 4 | 16 | [引言 3.4 与综述 4.5](../assets/related-work.html#22/4.5~compare) | 生成什么与学习什么分开写。先按视频、图像、音频三个任务平行展开，各自交代输入难点与技术响应。再按提示训练所需的数据组织跨模态路线，最后对照文本生成和伪视觉提示的分工。 |

### 统计和使用边界

- 基于 22 份组内 PDF 的独立 Related Work 正文。按原文阅读顺序收录 60 个自然段、382 个原句，内置 29 个原版页面。SPCP 的第 5 节位于实验之后。保留兼作主语的加粗段内标题，独立标题、页眉页脚、插图和书目不计入正文。跨页句沿用起始页，页码从 PDF 首页起算。清理换行、连字和断词，数学字符按可读形式呈现。原文语病及个别待核事实保留在原文列，不能作为新稿事实依据。
- 依据句子在原段中的主要职责标为定位 45、分类 38、概括 62、代表 132、衔接 40、评析 48、本文定位 17。一句可能兼具多项作用。132 为以代表作为主要功能的句子数，含并列工作和补述句，不等同于 132 篇独立文献。
- 除去方括号引文和含年份的圆括号后，按英文与数字词计数，词内连字符与撇号连续计。全部句长中位数 18 词，中间一半约 14–23 词。代表句中位数 19 词，中间一半约 15–25 词。短句留给分组、换对象和明确结论，复杂句用于配准两个平行关系或接起依据与动作。数据用于体会节奏，不能代替句间推理。
- 原文写法有单段、并列话题、双小节与更多小节。引言的“第二段”指讲解法路线的功能段，有些原稿分散在多个自然段。读原文先按功能定位，写新稿依照作者要求维持四段式引言、领域主线与按需补充的技术线。
