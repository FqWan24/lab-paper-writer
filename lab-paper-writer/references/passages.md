# 从原段学一句，在新稿连成一段

先按所写的章节找一个实段，再读同一手稿的另一节，看哪些信息被压缩或展开。先看组内原句怎样衔接，再看新任务的写法。迁移的是信息安排，正文里不沿用示范的数字、图号、贡献或措辞。

## 原文中最值得模仿的几处句号

| 需要做的事 | 打开原文后看哪两句 | 换到当前段落 |
|---|---|---|
| 压进摘要 | 03 SPCP [引言 3.2–3.5](originals/03/introduction.md) → [摘要 2–3](originals/03/abstract.md) | 一句写清术语与它实际指的现象。异常输入出现后另起一句，把触发条件和预测后果合在一起。 |
| 同一句还是下一句 | 16 IntS² [摘要 6–7](originals/16/abstract.md) 与 [引言 4.3–4.4](originals/16/introduction.md) | 同一阶段、两种统计量各自负责什么，平行写在一句。进入推断时另起一句，交代两者如何共同决定预测。 |
| 串起发展路线 | 11 GR-LoRA [引言 2.2–2.7 与 3.1](originals/11/introduction.md) | 上一句停在选择出错，下一句让校正去解决选择错误。校正又会累积误差，才引出避开这一步的投影。转入方法时保留被舍弃的梯度分量，动词换成怎样利用它。 |
| 决定哪句能删 | 04 ANGA [引言 3.5–3.8](originals/04/introduction.md) 与 05 PAF [引言 3.2–3.4](originals/05/introduction.md) | ANGA 从两组总分转到各自单独训练的参照，这个切换必须占一句。只宣布偏离预期的句子可并入实测方向。PAF 中逆推不成立的一句很短，却决定了为何要比较内部变化。 |
| 把比较压实 | 12 BSS [引言 3.3–3.5](originals/12/introduction.md) 与 19 AUG [引言 4.7–4.9](originals/19/introduction.md) | 正反次序共享同一套设置，结果放在一句对举。另一种情况要区分主动固定哪一侧和实测哪一侧持平。前者是条件，后者是发现。 |
| 区分相邻章节 | 07 AOE [相关工作 2.7–3.1](originals/07/related-work.md) 与 16 IntS² [相关工作 1.9–1.12](originals/16/related-work.md) | AOE 把过度平滑写在段尾，下一节才讨论控制分布尖锐程度的技术。IntS² 先写累积统计，再让累积引起的偏向成为主语。沿用一个词，每次推进一步。 |
| 合并常规操作 | 12 BSS [方法第 3 页，式 1–3 及 7.1–7.2](originals/12/method.md) | 把特征提取、融合、分类作为一条路径，主句落在得到的预测上。接下来专门用一句说明两路答错也能一致，第二个依据就有了理由。 |
| 判断公式是否换段 | 11 GR-LoRA [方法第 4 页](originals/11/method.md) 与 08 ADTE [方法 21.6–21.7](originals/08/method.md) | 提取特征、分解并选方向都服务于构造投影器。用它更新梯度才换到下个问题。ADTE 从单视图熵到入选视图的预测分布，中间只需句号，仍在同一条推断路径上。 |
| 从一张表接到一幅图 | 05 PAF [实验第 7 页，7.1–8.2](originals/05/experiments.md) | 比较替代过滤策略后，仍需追问已知样本保留和未知样本过滤各自怎样变化。表和图合讲。改问独立投影头才另起段。 |
| 变更条件而不重报 | 18 MDCEE [实验 6.3–6.4](originals/18/experiments.md) 与 08 ADTE [实验第 9–10 页，表 6](originals/08/experiments.md) | 第一句报清数据、基线、指标和标注量。第二句仅替换标注量与对应读数。ADTE 的容量趋势跨页仍是同一段，澄清每类一个样本的含义才另起一段。 |

方法与实验的分节文字有省略。需看句号和段界时回到上列页码的原版面，不能跨缺号拼接。

## 从组内原句到自己的句子

原句见上表对应编号。每次挑与本稿最像的一组，在读完第一句时先判断读者下一步需要什么。下列迁移句只演示语义关系，和引文数据无关。

**16 IntS² 摘要 6–7。** “Through regularized canonical correlation analysis, accumulated statistics capture shared knowledge across tasks, while task-wise statistics preserve task-specific knowledge. At inference, shared knowledge provides global class scores and estimates task relevance, which guides the adaptive integration of task-specific evidence.”

一句内两个主语对应 capture 和 preserve，读者在同一个参照下比较两种统计量。下一句转到推断，先前的产物转为主语。换到新的融合问题也可以这样写 “The global distribution captures class frequencies across sources, while the local distribution reflects the observations of a single source. At inference, we use the global distribution to adjust the predictions of sources with few observations.” 两句的分界是“两者各自表示什么”和“预测时怎样使用”。若正文并未估计这两种分布，就按同样关系重写自己的对象。

**05 PAF 引言 3.3。** “A small representation change guarantees a small confidence change, but the reverse is not guaranteed.”

这句话值得学的是区分两个方向，保证关系需要在具体研究中核实。换到多视图分类，固定每个视图的预测，以最大平均概率选类别。可以写 “Changing the predicted class requires a change in the view weights, but changing the weights need not alter the predicted class.” 这就说明为什么只统计类别翻转会漏掉一部分权重变化。若下一步正要量化这种变化，反向关系必须保留。

**08 ADTE 方法 21.6–21.7。** 原段前一句落在 “select high-confidence views”，后一句用 “the probability distributions of the selected high-confidence views” 接手。这里真正传递的是入选对象及其预测。可以写成 “We retain the views with the lowest entropy. We then average their class probabilities to obtain the final prediction.” 若入选和汇合都属常规操作，两句可以压成 “We average the class probabilities of the views with the lowest entropy to obtain the final prediction.” 若熵为何适合筛选恰是争议点，保留句号，写清理由再往下走。

**18 MDCEE 实验 6.3–6.4。** 第二句写 “The gains persist in the 5 samples setting, where our approach achieves 60.70% balanced accuracy compared to 59.92% for CFSG-CLIP.” 只改变标注量时沿用第一句的参照。压紧后的两句可以写成 “With 20 labeled examples per class on FGVC Aircraft, our method achieved 73.30% balanced accuracy, compared with 72.13% for CFSG-CLIP. With five examples per class, the corresponding accuracies were 60.70% and 59.92%.” 若要解释标注量的影响，再问差距是否变化。不可把两个条件下都较高写成标注越少优势越大。

## 同一个发现，在不同章节怎样展开

以下示范只用来学习篇章组织。假设多视图分类中，来自同一来源的视图共享一次观测。每个样本有两个来源，各自至少有一个视图，且每个视图的来源已知。模型只改推断，诊断时重复一侧的全部视图。示范不假借真实文献或结果。

### 摘要

> Multi-view classification combines observations from different sources to predict a common class label. Averaging the predictions of individual views gives each view the same weight, but the total weight of a source then depends on how many views it supplies. In a controlled comparison, duplicating views from one source changed the predicted class without adding evidence. We therefore average the class probabilities within each source and give the two resulting distributions equal weight. Repeating all views of any one source leaves its mean unchanged and thus preserves the final prediction. In a simulated evaluation with unequal numbers of views, this rule improved accuracy from 76.2% to 80.1% over averaging all views directly. The two rules gave identical predictions when both sources supplied the same number of views.

第二句把前人想保住的性质和实际改变的量放在一起。下一句只讲重复这项干预会怎样影响预测。摘要把计算压成一句，紧接着交代它的关键性质。诊断集的样本数与重复次数用于复现。下文引言保留“重复已有观测”这个干预，图注说明如何重复。详见[引言的证据取舍](intro-evidence.md)。

### 引言

下面四个引用块代表四个连续自然段。为了展示设定与对照，第二段用本研究构造的比较办法。真实稿中的文献路线应依据核实过的原作。

> Multi-view classification uses several observations of an instance to infer its class. Observations from different sources often reveal complementary attributes, particularly when a single source captures only part of the instance. Combining these observations requires a way to assign each source an appropriate share of the final prediction.
>
> We consider two ways to combine class predictions when the reliability of each source is unknown. Selecting the most confident view retains a single prediction and discards the evidence provided by the remaining views. Averaging the class probabilities across all views incorporates this evidence without requiring a separate estimate of source reliability. Each view then contributes equally to the final prediction.
>
> However, equal weights for individual views give a source with more views a larger share of the prediction, even when the additional views are exact copies. In a simulated validation experiment, simply duplicating a view increased its source’s weight enough to change the predicted class for some inputs (Figure 1). The extra copies supplied no new evidence to the fixed classifier. Uniformly replicating a source’s observations should therefore leave its contribution to the decision unchanged.
>
> We therefore assign equal weight to each source while retaining all of its views. We first average the class probabilities within each source to obtain a single distribution that is invariant to uniform replication of its views. Averaging these distributions gives both sources the same weight regardless of how many views each supplies. On an independent simulated test set with unequal numbers of views, this change improved classification accuracy from 76.2% to 80.1% using the same classifier. With equal numbers of views, the two averaging rules produced identical predictions.

第二段停在 “each view”，第三段转到 “a source”。把权重变化和预测翻转放在一起，再点明证据没有改变。翻转不等于分错。第四段让 “each source” 接手，读者能看见两次求均值各解决哪部分。最终测试只报独立验证支撑的范围。

若另写图注，可交代图里怎么读，例如 “Each source initially supplied one view. Repeating the first view until it appeared four times raised its source’s weight from one half to four fifths.” 若要报告翻转比例，实验段可补 “The predicted class changed for 83 of the 500 validation instances.” 这两句不在引言再写一遍。若主张本身就是翻转率的大小，就把分子与分母一起移回判断旁边。

### 相关工作

真实项目须把来源核实到原作。下面单独借 [16 的同段对比](originals/16/related-work.md) 展示如何用具体方法和不同的动词展开技术分歧。以下内容与上面的模拟任务相互独立。

> Methods for adapting vision–language models differ in where they enforce agreement between the two modalities. MG-CLIP introduces a contrastive objective to bring visual and textual representations closer, whereas CCA-CL accumulates their covariance across tasks to estimate a joint projection. Pooling these statistics in a single projection favors relationships that recur across tasks, leaving less room for associations specific to an individual task.

前两种方法有同一比较对象，因而在一句内对照。最后一句只接第二个方法的累积操作，避免把这项局限倒扣给整段所有文献。引用按当前文献库添加。

### 方法

两个段落处理两个相接的决定。短方法可以直接连写。若有较长推导，可在同一部分内按新的问题分段。

> Averaging all views assigns source $s$ a weight proportional to its number of views $n_s$. To separate the prediction of a source from its share of the final decision, we first compute its mean class distribution
> $$q_s = \frac{1}{n_s}\sum_{i=1}^{n_s}p_{si},$$
> where $p_{si}$ denotes the class probability vector predicted for view $i$ of source $s$. Repeating every view of a source the same number of times multiplies the sum and its denominator by the same factor, leaving $q_s$ unchanged.
>
> To give each source an equal share of the decision, we average the two distributions and predict the class with the highest mean probability,
> $$\hat y = \arg\max_c \frac{q_1(c)+q_2(c)}{2}.$$
> When $n_1=n_2$, each view has weight $1/(2n_1)$, exactly as in the original average.

不要把 “We calculate the mean. It is computed as follows.” 连写在式前。直接用计算理由和所求量引出式子。式后解释最重要的性质。第二部分改变的是两方怎样汇合，不能再次定义已经出现的量。表达式不同并不保证最终预测不同。

### 实验

> With the classifier and input views held fixed, averaging first within each source increased accuracy from 76.2% to 80.1% on simulated test instances with unequal numbers of views (Table 2). The two rules made identical predictions on all instances with equal numbers of views. In this latter setting, averaging the two source distributions gives every view the same weight, so regrouping the predictions alone leaves the decision unchanged.

如果此处还要解释翻转集中在哪些样本，读者仍在问这次改善来自哪里，沿原段接一组分项结果。若接下来要比较来源标识出现错误时的鲁棒性，另起一段。两种方法的整体差值已经可以从原值看出，省去单报 3.9 点的一句。

## 最后判一次句界

**多句重复一个事实。** “We use a fixed classifier. We keep all views unchanged. Our approach achieves 80.1% accuracy. The baseline achieves 76.2%. This shows the effectiveness of our approach.” 将共同实验条件和比较写进上面实验段第一句。空泛的评价直接删。

**一句塞进两项推理。** 如果同一句已经写了复制操作、权重变化、预测翻转和修正方法，先把修正方法移到下一段。把复制操作与固定条件合写，把权重变化与翻转合写，保留一句解释为什么复制不能作为新证据。读者接受了这个必要条件以后，才引出具体做法。
