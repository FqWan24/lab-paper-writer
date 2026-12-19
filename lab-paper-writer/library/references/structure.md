# 第一阶段就把整篇论文想通

先读[22 篇原稿的逐句写法](intro-guide.md)，按任务选择两篇对读，再把本稿的发现倒推到开头。下方连写示范只提供一种可能的安排。

## 从第三段倒推，再顺着读者的理解写

技术报告通常从“怎么做”开始。先找出最值得说的发现及其最强备选，给每条讲法做下面的推演。先按 3 → 1 → 2 → 3 → 4 → 实验想，首轮讨论按 1 → 2 → 3 → 4 讲。四点只交代本稿判断，动机实验嵌在第三点。确认主线后才写英文。

1. **从发现问后果。** 暂时遮住图名、方法名和总分。哪种方法原本有理由期待什么？哪组对象在什么条件下偏离了它？如果沿用原决定，模型在哪一步会做错什么，任务中的谁因此受损？逐步走到一个任务行为。中间每一跳分清定义、实测结果、合理解释和待验预测。
2. **从后果选背景。** 先把报告中用来验证的应用还原成一般任务和适用条件，按[任务范围对照](abstract-guide.md)区分任务、验证对象与实现。对同行而言，为什么需要这项任务？在相同条件下，什么才算完成得好？把上一步可能受损的能力放在这个自然目标里。拿掉本文后首段依然要成立。把具体异常提前到首段、把一种模型的偏差拔高成整个领域的失败，都会使第二段失去作用。
3. **倒找第二段的最后一句。** 先找第三段要审视的那一类方法。它凭什么值得选？前一类已经解决什么，仍缺哪项信息、权限、时机或能力，这一类恰好补上？回推到首段，再按正序写。共同决定属于一类方法，图里的具体方法可以只是一个观察窗口。用[原论文](insight.md)核对归类和例外。
4. **让第三段开头先有观点。** 把最有分量的判断写在图前，主语沿用第二段末的对象。再给图中的旧方法、条件、参照与反常结果，说清它排除了哪种直觉，末句回到首段目标，推出具体的解决要求。暂时拿掉方法名，读者仍应猜得出该干预哪个决定。已有分析足够时用推导、时间顺序或反例代替图。只有假设时先找已经成立的前提，明确指出现有决定无法区分什么。按[核心转折写法](argument.md)把未证解释留在后文，另给作者[拟议对照](motivation.md)。
5. **先想怎样收尾，再选故事。** 用第四段第一句回答第三段末句。让两项设计分别承担这个答案不可缺少的工作。往后找一项最能区分两种讲法的结果，解释为什么它验证了开篇关心的能力。现有实验只测到任务收益时，保留收益与未证解释的区别。别让容易写的消融排序替作者选题。

如果倒推后只剩“影响最终性能”，继续问一个具体错误。若出现两项目标，可以出现哪种**一好一坏**的结果？若只有单一目标，在什么条件下原指标会掩盖失败？哪项直接读数能揭开它？用这个问题决定下一项比较。

| 组内发现 | 中间缺的那一步 | 首段应立住的任务与实验回应 |
|---|---|---|
| 多模态 LFM，分支差距更小 | 两支都学不会类别时差距也能很小。缩小差距可能丢掉融合需要的类别信息 | 声画互补要改善联合识别，也要让各分支学到可用的类别线索。并读两支及融合结果 |
| 持续学习 IntS²，固定任务的相关能量保留率下降 | 淡化某一任务特有的图文关系，可能使只靠这种关系区分的类别更难匹配。能量曲线本身没有测新类学习速度 | 旧类仍能分清，新类也能学会。分别核对旧类保留与新类习得，只有总体精度就把结论限于总体识别 |
| OOD 检测 ITP，已入选权重偶发高响应 | 它推高某一已知类得分，可能让陌生输入越过接收阈值 | 需要放行已知输入又挡住异常。在固定已知样本通过率下看误接收率，再看分数哪一端改变 |
| 图文检索，匹配召回和单模态排名反向变动 | 与描述匹配的视觉特征不一定保留图像间的细微差别 | 按实际用途交代要保留的邻域。跨模态检索与单模态结构分别评估，不混算成一个收益 |

## 第二段的每个半句都要有下文

总句先点明**已有方法试图怎样实现第一段的目标**，给读者一条比较线索。分述每类时先肯定其核心做法，把一个具体边界压进同句后半或紧邻分句，再用同一对象引出下一类。用动词写清“算分、改表征、提供监督”分别动了哪里。讲到最后一类，让读者真正理解为何值得用它。它最值得追究的矛盾留给第三段首句。

**逐次补足。** 07 AOE 有辅助异常可用，问题落在监督。下段为新写示范，省略引文。读完应能准确指出三次变化涉及模型参数、训练样本和标签。

> Existing OOD detectors differ in how they separate unfamiliar inputs from known classes. Post-hoc scores exploit the outputs of a trained classifier but leave its representations fixed. Training-time regularization can reshape these representations, although objectives based solely on known classes provide no examples of what to reject. When auxiliary outliers are available, outlier exposure supplies this missing supervision by encouraging low confidence across known classes, often through a uniform target.

第三段才问均匀目标是否连类别间有用的相对关系也一起抹平。若换成只允许使用已训练分类器的 17 ITP，第一类的“固定参数”反而是优势。见下文。**同一条技术事实在不同稿件里承担不同的论证作用。**

**并行后汇合。** 16 IntS² 的两端各有贡献。让各自边界指向同一个关系，避免暗示文本增强是为了修补视觉适配，或声称所有单端适配都一定导致漂移。

> CLIP-based incremental learners adapt the representations used to match images to an expanding set of classes. Visual adapters refine image features for new tasks while leaving class descriptions unchanged. Text enrichment improves class prototypes but does not directly control how image features move relative to them. As the two representations drift at different rates, their correspondence can deteriorate. To preserve this correspondence, recent methods constrain cross-modal relations or accumulate image–text statistics across tasks to estimate a shared projection.

第三段只审视累计投影。若接下来分析所有视觉适配方法，就扩大了证据范围。另有几类方法直接共享前端时，如 08 ADTE，交代各自如何使用视图，再揭示二者都依赖低熵筛选。没有真实递进便不写成先后替代。

**检查第三段末句有没有越过一层。** 如果末句已经写出本方法的名称、算法或“我们可以试试某技术”，退回到读者能由图中结果推出的具体要求。下一段再说为什么本文用这项技术满足它。比如多个行序都满足版面约束，分数却选错了注释对应的正文。沿用“可以用语言模型”会跳过关键判断。先说明恢复注释所指的正文，需要在版面都合法时区分哪种挂接更符合文意。第四段才能顺势给不同挂接后的整段文本打分。若证据只否定了一种局部规则，必要性限定在这种规则仍分不清的情形，不声称所有其他技术都无效。

**成文前试删。** 删掉某一类的半句局限，下一类为什么出现还一样清楚吗？如果一样，换成真正改变选择的边界或合并两类。若下一句仍需凭空补一个新目标，回查原作和设定。逐类核对后，再把篇名、年份和连接词遮住读一次。

## 贯穿示范 · 一个入选权重怎样决定后面五处写法

根据 17 ITP 第 1–6 页、图 1–3、表 2–3 重新组织。[原文](introductions/17.md)的第三段前三句仍在讲前人，第四句才借图 1 提出判断。这里把路线移到第二段，让第三段直接亮出判断。以下为确认后的英文写法示范，示例省略文献标注，正式稿应引用核实过的原作。

这份示范的引言、相关工作、方法和实验共 33 句，可看[逐句带练版](sentences.md)，左列逐句列出英文，右侧解释承接、用词与读者下一步需要知道的事。

### Introduction

> A classifier deployed in an open environment may encounter objects outside its training categories. Assigning such an object to a familiar class with high confidence makes it difficult for a downstream system to recognize that the prediction is unreliable. Out-of-distribution (OOD) detection addresses this problem by rejecting unfamiliar inputs while retaining in-distribution (ID) samples for classification.
>
> Existing detectors differ in where they intervene to separate ID and OOD inputs. Training-time methods shape the classifier for this purpose but require access to the training process. Post-hoc methods can instead score the outputs of a deployed model, although these outputs already reflect contributions from redundant parameters. To reduce their influence, contribution-based pruning retains the weights that contribute most to predictions on ID data. This selection provides a compact set of weights for scoring subsequent inputs.
>
> However, some OOD inputs elicit unusually large responses from the very weights retained for their contributions to ID predictions. Figure 1 illustrates this behavior for weight 287 in the airplane classifier of a DenseNet-101 trained on CIFAR-10. Although selected for its contribution to airplane predictions, this weight occasionally responds to texture images with contributions rarely observed on airplanes. By raising the airplane logit, these responses make the texture images look more like ID inputs to the detector. Rejecting these inputs while retaining useful evidence for known classes therefore requires assessing when a selected weight provides credible evidence for the current prediction.
>
> We propose Instance-Aware Test Pruning (ITP), which uses class-specific contribution statistics to decide both which weights to retain and when to suppress them. We first remove weights with low mean contributions to their respective classes. For each test input, we then compare the contribution of each retained weight with its own ID distribution and suppress unusually large contributions before scoring the input. On ImageNet-1k with ResNet-50, this second step reduces the mean false positive rate across four OOD datasets from 33.96% to 22.51% at a fixed ID acceptance rate of 95%.

第三段首句承接的是保留下来的权重。图回答它何时反常，下一句把贡献值推到误接收，末句才有资格提出按当前输入复查。第四段最后一句给定 95% 的通过率，使“如何拒识”有了公平参照。图 1 的单个权重只作示例，表 3 的模型和数据条件另行交代。

### Related Work 中的一段

> Post-hoc detectors can either read the output of a fixed classifier or modify which weights contribute to it. MSP uses the highest softmax probability as a measure of confidence. The energy score aggregates evidence across class logits, which can still reflect the influence of redundant weights. DICE reduces this influence by selecting weights according to their contributions on ID data. LINe uses Shapley values to refine the selection of weights and neurons. For a weight that survives selection, we further examine whether its contribution on the current input is typical of its ID class.

只展开引言里和本文最接近的两类。代表作每篇一句，前半说明各自依据，后半转向共同未决问题。其他路线按同样关系展开。若有独立技术线，例如 07 AOE 的温度缩放，第二部分要比较以往推理时校准哪个预测、本文训练时借它为谁造监督。

### Method 中两部分的交界

> For each weight connecting feature i to class j, we estimate the mean and standard deviation of its contribution using training examples from class j. Ranking the weights by their mean contributions gives a fixed mask that removes weights with little support for their classes. The mask identifies which weights to retain across inputs, but assigns the same decision to an airplane and a texture image.
>
> To distinguish these inputs, we standardize each retained weight’s current contribution using the class-specific statistics estimated above. A large positive deviation indicates that the weight contributes more to the class score than it typically does on examples of that class. We suppress contributions above the chosen threshold for this input and compute the detection score with the remaining weights.

这两段只演示交接。完整方法需按[公式与符号](method.md)给出实际贡献定义、分位点、标准化与阈值、两张掩码和最终分数。均值决定长期保留，标准差参与当次检验，统计估计服务两步，无需第三个模块。

### Experiments 中的一个完整分析段

> We examine whether the input-specific test still improves rejection after redundant weights have been removed. On ImageNet-1k with ResNet-50, the test reduces the mean FPR95 from 58.41% to 51.38% without preliminary pruning and from 33.96% to 22.51% with preliminary pruning (Table 3). The larger reduction after pruning suggests that even weights selected for their high ID contributions leave room for further rejection. On Textures, Fig. 3(b) locates this change in the high-score tail, where fewer OOD samples overlap with accepted ID inputs.

表里多降了 11.45 个百分点，而从未剪枝起只降 7.03 个百分点。最有信息量的是固定已经筛过的集合后，逐例判断仍有价值。分布图进一步定位了改变。若要排除“仅仅多剪一遍”的解释，还需匹配剪枝量的静态对照，不把这个尚未完成的比较写成结果。

## 最后检查相邻句和跨节依赖

把首段的目标、第二段的落点、第三段的首末句、第四段的首末句、两个方法开头和实验结论抽出来连读。每次重复的对象都应多承担一项信息。若前一个对象突然消失，优先补缺失的关系，少加评价词。换回另一篇研究而整条链仍然适用，按[互换检查](argument.md)细化。交稿时去掉检查痕迹。
