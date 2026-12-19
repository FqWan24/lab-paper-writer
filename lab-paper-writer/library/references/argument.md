# 选出让审稿人愿意推荐这篇论文的主张

第一阶段先[核查前人结论并深挖 insight](insight.md)，再[设计动机实验](motivation.md)。按[构思与带练](coaching.md)用中文讨论选题，只挑一个最需要练习的判断。英文段落在用户确定主线后再写。

## 同一份报告，换三种讲法

先理解方法，再分别想象熟悉领域的读者看完摘要会怎样复述它。用一句话说清这项工作给领域增加了哪一个判断或哪一种能力。让最有竞争力的两种解释正面交锋，主动舍掉能套给很多方法的那个。下面以组内 LFM 为例。

**报告内容。** 音视频联合分类，加一个跨模态配对目标，动态调整它与分类目标的权重。另有一组标签平滑的动机实验。

| 候选主线 | 审稿人读完后最容易追问的事 | 取舍 |
|---|---|---|
| 动态加权效果更好 | 很多工作都可以调权重，为什么偏偏要调这两个目标？ | 降到方法。说明什么时候更依赖哪一种监督 |
| 两支差距越小，联合分类未必越好 | 同时削弱两支当然可以缩小差距。这和你引入配对学习有什么关系？ | 放在动机。它说明需要保住判别能力 |
| 同一类别标签对两支的学习难度不同，而同一事件自带一种不要求先识别类别的配对监督 | 难度不同为何不直接给弱支更大的梯度？ | 主打这一条。调梯度能改变学习力度，配对则给出了另一件可学的事。分类目标保留判别方向，动态权重才有了具体职责 |

**把第三条写成读者能想象的情形。** 比如一段演奏视频，画面里能直接看到乐器，声音却可能混着人声。调大音频支路的梯度，要求它回答的仍是“这是什么乐器”。同一视频里还有一个现成的问题，“哪段声音和这幅画面来自同一事件？”这是直觉示例，具体实验另按稿件报告。

> Modulating the gradient changes how strongly each modality is encouraged to predict the class label. Yet both branches still rely on the same class label, even when one modality alone suffices to predict it. An audio clip and its accompanying video provide a second source of supervision through their correspondence. We exploit this correspondence to train both branches while retaining the class labels for discrimination.

这段的重点在于把研究对象从学习速度推到监督来源。把这层关系讲清后，才值得解释固定比例的局限和动态权重如何实现。若原稿没有后者的额外依据，将它留在方法节。正式写作时，比较对象限定为仅对分类梯度做调节的工作，并核对已有利用配对监督的最近邻。若近邻也用了配对目标，继续解释本文利用两种监督的目的和分配规则有何实质差异。

## 两种同样有力的故事，不靠消融开场

**GR-LoRA，认同前人的约束，改变它的适用范围。** “缓解稳定性和可塑性的矛盾”适合介绍领域。“增加一个 LoRA 分支”容易被理解成增加容量。最值得写的是，**投影约束了哪些更新能写进共享参数，也舍去了当前任务的一个下降方向。这里讨论投影确实移除了非零梯度分量的情形。** 由此既能解释为何保留投影，又能解释新增分支具体接收什么。审稿人最可能问，新分支岂不又带回了任务选择问题？正面承认这项代价，顺势交代测试时任务身份未知为何需要错配抑制。这段可以直接从更新规则写出。

> Orthogonal projection restricts shared updates to protect earlier tasks. However, whenever it removes a nonzero component of the current gradient, it also discards a descent direction for the current task loss. We therefore keep the projection constraint on the shared update and redirect the excluded component to a branch dedicated to the current task.

**AOE，用一个例子拆开两个原先绑在一起的决定。** “学习更合适的温度”容易让审稿人以为是在做常规校准。更强的主张是，**拒绝把校车分到任一已知类，仍然允许它比猫更像卡车。** 低置信度和对所有类别同等相似是两种要求。均匀目标把两者绑在一起，这才值得讨论怎样给异常样本分配训练标签。此时再说温度，读者知道它调节什么，也理解为何推理时无需保留它。

> A school bus should be rejected by a classifier trained to recognize cats, dogs, and trucks. Yet a school bus shares more visual features with a truck than with either animal. A uniform training target discards this distinction. We soften the targets assigned to auxiliary outliers while preserving the relative preferences among known classes.

## 推荐前和定稿前，替最熟悉这个方向的审稿人读一遍

- **这件事有什么后果？** 把“现有方法忽略了 X”写到“不考虑 X 时，什么情况下会做错哪一个决定”。如果后果只剩少了一个模块，问题还在实现层。
- **最接近的工作已经解决了吗？** 区分工具来源与目标任务的直接近邻，写清它们各自做到了哪一步。已有技术进入新领域时，按[跨领域案例](coaching.md)定位新认识。已知发现放到前文，贡献从读者还不能由该工作得出的第一句开始。PSKD 可承认中间模型更会拒识，接着问能否利用早期模型的不确定性指导后续分类学习。
- **这个故事能推到我们的方法吗？** 换一个普通的替代方案试读。若提高容量、换损失、加正则都能顺畅接上，正文还欠一句能解释某个具体设计的 insight。设计原则可以容纳多种实现，交代选择本文实现的理由即可。
- **哪项事实会迫使我改口？** 回到报告，检查最相关的结果与反例。结果可以推翻最吸引人的故事。若事实只支持一个较窄但重要的结论，把适用条件写到主张里。不要用组件涨幅代替这一步。

选定后，用同一个对象串起全文。标题给出最值得记住的改变，摘要交代它解开了什么难题，第二段让前人的选择成立，第三段改变读者的一个判断，方法第一步兑现这个判断，实验检验承诺。写稿时把候选比较和虚拟审稿人的措辞留在稿外。

## 第一段与第二段

**先写为什么研究这项任务，再写什么算成功。** 按[从发现倒推整篇论文](structure.md)，从真实需求落到模型要做的决定与错误代价。后文若要谈“稳定与可塑性”，这里就让读者知道旧类要记住、新类要学会。开放集半监督写到错误伪标签如何进入训练，便已为下一段选择筛选策略铺好路。

**第二段要让目标路线成为有理由的选择。** 先按[领域原论文](field.md)核对关键工作。先总述实现目标的路径，再选下列推进方式。每类用核心思想加半句具体局限，把剩下的困难交给下一类。最后一类留在它能做好的那件事上，再由第三段揭示值得追问的地方。

1. **多一种可用信息。** 后处理能从冻结模型读出分数。训练正则可以直接改变表示。若训练时还可见辅助离群样本，就能直接规定模型对它们的响应。AOE 选 OE 的真正理由是有了给异常样本设计监督的机会。
2. **换一个解决问题的位置。** 提示池选择可能错配，补齐原型又需估计历史类在新空间的位置。若从更新发生时就约束干扰，会留下哪些有用的方向？GR-LoRA 落在投影。小模型与大模型是骨干区别，Prompt 与 LoRA 是参数化区别，选择与投影是决策区别。用预训练模型解决了什么、还得决定什么，把几层连接起来。
3. **看似不同的做法共用一步。** TPT 更新提示，ZERO 聚合预测，但两者都先筛增强视图。ADTE 可以直接讨论哪些视图会被选中。共同点找得准，后面只需改一个环节就能与多个方法对话。
4. **把上一种补救推到极致。** 人工视觉标注昂贵，改用文本。文本难收集，再用生成描述。等这些成本都拿掉，视觉信号的学习仍在哪里发生？TAI++ 先解决读者最容易想到的替代方案，才介绍伪视觉提示。

## However 后面怎样把观点说实

先看[组内原句及衔接](however.md)，再看[完整引言逐句示范](sentences.md)。先找上一句交来的对象。若这个操作直接引出错误，连写问题与后果。若要从某个统计量走到任务错误，保留中间判断，宁可分两句。后果可以是伪标签出错、误接收、丢失有用证据或某一步已来不及干预。实验数据是支持这种判断的证据。

**首句给判断，下一句给证据，再下一步解释为什么必须处理。** 核心转折直接陈述一个经得起复核的命题。不要写“可能存在问题”，也不要把观点藏在 “It remains unclear whether …” 或 “We ask whether …” 后面。把限定放在对象、条件和比较范围上。具体写哪句话，取决于已经掌握哪一层证据。

- **有直接对照，写有方向的发现。** 比较同一对象相对什么参照，在什么条件下出现哪种反差。比如 04 ANGA，先说联合训练中哪组损失更大，随后用两组各自的独训参照解释图。图没有单独证明梯度冲突是原因。
- **有共同规则，写规则留下的确定限制。** 比如 14 IPRM，只有一次融合且权重依赖融合结果时，计算出的权重来不及改变产生本批损失的那次预测。这个结论由计算顺序直接推出。
- **有反例，写哪个保证不成立。** 比如两支给出相同的错误答案，足以说明预测一致不保证预测正确。即使不知道这类错误有多常见，仍能确定前一个判据缺了什么。
- **只有假说，先换命题。** 若报告只说用了两种样本联合训练，别先断言哪组吃亏。若已知训练只优化混合损失，可以指出混合损失下降不保证每组损失都下降。没有可核实的前提时，先在讨论中说明缺哪项证据，拟议实验不能写成发现。

**用同一材料示范从犹豫到准确。** “Joint training may hurt complete pairs.” 既没说受损相对谁，也没抓住反常之处。有分组实测后，写成下面两句。

> However, when 70% of the text is missing, joint training hurts complete pairs more than reconstructed pairs. Figure 1(c) shows the drop in AUROC for each group relative to training on that group alone.

第二句交代比较口径。第一句已经独立告诉读者哪一组反而损失更大。不要用 inevitably、always 或 universally 扩大范围。避免把明确的发现弱化成猜测，也要让机制解释保持应有的证据强度。

## However 后面的问题怎样定大小

先把主语换成“采用这一步的方法”，再限定它成立的条件。能列举代表作，能指出哪类例外不属于它，这个主语才有辨识力。观察和证据另行判断。一个基线足以展示一个确切现象，共享公式可以解释为什么同一机制值得更广泛地研究。

| 只能当背景 | 能支撑全文的争点 | 留给实现 |
|---|---|---|
| OOD 过度自信 | 使用统一均匀目标的 OE 将降低置信度和抹平类间关系绑在一起 | 可学习温度 |
| 连续学习会遗忘 | 共享投影排除的方向仍可能承载新任务所需的信息 | 增加一对低秩矩阵 |
| 多模态失衡 | 以整支为单位做调节时，分支内所有参数获得同等比例的更新 | 掩码的采样比例 |
| 多标签识别困难 | 同图中最高分正类的分数升高，其他正类的分数反而降低 | 估计每个视图的 k |

**写作时把上一段最成功的对象放回主语位置。** 用名词短语明确承接，用谓语点出它原来同时做了哪两件事。比较下面两种跨段衔接。

> Assigning uniform targets to auxiliary outliers discourages confident predictions over known classes. However, the same target also removes any distinction between the classes that an outlier resembles and those with which it shares few attributes.

> A shared projection captures visual–textual associations that recur across tasks. However, as more tasks enter the estimate, the shared projection retains a smaller fraction of the reference task’s cross-modal correlation energy.

前例直接写目标分布的性质，后例写固定任务实测的总体趋势。后者的参照是同一任务，读数是相关能量保留率。它不等于准确率，也不能独自证明可塑性下降。

## 互换检查 · 把两个解法接到对方的动机后面

要区分的是**读者认为需要改的那个决定**。首段任务背景和一类方法的共同局限可以共享。检查时从第二段末句读到第三段的设计要求，别硬让每一句都独一无二。先不看下文的方法名、缩写、模块、数据集或成绩。

下面根据组内 BSS 和 IPRM 重写。两篇都可以接在 “Existing approaches overlook the temporal dynamics of modality imbalance.” 后面。这句话只给出了时间这个主题。读者还不知道是哪些时间点、哪个决定、错过了会怎样。

**BSS · 在第一批梯度产生之前。**

> Gradient modulation adjusts how much each branch learns from a given batch. With random shuffling, however, the order in which balanced and imbalanced pairs enter training is left to chance. On Twitter2015, presenting balanced pairs first improves accuracy over random shuffling, whereas reversing the order reduces it.

需要控制的是**模型早期接触哪些训练对**。可以在这里接上图 1(b) 中相同打分准则下正序和逆序的比较。换成“在同一批上重新融合”，本批有哪些样本依然由原来的抽样过程决定。不要把随机打乱写成必然导致偏斜。

**IPRM · 在同一批的两次计算之间。**

> Some methods estimate the relative strength of the modalities from the fused prediction. With a single fusion pass, however, the estimate arrives too late to change the very prediction used to compute the loss on that batch.

需要改变的是**本批测得的强度能否用来校正产生本批损失的融合预测**。换成“让均衡样本先出场”，估计值仍要等到融合完成后才可用。这里若把 prediction 写成 update 就放宽过头了，测量仍可能赶得上本批反向传播。

**修订原则。** 互换后若连要改变的决定都说不清，先修最早缺失的那层推理。把“缺乏动态性”换成“谁在什么时候得到什么信息，哪一个决定已经做完”。把“忽略细粒度信息”换成“谁把哪两个本应分开的对象作了同样处理，导致哪项判断受影响”。补上术语、方法名或“没有使用我们的模块”不能修复推理。若两篇确实解决同一个具体问题，就在方法过渡处解释本文保留了什么、付出什么、为何适合当前约束。允许多种实现满足同一原则。跨领域工作还可以反过来检验，保持工具不变，换回原任务。若换回去已无法解释新问题中的操作对象、使用时点或判断标准，就把这层区别写透。

## 第三段要追到什么程度

**追到读者知道目标任务需要保留什么、改变什么，以及本文为什么适合。** 连读第二段末句和第三段，划出前人原作已经给过答案的句子。把这些句子留作前提，找到第一句仍需要本文回答的判断。若这句话还只能引出一个更简单的补救，回到[两端推理](insight.md)找遗漏。若再追只能猜没有测过的内部原因，把已经成立的设计判断写实就够了。

第二段讲足前人选择的合理性。第三段首句直陈它在特定条件下无法区分的两件事，或无法兼顾的两项要求。图中比较解释这项判断，把结果推到任务后果，末句明确必须解决的问题。读者应当能顺着这条推理想到本文的核心操作。当多种方案都具备所需性质时，选出最能解释本稿设计的那个理由，其他方案的比较留给相关工作或实验。

**选择最短、最有说服力的论据。** 目标本身就能推出的性质，用例子或公式讲清楚。依赖数据分布的现象，给出真实观测与参照。涉及新能力时，写清原有输入或预算下哪一步做不到、现在靠什么做得到。引言中值得保留的实验应能改变读者对问题的理解。普通组件消融留在实验节。

### 示例一 · 极端条件排除了直接修补

LFM 第 2 页图 1。只看中间条件，读者可能选择继续降低类别监督。加上极端条件，结论会变。

> The smallest gap between modalities coincides with the lowest joint accuracy in our label-smoothing experiment. As illustrated in Fig. 1, reducing the weight of one-hot labels on KineticsSounds narrows the accuracy gap between the audio and video branches while slightly improving joint accuracy. With uniform targets alone, the gap falls to just 2.13 percentage points, yet joint accuracy drops to 24.64%. A smaller gap alone therefore gives no assurance of better joint recognition. We seek a signal that both branches can learn from while retaining class supervision.

这段只说明更激进地平滑标签有代价。接回本页开头的配对监督，才能解释本文如何让两支在类别之外学到东西。引言可以只写现象的方向，数值留在图中。

### 示例二 · 连写第二段、第三段与方法开头

以 ANGA 第 1 页图 1(c) 和第 2 页为依据重写。假设收到的报告只有“检索补全、梯度对齐、动态提示”三个模块和原稿的实验。先定一个有选择性的主张，**高缺失率下，训练中最需要保护的恰恰是那些没有缺失的样本。** 这是设计动机。描述观察时写明实际测过的条件。以下示范省略引文，写正式稿时按原始文献补在相应方法后。

> Approaches to incomplete multimodal learning differ in how they compensate for missing information. One option is to learn a representation shared across modalities. A representation limited to shared information, however, excludes cues unique to the missing modality. A learned prompt can supply a prior for that modality, but a fixed prompt provides the same context for every input. Retrieval offers a way to recover instance-specific cues. Given an image with missing text, for example, we can retrieve descriptions of similar images and train on the reconstructed pairs alongside the complete ones.

> However, when 70% of the text is missing, joint training reduces AUROC more for complete pairs than for reconstructed pairs. We train RAGPT on HateMemes using the two subsets either jointly or separately. In Fig. 1(c), each subset is compared with its own performance under separate training. Reconstructed pairs remain close to their reference, whereas complete pairs fall well below theirs. This larger shortfall on the original image–text pairs highlights the need to preserve what the model learns from authentic associations as more reconstructed pairs enter training.

> We use the complete pairs to guide the direction of the joint update. Their original image–text associations make them a natural reference, yet few such pairs remain at high missing rates. We therefore start with the complete pairs and progressively add reconstructed pairs with low prediction entropy. Together, these pairs define the reference gradient in our Anchor-Guided Gradient Alignment (ANGA) framework.

**第二段最后半句不能删。** alongside the complete ones 让重建的成功引出一个新的训练条件，两组样本现在共用更新。**第三段先把受损方说出来，再分两层比较。** 组内先比联合与独训，组间再比各自差了多少。若只比较两组的绝对分数，读者还可以归因于样本难度。**方法开头让同一组样本换角色。** 真实配对使完整组成为天然参照，样本稀少又使这个参照需要扩充。第一句解决方向，第三句解决数量。

**如果手上还没有图 1(c)，怎样想到它？** 检索让原本缺失的样本也能参与学习。缺失率升高时，它们反而成为多数。先问一个容易漏掉的问题，加入这些训练数据以后，原本信息齐全的少数样本是否仍能学到原来的水平？保留旧检索方法和固定的库，按同一缺失划分做联合训练与两组各自独训，横轴分组，纵轴读各自 AUROC 的变化。若完整组损失更大，保护它的学习才值得放在第三段。若损失集中在补全组，优先调查检索内容与目标的匹配程度。这个对照能定位受损方，梯度如何影响更新还要另看直接证据。等范数缩放与方向校正的比较能检验解法，却回答不了谁先受损。

**再写下一节。** 梯度对齐即使完全成功，也无法凭空找回原本缺失的描述。这时再引入语义适配器，复用第二段已经交代的检索邻居。若在引言第一句就概括为“重建存在噪声”，读者只能猜到要改检索，猜不到为何本文最重要的操作发生在参数更新时。

### 示例三 · 第一次答案带来第二个问题

NISP 的第一处发现足以提出更好的阈值。继续看图 1c，适应初期有收益，后期反而退化。将样本按伪标签正误拆开，图 6 把动态变化落到对错误监督的拟合。更完整的命题是“筛选错误还会改变接下来的学习”。这时抗噪目标和阈值才有共同的理由。

### 只有方法与主表时

先按[动机实验](motivation.md)给出最值得验证的判断和一项能改变选题的比较。若信息约束本身就能判别，用公式、时间线或最小反例把它展示出来。IPRM 从计算次序推出同批重算的价值，TCMax 在方法开头用一个极端情形解释联合目标的不足，TaAM-CPT 从扩展一次要重做的工作引出共享接口。主表能说明收益的范围，单凭总分无法声称某个子集受损。尚未验证的预期留在讨论里。

## 过渡到贡献

首句回答上一段，随后介绍核心操作。让核心操作留下的困难引出配套机制。最后以实测结果回应开篇目标。有两项要求时，分别核对收益与代价。新认识归入第三段，第四段连写两项设计并用关键实证收束，默认不再分项重复。
