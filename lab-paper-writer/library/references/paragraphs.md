# 从 22 篇组内稿学写英文段落

先按这次需要完成的写作任务查下表。在所选段落中找一句承担两项工作的分句，再看下一句接的是它的哪一部分。只带走这条逻辑，用本稿的条件、术语和实测证据重新写。对照[逐篇分析](close-reading.md)查问题来由，对照[英文节奏](voice.md)检查哪些内容应该共用一句。新课题按写作困难找参照即可。

| 写到哪里 | 找哪个例子 | 每次只借一个主要动作 |
|---|---|---|
| 背景与目标 | 16、20 | 让新增条件改变一个熟悉的判断，或从两个使用场景归纳同一个任务 |
| 从前人到所选路线 | 11、21，另见[并行与递进](structure.md) | 用前一类方法尚未处理的半句引出下一类 |
| 从观点到证据与必要性 | 02、12、18 | 同图反差、倒序对照、具体视觉属性分别能推出什么 |
| 第四段与结论 | 10、19、17 | 两项设计为何互相需要，哪项结果能兑现目标 |
| 相关工作 | 01、07 | 用同一比较轴统领各类工作，依次讲清技术在哪个时点改变何种量 |
| 从先验到推导 | 14、09、08 | 顺序约束、等价分解、参数粒度 |
| 两部分方法如何相接 | 04、05 | 前一部分做不到什么，或为什么必须先做这一步 |
| 主结果与诊断 | 03、06、13、15、22 | 扣掉补救收益、辨明依赖、比较最强单项、分开现象与原因、同时读代价 |

**阅读约定。** “原稿”一行提炼自此前保存的英文正文分析，页码仅供追溯。英文均为按已核实材料另写的局部教学示范，演示用途可能与上方原稿观察来自不同章节。为突出衔接省略参考文献，成稿时按真实来源补齐。独立片段默认符号、缩写和图表在原场景中已定义。不能将任何例文带来的数据或结论写进新课题。盲测只按允许的编号选读。

### 01 · AMSS · 相关工作 · 按融合时点分类，再找共同前提

**原稿** 第 3 页先用融合时点区分三类方法，段尾指出它们都依赖各模态在训练中学到有用信息。第 4 页再把参数更新拆成选多少、选哪些。

> Multimodal fusion methods differ in when they combine information across modalities. Early fusion combines the extracted features before classification, whereas late fusion aggregates the predictions of separate classifiers. Hybrid methods allow the branches to exchange features before combining their predictions. Even when fusion is deferred until each branch has made a prediction, its effectiveness still depends on whether each branch learns discriminative features during joint training.

**怎么学** 末句用 “Even when fusion is deferred” 接住融合最晚的一类，同时把它当作检验共同前提的例子。写几条并行路线时，选看似最能绕开问题的一类，说明它为何仍受同一训练条件制约。

### 02 · BEM · 引言第三段 · 用同一张图说明正确标签之间的竞争

**原稿** 第 1 页先按当前视图和历史样本区分两种信息来源，转到两类方法都在强化最高分的类别。把共同动作交给下一段检验。

> However, in our multi-label example, entropy minimization lowers the scores of other true labels even when the top prediction is correct. In Figure 1(a), the score for the keyboard increases after adaptation, while the scores for the mouse and the phone decrease. All three objects appear in the same image. A single correct prediction therefore conceals a loss of confidence in two other correct labels. To reinforce several predictions jointly, we first need to estimate how many labels apply to each augmented view.

**怎么学** “even when the top prediction is correct” 肯定了单标签任务中值得追求的结果，也排除了第一名选错这一解释。换到新稿，先让旧办法在它擅长的地方成功，再从同一样本中找出仍受损的对象。

### 03 · SPCP · 结果分析 · 用方向相反的两列判断何时干预

**原稿** 第 2 页先说训练时截断哪一项，再解释单项受限后分类器要依靠什么作判断，最后落回异常分数能否分开。

> With CIFAR-100 as the in-distribution dataset, clipping parameter contributions only at inference lowers far-OOD FPR95 from 56.59% to 53.66% but raises near-OOD FPR95 from 55.62% to 60.28% (Table 5). Extending the constraint to training brings near-OOD FPR95 down to 55.21%. Of the 5.07 percentage points recovered on near-OOD inputs, 4.66 offset the cost of inference-only clipping. The remaining 0.41 points represent the improvement over the original baseline.

**怎么学** “brings near-OOD FPR95 down to 55.21%” 沿用前句受损的那一列，又给读者留下两个比较参照。写补救实验时，既和出问题的配置比，也回到最初基线，分清挽回了多少损失、额外改善了多少。

### 04 · ANGA · 方法衔接 · 从校正更新方向转到补充输入信息

**原稿** 第 4 页总览把两种设计各自的作用紧跟在名称后。优化时哪组样本能学到，输入里还缺什么信息，由两个不同的动词承担。

> We initialize the reference set with complete pairs and gradually include reconstructed pairs with low prediction entropy. In each mini-batch, their gradients provide a reference for adjusting the contribution of the remaining reconstructed pairs to the update. This adjustment changes how these pairs influence training but leaves their input features unchanged. To supply context that reconstruction may have missed, our adapter reuses the retrieved neighbors to generate a prompt for each input.

**怎么学** “but leaves their input features unchanged” 说清梯度对齐管到哪里，也把读者的注意力从反向更新带回前向输入。两项设计共用一批材料时，指出第一项尚未改变的量，再交代第二项怎样复用材料。

### 05 · PAF · 方法 · 解释为何要等到第二阶段才筛样本

**原稿** 第 1 页分别交代逐类边界、额外未知类和不确定性如何判别样本，再把问题集中到输入受扰动时遗漏了哪种反应。

> Our filter treats a large change in representation under a semantics-preserving perturbation as evidence that an unlabeled example may belong to an unknown class. Early in training, even examples from known classes can have unstable representations. We therefore first minimize the discrepancy between the representations of each labeled example and its perturbed counterpart. In the second stage, we select unlabeled examples for pseudo-labeling when the change in representation falls below a batch-dependent threshold.

**怎么学** “even examples from known classes” 把本该通过筛选的样本放进误拒情形，顺势指出第一阶段要先在哪组样本上训练。写分阶段方法时，先交代提前启用后一步会错判谁，再解释前一步如何减少这种错判。

### 06 · LFM · 消融分析 · 由组件依赖确定有效对照

**原稿** 第 2 页一面要求减少对类别监督的依赖，一面保留分类能力。回到同一事件的跨模态配对，才有另一种可用的监督来源。

> On CREMA-D, adding contrastive matching with dynamic weighting raises multimodal mAP from 76.07% to 90.06% and narrows the audio–video mAP gap from 36.82 to 7.91 percentage points (Table 3). The smaller gap thus accompanies better joint recognition. These changes reflect the combined effect of matching and weighting. Since the schedule adjusts the weight of the matching loss, its contribution can be assessed by comparing fixed and dynamic weights with matching enabled in both cases.

**怎么学** “with matching enabled in both cases” 指明哪两行可以比较，也解释了为什么联合增益不能全归给调权。写有依赖的组件时，先说明后一步调的是什么，再固定这个对象，单独看调节方式的作用。

### 07 · AOE · 相关工作第二部分 · 说明温度缩放在新任务中用在哪里

**原稿** 第 2 页先讲温度如何控制分布的尖锐程度，再比较它在预测校准、蒸馏等场合的用途，段尾换成本文的监督对象。

> In post hoc calibration, temperature scaling rescales the logits of a trained classifier with a shared temperature. T-CIL learns this temperature by minimizing calibration loss on adversarially perturbed examples. A useful property for outlier exposure is that increasing a positive temperature softens the class distribution while preserving the order of the scores. We use this distribution as a training target for each auxiliary outlier and remove the temperature at inference.

**怎么学** “while preserving the order of the scores” 在说明分布如何改变的同时，点出异常样本与已知类之间仍能保留的亲疏关系。写借来的技术时，挑出一个对新任务有用的不变量，再交代由谁在何时使用结果。

### 08 · ADTE · 方法 · 先说明调参还漏掉哪种差异，再定参数的粒度

**原稿** 第 2 页先区分跨分布调参和同一分布内类别差异。由后一项决定参数应细到哪一级，由前一项解释为何要在线估计。

> The exponent \(q\) that best ranks augmented views by Tsallis entropy can vary across test distributions. Even a value tuned to one distribution assigns the same exponent to classes with different prediction biases. We therefore estimate the bias of each class from incoming test examples and apply min–max normalization across classes to obtain a separate \(q\) for each. We use these exponents to compute the entropy of each augmented view and retain the views with the lowest scores.

**怎么学** “Even a value tuned to one distribution” 先让读者假定调参已经成功，后半句再把比较缩到同一分布内的各类。新稿想把全局参数改成分组参数时，也先交代调好全局值后仍有哪些对象被同样处理。

### 09 · TCMax · 理论过渡 · 用同一目标的两种分解接回单支监督

**原稿** 第 5 页把分解后的项叫回引言里的学习目标。给读者看清究竟要估计什么，再过渡到可计算的下界。

> When audio features already determine the label, adding visual features cannot increase the mutual information between the joint representation and the label. We examine how total correlation captures the dependence among the two feature vectors and the label. One decomposition adds the mutual information between the modalities to the joint prediction objective. Regrouping the same terms exposes a separate label dependence for each modality, along with the dependence between modalities conditional on the label. The visual term now measures how much the visual features alone reveal about the label.

**怎么学** “Regrouping the same terms” 既交代两式等价，也提醒读者换个角度找首句中消失的视觉信号。新稿若有两种等价写法，先举出第一种写法下难以看清的情形，推完再单独解释最能回答它的那一项。

### 10 · PSKD · 引言第四段 · 总述保留什么，分写如何传递，以实测收尾

**原稿** 第 2 页用上一句选出的教师引出学生要接收的两种信号，之后才解释它们如何保留不同样本的不确定性。

> Progressive Self-Knowledge Distillation (PSKD) lets a classifier continue learning from atypical examples while retaining information about their uncertainty. During training, we select the checkpoint that has so far achieved the highest AUROC in distinguishing validation images from their perturbed counterparts. This checkpoint supplies both soft targets and penultimate-layer features to the student. On ImageNet-200, updating the teacher during training reduced average FPR95 from 46.32% to 44.38% relative to retraining with a fixed teacher, while classification accuracy slipped from 86.86% to 86.79%.

**怎么学** “while classification accuracy slipped” 回应开头继续学习的目的，也限定这次换教师的收益落在拒识上。新稿开头若承诺兼顾两项能力，结尾就用同一组对照把两项都报出来，哪怕其中一项只降了一点。

### 11 · GR-LoRA · 引言第二段 · 把每条路线的局限压在半句里，引到正交投影

**原稿** 第 1–2 页把问题从推理时选哪个模块移到训练时怎样更新。第 4 页再回到模块可能自信地误选这一点，说明给投影舍去的梯度另设分支时还要解决什么。

> Class-incremental learners differ in how they protect earlier classes while adapting to new ones. Selecting a task-specific module by similarity gives access to earlier knowledge, but confidence alone does not establish that the selected module matches the task. Calibrating old class prototypes with current data reduces reliance on module selection, yet each successive correction depends on earlier estimates. Orthogonal projection addresses interference during training by excluding from the shared update the directions associated with earlier tasks.

**怎么学** “reduces reliance on module selection” 用上一句的误选风险解释为何要校正原型，句尾只留半句交代估计误差。新稿串联几条路线时，让下一句先接住上句的难题，把展开的篇幅留给自己要追问的那一步。

### 12 · BSS · 引言第三段 · 先点出学习顺序的作用，再用正反排序说明为何要选样

**原稿** 第 1 页图 1b 以随机顺序为共同参照，先查样本出场顺序。第 3 页再构造两支一致地出错的情形，解释为什么确定顺序时还要看标签损失。

> However, reversing the order of the same training pairs turns a gain in classification accuracy into a loss relative to random shuffling. On Twitter2015, we ranked training pairs using several measures of balance. For each measure, we trained in both directions, starting with either the most or the least balanced pairs. Across measures, starting with balanced pairs outperformed random shuffling, whereas starting with imbalanced pairs fell below it (Figure 1b). Managing modality imbalance thus also requires attention to which pairs enter training early.

**怎么学** “For each measure” 把评分准则固定下来，后半句只翻转谁先出现，读者便知道该在图中找哪两组结果。新稿若怀疑某个步骤的方向有影响，先写怎样反过来做，再让两组共同对照默认做法。

### 13 · IGM · 结果分析 · 把双向交互拆开，找出更有说服力的对照

**原稿** 第 2 页把梯度调节和增加网络放在相同的更新时间上比较。把“都同时更新”提到句尾，交替更新就有了明确的切入点。

> To determine whether a single direction of gradient transfer accounts for the gains of IGM, we tested each direction separately on CREMA-D (Table 3). After the second round, accuracy reached 76.46% when audio alone guided the video updates and 74.82% when video alone guided the audio updates. Allowing both modalities to guide each other raised accuracy to 81.05%, a gain of 4.59 percentage points over the stronger of the two one-way variants.

**怎么学** “over the stronger of the two one-way variants” 既点明差值从哪一行算起，也回答只留较优方向能否省去另一条。新稿论证两项操作值得合用时，先列出各自单用的结果，再算合用比其中较好的一项多得多少。

### 14 · IPRM · 方法过渡 · 从估计强弱的依据推出同一批为何要算两次

**原稿** 第 2 页先交代为何多一种模态可能有用，再解释联合训练时编码器为何可能只学习其中一部分，给后文干预时点留下问题。

> We use the divergence between each unimodal prediction and the fused prediction as a proxy for the relative strength of each modality. By the time we can measure this divergence, the fusion weights for the first pass have already taken effect. To let the estimate influence the loss on the current batch, we use the measured KL divergences to reweight the same features in a second geodesic interpolation. We compute the multimodal classification loss from this second prediction.

**怎么学** “By the time we can measure this divergence” 接住上句的估计依据，顺带标出这项信息最早何时可用。新稿需要重复计算时，把测量完成的时点和已经做完的决定写在一句里，读者就能判断哪一步值得重算。

### 15 · NISP · 结果分析 · 用两条曲线定位退化，再用消融区分成因

**原稿** 第 7 页先解释为什么要查后期退化，再沿时间读两组方向相反的曲线。写噪声记忆时把观察和解释分开。

> AdaND’s accuracy on clean samples peaked around step 100 and then declined as its predictions increasingly agreed with incorrect pseudo-labels (Figure 6). This pattern is consistent with memorization of label noise. NISP showed no comparable reversal, although the curves alone cannot separate the effects of screening and adaptation. With the screening rule held fixed, adding noise-resilient adaptation reduced mean FPR95 from 24.55% to 12.52% across four OOD datasets with ImageNet as the known distribution (Table 3).

**怎么学** “as its predictions increasingly agreed” 让两条曲线共用一个时间点，写清错标样本上升的是对错误标签的符合率。新稿解释后期退化时，先交代两条线各自以什么为准，再用固定前一环节的对照判断后一环节的作用。

### 16 · IntS² · 引言第一段 · 从不断扩大的候选集引出稳定性与可塑性

**原稿** 第 1 页从稳定性与可塑性引入图文匹配，第 2 页再追问统计累积偏向反复出现的关系时，单个任务的关系还能否留下。开篇先让两项要求各有一个具体对象。

> An image classifier may encounter new categories long after its initial training. In class-incremental learning, each task introduces new classes, yet the classifier must distinguish among all classes seen so far. For a vision–language model, each new class name becomes a candidate match even for images of familiar objects. The model thus needs the stability to preserve earlier image–text associations and the plasticity to learn new ones without revisiting earlier training images.

**怎么学** “even for images of familiar objects” 把新增类名的影响落到旧图像上，既解释了旧类识别可能遇到的困难，也点明稳定性要保护什么。仿写时，固定一个熟悉的输入，写清任务变化后它多了哪些候选答案。

### 17 · ITP · 结论 · 用同一权重的两种表现串起两步剪枝

**原稿** 第 7 页结论先写同一权重在分类和拒识中的不同价值，用两项并列动作说明粗筛和逐例检验各处理什么。

> A weight that helps recognize a familiar class can also make an unfamiliar input appear to belong to that class. This observation led us to distinguish a weight’s average contribution to a class from its contribution on a particular test input. Instance-Aware Test Pruning uses the former to discard redundant weights and checks the latter against a class-specific distribution to suppress unusually large responses. In our experiments, this post-hoc procedure improved out-of-distribution detection across several scoring rules.

**怎么学** “checks the latter against a class-specific distribution” 接回单次贡献，随后又引出判断异常所需的参照。写两步方法的结论时，先点明同一对象有哪两种读数，再写每一步依据哪种读数做决定。

### 18 · MDCEE · 引言第三段 · 用图中可见而类名省略的属性说明为何要补充文本

**原稿** 第 1–2 页通过近邻犬种引出细粒度属性。第 4 页写视觉细节进入文本时，才把同类补充与异类对照放在同一个比较里。

> However, prompts that simply name a category leave the visual attributes that distinguish it from closely related categories implicit. Figure 1 illustrates this difficulty with two known dog breeds, the corgi and the husky, and an unknown breed, the German shepherd. A corgi’s short legs, for example, are visible in the image but go unmentioned in a prompt that simply names the breed. To distinguish such closely related breeds, the image–text comparison needs to account for cues that the class names leave implicit.

**怎么学** “are visible in the image but go unmentioned” 让同一项属性兼做两件事，指出文本缺了什么，也指明去哪里补。示意图可以帮助说明怎样的差异值得建模，不能单靠它声称已降低误识率。

### 19 · AUG · 引言第四段 · 提出直接增强弱支的设想并用融合精度收尾

**原稿** 第 3 页先把已有工作的干预位置限定在学习过程，再让弱分支的分类能力成为下一句直接操作的对象。

> We propose to strengthen the weaker modality by adding classifiers that correct errors left by earlier classifiers in the same branch. Because the relative strengths of the branches can change during training, we use their confidence gap to decide when and where to add a classifier. On CREMAD, this adaptive allocation achieved 85.15% joint accuracy, compared with 80.91% for assigning all classifiers at initialization, although both models ended with one audio classifier and ten video classifiers.

**怎么学** “although both models ended with” 把核心参照压进结果句。两个模型在每一支上最终分到的分类器数量相同，配置时机的价值才显出来。动机图中的弱支增强实验无法替代这个对照。

### 20 · 图文检索 · 引言第一段 · 交换查询与候选的角色，归纳两个方向共用的判断

**原稿** 第 1 页从图文匹配的共同任务引到两种架构，比较两路表征何时交互。第一段先留下相似度判断，第二段才能比较这一判断如何做出。

> Given an image, a retrieval system ranks captions by how well they describe its content. Given a caption, the system ranks images by how closely they match the description. Although the query and the candidates exchange roles, both searches require a measure of similarity between an image and a sentence. Learning this measure is challenging because the same content takes different forms in the two modalities.

**怎么学** “exchange roles” 把前两句的差别压进让步从句，给主句腾出位置写共同的相似度判断。写双向任务时，先交换输入和输出，再提取两个方向都得计算的量，留给下段展开。

### 21 · TAI++ · 引言第二段 · 每种方法只写关键动作，用半句点出共同开销

**原稿** 第 2 页先说明训练时用哪种数据，再明确测试时仍然面对图像，最后指出这种训练来源留下的外观信息缺口。

> Prompt learning methods for multi-label recognition differ in the supervision they require. CoOp learns the context surrounding each class name from labeled images, whereas DualCoOp learns positive and negative prompts to judge the presence of each class. DualCoOp++ can learn from partially labeled images, but even partial supervision requires image annotation. TAI-DPT avoids this cost by tuning prompts on labeled text, leaving the learned prompts to recognize visual variations they never encounter during training.

**怎么学** “even partial supervision” 承认标签可以不全，同时指出图像标注仍有成本。串写前人工作时，把这笔开销放在句尾，下一句就能直接写谁换掉了哪种训练数据。

### 22 · TaAM-CPT · 结果分析 · 用同一组对照检查节省训练时间的代价

**原稿** 第 2 页把可扩展这一宽泛目标分解成训练数据、新模态接入成本和相互干扰三项要求，让后文可以分别验证。

> We examined whether extending TaAM-CPT requires updating the existing prompts. In the experiment reported in Table 9, we added 20 video classes, 20 image classes and a new audio modality with 20 classes. Freezing the existing prompts reduced training time from 30 to 17 minutes. On the new audio classes, accuracy reached 93.0% with the existing prompts frozen and 92.5% with them updated. In this setting, freezing the prompts saved training time without sacrificing accuracy on the new modality.

**怎么学** “On the new audio classes” 既标出第二项读数来自哪里，也限定了末句能说的范围。新稿报告提速时，紧跟同一对照下最担心受损的指标，并把实际测过的类别范围保留到结论里。
