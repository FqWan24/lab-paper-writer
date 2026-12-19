# 论文改稿手册 · 36 个常见问题

[写作指南](../guide.md) · [22 篇逐句精读](../README.md) · [下载可搜索的离线手册](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/paper-editing.html)

**先看几句话合起来交代了几个判断。** 如果只是把同一次比较分成了设置、改动和结果，试着合成一句。如果下一句交代了另一条参照、排除了一个解释，或者是理解方法所需的前提，就给它独立的位置。句号和段落是两个决定，三句有依赖的推理往往放在同一段。

## 直接拿自己的段落试

在项目对话中输入下面的请求，附上原段，最好再给前段末句与后段首句。涉及实验时附相关表头、数据行和指标口径，涉及方法时附相邻公式与符号定义。手头只有原段也能先改有依据的部分。

```text
$lab-paper-writer
这段读起来很碎。请只改这一段，先给可直接替换的连续英文。
再按原句编号指出哪些合成一句、哪些删掉、哪些必须分开、哪里需要补一步。
逐项核对对象、条件、参照、方向、操作顺序和引文归属。
没有证据的推断放在稿外。最后说明这段如何接住上一段并引出下一段。
```

### 同样是三句，为什么改法不同

| 读到的三句 | 怎么改 | 最容易丢掉什么 |
|---|---|---|
| 固定样本。反转次序。融合准确率低于随机顺序。 | **合成一句**，让“反转次序”做主语，见 [01](#q01) | 去掉固定条件和参照就看不出测的是顺序 |
| 策略很有效。给出均值。再次宣称有效。 | **只留一句**，删除两句空评，见 [02](#q02) | 拼接全部原句仍会重复 |
| 给出联合表现。核对单路表现。解释哪种理由不成立。 | **保留关键短句**，见 [06](#q06) | 两项结果回答不同问题 |
| 投影舍去方向。可用方向逐渐减少。新任务更难学。 | **保留或补回中间判断**，见 [18](#q18) | 从一次更新推到多任务累积需要中间依据 |

### 自己验收改稿

1. 把改后英文还原成一条条事实。核对谁在何时、对哪个对象、在什么条件下做了什么，结果相对什么发生变化。若从“共同出现”变成“因果已证实”，退回可支持的判断。
2. 遮住连接词读一遍。每句能否接住前文中唯一明确的对象，又多回答一个问题？两句话缺了理由，先补理由再谈压缩。要是理由尚无证据，就收窄断言，在稿外写出可判别的比较。
3. 再读上下两段和相邻公式。比较是否仍有共同基准？操作能否按同一顺序复现？引文是否仍紧跟各自的主张？检查通过，再决定是否有必要继续缩短。

**如果第一次改得不合适**，直接指出失真的位置，继续用同一条对话修正。

| 第一次结果 | 可以直接发给 Skill 的追问 |
|---|---|
| 只换了同义词，句子还是碎 | 退回原稿，逐句列出新增的信息。先处理重复和共享条件，再给一个自然段。 |
| 连成一个长句后看不懂 | 在参照变化或新量第一次被使用的地方断开。把条件贴回对应谓语，同一推理仍留在一段。 |
| 一压缩就丢了限定或改变了数值含义 | 把原句和改句还原成事实并排核对，只修复不等价处。对照原表，保留指标、单位和例外。 |
| 逻辑比原文顺，却多了未经证实的原因 | 指出新增判断由哪一条证据支持。把未证实的原因移到稿外，给能区分两种解释的最小实验。 |
| 想学会自己改 | 先只指出第一处需要决定合、删、分还是补的位置，给我上下文，等我改完再讲评。 |

## 按问题查找

下表点编号直达例子。每条的“这样问”可以接在 `$lab-paper-writer` 后面，也可以直接说“按改稿手册第 01 和 06 条检查这段”。不必记编号。优先解决会改变研究结论的那一处。

**示例说明**　以下英文均为教学改写或虚构练习。改前示例有意保留问题，部分改后句使用配套讲义或练习表中的额外事实。真实稿件缺少这些依据时，禁止补造。¶ 表示换段。链接供回看相应写法，有些练习与讲义研究不同。数字与引文请回到原始材料核对。

**选样练习的已知条件**　两种策略每轮都选 40 个样本。A、B、C 三个划分各运行一次。下表箭头从按熵选择指向先按簇筛选再按熵选择。两者都在选定后才揭示标签。

| 划分 | 覆盖簇数 | 尾类样本数 | 重训后准确率 |
|---|---|---|---|
| A | 19 → 40 | 12 → 10 | 71% → 75% |
| B | 21 → 40 | 10 → 12 | 68% → 71% |
| C | 27 → 40 | 8 → 8 | 77% → 76% |

| 从这里找 | 常见问题 |
|---|---|
| 句子与信息密度 | [01 三句话只交代一次比较](#q01) · [02 同一件事夸了三遍](#q02) · [03 一个动作写成一串抽象名词](#q03) · [04 多个短句把方法写成流水账](#q04) · [05 一句塞进定义、观察和归因](#q05) · [06 为了精简删掉了关键短句](#q06) |
| 衔接与段落 | [07 This 到底指什么](#q07) · [08 有过渡词，前后却推不出来](#q08) · [09 几句话都对，顺序却让人回读](#q09) · [10 一个实验拆成三个小段](#q10) · [11 同段中突然换了研究问题](#q11) · [12 段末讲路线，下一段突然介绍模块](#q12) |
| 选题与引言 | [13 第一段被应用和网络部件占满](#q13) · [14 第二段把不同路线并排列完](#q14) · [15 However 只剩猜测或笼统批评](#q15) · [16 第三段只有看图报数，没讲发现](#q16) · [17 一句卖点能套两篇，推不出具体操作](#q17) · [18 从现象跳到领域结论，缺了中间一步](#q18) |
| 摘要与相关工作 | [19 摘要有背景和方法，读完却记不住发现](#q19) · [20 字数超了，越删越像宣传语](#q20) · [21 Related Work 重复引言第二段](#q21) · [22 一篇代表作写三句，仍说不出核心动作](#q22) · [23 文献排成名单，分类标准中途改变](#q23) · [24 技术在别处用过，就把贡献写成首次组合](#q24) |
| 方法与公式 | [25 开篇铺满先验，读者还不知道改哪一步](#q25) · [26 方法全是操作，看不出为什么要做](#q26) · [27 五个模块像五个互不相干的技巧](#q27) · [28 公式前没有问题，公式后只是念一遍](#q28) · [29 合句把先截断后求和写反了](#q29) · [30 一个符号多种用途，术语来回换](#q30) |
| 实验与证据 | [31 主实验只报告涨了几个点](#q31) · [32 百分比、百分点和优劣方向写混](#q32) · [33 消融把两次不同的比较合成一句](#q33) · [34 可视化看着分开，就断言解释成立](#q34) · [35 一次均值领先就说稳定显著](#q35) · [36 拟议动机实验被写成已知原因](#q36) |

## 句子与信息密度

<a name="q01"></a>

### 01 三句话只交代一次比较

三句依次交代固定条件、唯一变化和一个结果。让变化作主语，把条件放在句首，基线紧跟读数。读完还能说出和谁比、朝哪边变，才算合好。

**改前**

> We kept the training pairs fixed. We reversed their presentation order. Fusion accuracy fell below that obtained with a random ordering.

**改后**

> With the training pairs fixed, reversing their presentation order lowered fusion accuracy below the random-order baseline.

**这样问**　找出连续几句中只完成一次比较的地方。标明原句编号，把固定条件、变化与相对结果合成一句。逐项核对参照和方向，说明哪些句子应该分开。

[对读 · BSS · 同一比较里保留什么](voice.md#怎样仿写句子的信息密度) · [回到目录](#按问题查找)

<a name="q02"></a>

### 02 同一件事夸了三遍

删掉读者从数字就能得出的评价。把原稿里的参照和方向留在主句里，只有排除了某种解释，才值得再写一个结论句。

**改前**

> Our method is effective. It improves mean accuracy from 72% to 74% across three splits. This result demonstrates its effectiveness.

**改后**

> Across three splits, our method raised mean accuracy from 72% to 74%.

**这样问**　逐句做删除测试。删掉重述结论、重复报幕和空泛赞美，保留唯一证据及有独立作用的短句。不要为填满原篇幅再造一句总结。

[对读 · 删改与证据 · 句子留下了什么](voice.md#最后做一次删改) · [回到目录](#按问题查找)

<a name="q03"></a>

### 03 一个动作写成一串抽象名词

圈出真正执行的动作。把带有 perform、conduct 或 implementation 的名词串还原为动词，保留输入、依据和选择范围。若动词已准确，不为换词改术语。

**改前**

> We perform the selection of a single example from each nonempty cluster based on the maximum value of predictive entropy.

**改后**

> We select the example with the highest predictive entropy in each nonempty cluster.

**这样问**　找出没有增加技术含义的名词化和空动词。让执行者直接做动作，保留每个限定词所约束的对象，统一全文术语。

[对读 · 英文句法与分段](manuscript.md#英文句法与分段) · [回到目录](#按问题查找)

<a name="q04"></a>

### 04 多个短句把方法写成流水账

按读者要解决的疑问分句。先说明权重从哪来，再说明为什么要在同一批重算，最后说哪次预测进入损失。三步放在一起读，不能压掉重算的理由。

**改前**

> We fuse the features. We obtain a prediction. We compare it with each modality’s prediction. We derive weights. We repeat fusion on the same batch. We use the second prediction for the fusion loss.

**改后**

> We derive modality weights by comparing each modality’s prediction with the fused prediction. Since these weights depend on the initial prediction, we recompute fusion on the same batch with the new weights. Only the second prediction enters the fusion loss.

**这样问**　把操作清单按计算依赖重新分句。合并只为得到同一个量的动作，把为何重算、何时更新、哪次输出进入损失分别写清。不要按代码行数分句。

[对读 · IPRM · 六个动作如何压为三句](voice.md#怎样仿写句子的信息密度) · [回到目录](#按问题查找)

<a name="q05"></a>

### 05 一句塞进定义、观察和归因

沿已经定义完的量断开。先让读者知道分母，再报同一分母下的实测差异。原句最后那种解释若缺少直接测量，就移到正文外。

**改前**

> At 80% coverage, defined as the fraction of predictions retained, our rule lowers the error rate among retained predictions from 8% to 6%, proving that it detects label noise.

**改后**

> Coverage is the fraction of predictions retained. At 80% coverage, our rule reduced the error rate among retained predictions from 8% to 6%.

**这样问**　请拆开同时承担定义、观察和机制归因的长句。保留原有分母与控制条件，标出哪项归因还缺独立证据，避免用 because 把观察变成因果。

[对读 · 不同推理层次怎样分句](sentences.md#为什么有的转折只要半句有的要多写两句) · [回到目录](#按问题查找)

<a name="q06"></a>

### 06 为了精简删掉了关键短句

短句能排除一种解释时，应该保留。这里拼接版的音频和视频准确率为 61.7% 和 59.0%，均低于参照的 61.8% 和 61.6%。只写联合涨幅，会让读者误以为每个模态都学得更好。

**改前**

> On CREMA-D, TCMax with concatenation achieved 77.6% joint accuracy, compared with 75.0% for the ensemble.

**改后**

> On CREMA-D, TCMax with concatenation achieved 77.6% joint accuracy, compared with 75.0% for the ensemble. Neither modality improved in isolation.

**这样问**　查找被压缩掉的反例或排除其他解释的读数。能改变读者判断时，恢复最短的一句并说明依据。没有对应列时在稿外指出缺口。

[对读 · TCMax · 实验 4.5–5.3，表 1–2](experiments/09.md) · [回到目录](#按问题查找)

## 衔接与段落

<a name="q07"></a>

### 07 This 到底指什么

把 this 换成具体名词试读。这里前句同时出现两个量，后句要接着解释已选簇变多。对照不支持排他因果，动词只写观察到的联系。

**改前**

> We raised the annotation budget and covered more clusters. This improved accuracy.

**改后**

> At the larger annotation budget, the selected batch covered more clusters and the retrained model achieved higher accuracy.

**这样问**　圈出 it、this、these、which 的候选前件。能唯一指代的保留，有歧义的改为具体对象。若两个因素同时改变，把无法单独归因的结果写回共同条件。

[对读 · IntS² · 引言 3.4–3.8 的回指](introductions/16.md) · [回到目录](#按问题查找)

<a name="q08"></a>

### 08 有过渡词，前后却推不出来

删除 therefore 后检查，前一句能否要求后一句那个动作？两个模态都可能预测错时，仅靠预测一致性分不出对错。先补这个反例，再引出标签依据。

**改前**

> The two modalities often agree. Therefore, we compute the loss against the label.

**改后**

> The two modalities can agree on an incorrect class. We therefore use the training label to distinguish correct agreement from shared errors.

**这样问**　暂时删掉连接词，逐对检查相邻句。找到第一处无法推出下一步的地方，补最短的事实、反例或设计要求。缺依据时标到稿外。

[对读 · BSS · 方法 7.1–7.3](methods/12.md) · [回到目录](#按问题查找)

<a name="q09"></a>

### 09 几句话都对，顺序却让人回读

先让读者知道限制，再摆出违反预期的选择，最后写受影响的对象。代词只接已经出现的名词。若整段答案相同，通常只需重排句序。

**改前**

> Other clusters receive no labels. We select 40 examples. Several of the 40 selections come from the same cluster.

**改后**

> With a budget of 40 labels, the sampler selects several examples from one cluster, leaving others unrepresented.

**这样问**　先概括这段要回答的一个问题，再按已知条件、关键变化和后果重排原句。显示原句到新句的对应，说明哪次回读因此消失。

[对读 · 段落如何接住已有信息](manuscript.md#动笔前确定段落和衔接) · [回到目录](#按问题查找)

<a name="q10"></a>

### 10 一个实验拆成三个小段

设定、读数和解释在回答同一个问题时，放回一个自然段。用最有辨别力的反例收束。

**改前**

> We compare the methods on split C. ¶ The new method covers 40 clusters instead of 27. ¶ Accuracy falls from 77% to 76%.

**改后**

> On split C, the new method covered 40 clusters instead of 27, yet accuracy fell from 77% to 76%. Broader coverage alone did not guarantee higher accuracy.

**这样问**　给每段写一个问题。把共同回答同一个问题的短段合成一个自然段，用其中最能区分解释的结果收尾。换问题时保留段界。

[对读 · 实验段落如何组织比较](experiment-guide.md) · [回到目录](#按问题查找)

<a name="q11"></a>

### 11 同段中突然换了研究问题

区分模型选了哪些样本，以及选择这些样本用了多长时间。速度需要计算预算和硬件参照，另起一段。句子留在有用途的位置，孤立的耗时数字可移到效率表。

**改前**

> The sampler covered 40 clusters. Selection took 12 seconds. The baseline covered 19 clusters. The baseline took 3 seconds on the same device.

**改后**

> The sampler covered 40 clusters, compared with 19 for the baseline. ¶ This increase in coverage came at a computational cost. On the same device, selection took 12 seconds versus 3 seconds for the baseline.

**这样问**　找出同段中途换问题的位置。把同一比较的两端放回一起，独立的代价或限制另段解释。无解释任务的零散读数移回表里。

[对读 · 一段写到哪里再转向](voice.md#一段只做一次有分量的转向) · [回到目录](#按问题查找)

<a name="q12"></a>

### 12 段末讲路线，下一段突然介绍模块

把两段交界单独读。前段以该类方法共同依赖的判断结束，后段直接检查它遗漏了什么。这里两组概率只是类别位置不同，熵完全相同。

**改前**

> Many adaptation methods select low-entropy predictions. ¶ Our method introduces a new module for adaptation.

**改后**

> These methods use low entropy to select predictions for adaptation. ¶ However, swapping the two class probabilities changes the predicted class while leaving entropy unchanged.

**这样问**　只重写上一段末句和下一段开头。前句落到一类方法的共同决定，后句用具体条件检验它。先写后果或限制，暂缓介绍本文模块。

[对读 · ADTE · 段末如何接住低熵筛选](voice.md#一段只做一次有分量的转向) · [回到目录](#按问题查找)

## 选题与引言

<a name="q13"></a>

### 13 第一段被应用和网络部件占满

把应用名换回研究任务，写出任务要获得的能力。去掉某个词若会改变可用信息、目标或评测标准，就把它保留。此例假设研究覆盖一般多模态分类。

**改前**

> Action recognition uses an audio branch and a video branch. Both branches are important.

**改后**

> Multimodal classification aims to combine complementary evidence across modalities to distinguish classes that a single modality leaves ambiguous.

**这样问**　检查第一段是否把通用任务写窄了。删掉无关应用和部件名，明确领域目标，同时保留多标签、缺失模态等真正改变任务的条件。

[对读 · 摘要和背景的研究范围](abstract-guide.md) · [回到目录](#按问题查找)

<a name="q14"></a>

### 14 第二段把不同路线并排列完

用同一问题串起两类方法。上一类在哪里受限，下一类就从那里起笔。并行思路用共同判据连接。示范只对比两种机制，不暗示历史先后。

**改前**

> Some methods use individual uncertainty. Other methods use diversity. Both have attracted attention.

**改后**

> Ranking candidates by uncertainty prioritizes ambiguous inputs but gives near duplicates separate slots. Diversity-aware selection accounts for overlap among candidates when allocating these slots.

**这样问**　重排引言第二段。每类把核心动作和最相关的局限写在一起，让下一类接住此局限。并行路线按相同标准对照，末句落到选定路线的必要性。

[对读 · GR-LoRA · 引言 2.4–2.7](introductions/11.md) · [回到目录](#按问题查找)

<a name="q15"></a>

### 15 However 只剩猜测或笼统批评

定位一类方法共享的决策，限定已核实的情形，直接写问题和最近的后果。仅按单点分数排序且同分时，重复候选得不到更低的分数。别从这里跳到泛化必然下降。

**改前**

> However, existing methods may fail to make effective use of the budget.

**改后**

> However, ranking by individual entropy gives a redundant candidate the same priority as an equally uncertain candidate from an uncovered region.

**这样问**　改写承担转折的那一句。找出方法类、失效条件、遗漏和可证实后果，把肯定判断写到证据允许的最强处。证据弱时缩小范围，别只删 may。

[对读 · NISP 与 ANGA · 一句还是两句](however.md#一句还是两句) · [回到目录](#按问题查找)

<a name="q16"></a>

### 16 第三段只有看图报数，没讲发现

先说被反例动摇的预期，再给条件、参照和读数，最后指出要重新判断什么。若只有一个反例，可以否定保证，却无法推断平均趋势。

**改前**

> Figure 1 shows the results on split C. The number of clusters covered rises from 27 to 40. Accuracy drops by one percentage point.

**改后**

> Wider cluster coverage does not guarantee higher accuracy. On split C (Fig. 1), the selected batch covered 40 clusters instead of 27, yet accuracy fell from 77% to 76%. The question is which additional clusters supply information the classifier still lacks.

**这样问**　重写引言第三段。先亮出哪条预期被打破，再让图中的一组对照解释它。末句点出必须解决的决定，并说明它如何影响首段目标。别把拟议图写成实测。

[对读 · 第三段怎样从证据走到结论](intro-guide.md) · [回到目录](#按问题查找)

<a name="q17"></a>

### 17 一句卖点能套两篇，推不出具体操作

遮住方法名，换上最像的另一篇。采样顺序要说明哪些样本先出现会改变结果。同批重算要说明新权重为什么赶不上第一次预测。两段示范分别对应两篇，不合成一个故事。

**改前**

> Both methods improve multimodal learning through timely intervention.

**改后**

> With the same training pairs, reversing their order lowered fusion accuracy relative to random ordering. ¶ Because the initial fused prediction determines the new modality weights, applying them to the same batch requires a second fusion step.

**这样问**　挑最像本文的另一种解法，交换两篇的方法名。各写一句只能解释自己关键操作的理由。指出哪一个对象、时点或比较让两句无法互换。未定主线时只用中文。

[对读 · BSS 和 IPRM · 第 12、14 例](paragraphs.md) · [回到目录](#按问题查找)

<a name="q18"></a>

### 18 从现象跳到领域结论，缺了中间一步

一次投影舍掉分量，不能直接推出后续任务越来越难。先交代约束如何随任务累积，再将可用方向变少接回可塑性。该条件在新稿中也要有依据。

**改前**

> Projection removes some gradient components. This reduces plasticity as more tasks arrive.

**改后**

> Projection removes updates along protected directions. As new tasks add independent constraints, the remaining update space shrinks. This contraction limits the model’s ability to adapt to subsequent tasks.

**这样问**　请从第三段结论逐步倒推到首段目标。标出哪一个中间判断被略过。能用推导或实测支持就补回，不能支持就缩小结论并设计一项区分解释的动机实验。

[对读 · GR-LoRA · 为什么要保留 2.5](intro-guide.md#用相邻句教作者判断删去一句会断在哪里) · [回到目录](#按问题查找)

## 摘要与相关工作

<a name="q19"></a>

### 19 摘要有背景和方法，读完却记不住发现

把背景压到研究目标。把揭示干预时点的观察放在方法名前面。这个示范只改摘要中间的两句，末尾的实验结论仍需用本稿读数收束。

**改前**

> Out-of-distribution detection is important. We propose a novel distillation method to improve it.

**改后**

> Out-of-distribution detection peaks before the classifier converges in our experiments. We therefore use an earlier checkpoint to supervise subsequent training.

**这样问**　先圈出摘要里最值得读者记住的发现。把重复背景、模块名和泛泛评价让出的篇幅给它，让方法第一步直接回应这句话，结尾保留范围和结果。

[对读 · PSKD · 发现如何引出历史模型](abstracts/10.md) · [回到目录](#按问题查找)

<a name="q20"></a>

### 20 字数超了，越删越像宣传语

先删应用清单、重复全称和不影响结论的修饰。优先保留比较基线、平均口径和会改变适用范围的例外。若不能同时装进字数，缩小主张。

**改前**

> Extensive experiments clearly demonstrate the remarkable and consistent superiority of our innovative approach across a broad range of challenging evaluation settings.

**改后**

> Mean accuracy rose from 72% to 74% across three splits, with a drop of one percentage point on split C.

**这样问**　按我给的字数上限精简摘要，报告修改前后英文词数。先去重复和空话，不删判别条件或不利结果。用一句话说明最不该删的是哪处。

[对读 · 摘要篇幅与研究范围](abstract-guide.md) · [回到目录](#按问题查找)

<a name="q21"></a>

### 21 Related Work 重复引言第二段

引言把路线收在共同选择上，综述展开同一类内部的差别。示范中第一句交代任务，后两句让读者知道两项工作各靠什么补足缺失信息。正式稿须在对应陈述旁标注原作。

**改前**

> A number of studies have investigated missing labels. Many methods have been proposed to solve this problem.

**改后**

> For partially labeled images, methods differ in the evidence used to infer unknown labels. Lee et al. model label relations with a knowledge graph. SARB combines instance-level and prototype-level representations.

**这样问**　对照引言第二段和相关工作，前者只留路线转向和选择理由。后者按同一判据展开每类两三项真正可区分的代表作，已核实的引文紧跟相应陈述。

[对读 · TAI++ · 相关工作 2.1–2.3](related/21.md) · [回到目录](#按问题查找)

<a name="q22"></a>

### 22 一篇代表作写三句，仍说不出核心动作

把方法名、利用的信号和动作合成一句。交替训练只说清谁先更新，第二个动作还要保留信息怎样传递。若传递机制本身是下文的比较对象，可另写一句。

**改前**

> MLA is a multimodal learning method. It trains modalities in alternation. It also facilitates information transfer between them.

**改后**

> MLA trains modalities in alternation while transferring information between them.

**这样问**　逐篇提取代表作的信号和关键动作，能合成一句就合。若第二句解释了不同的决策，保留并点明其必要性。不要合并不同论文的引文归属。

[对读 · AUG · 相关工作 2.4–2.5](related/19.md) · [回到目录](#按问题查找)

<a name="q23"></a>

### 23 文献排成名单，分类标准中途改变

先辨认究竟缺哪种信息。图像已有、部分标签未知，与新类别几乎没有训练图像，解决的约束不同。先写清这处变化，再引出下类代表作。

**改前**

> SARB addresses limited supervision. LaSO also studies limited supervision.

**改后**

> SARB infers missing labels for available images. In few-shot classification, few labeled examples are available for novel classes. LaSO exploits relations among label sets in this setting.

**这样问**　为同层方法固定一个分类标准，检查第一次更换数据条件、可用监督或比较对象的位置。用一句具体的边界接到下一类。若两类并行，不编造演进顺序。

[对读 · TAI++ · 相关工作 2.3–2.6](related/21.md) · [回到目录](#按问题查找)

<a name="q24"></a>

### 24 技术在别处用过，就把贡献写成首次组合

把已有工具归给原作，再指出本任务里哪个原来无法区分的情况变得可见。证明方法用途和发现所需的证据各自列明。此处聚类提供的是覆盖读数，单凭它无法推出收益。

**改前**

> We are the first to combine clustering with uncertainty sampling.

**改后**

> Clustering reveals when a batch of individually uncertain candidates repeatedly covers the same region of the feature space.

**这样问**　区分借来的技术和本任务新增的判断。指出相同工具在新问题中区分了什么，以及哪项对照可以验证它。未核实的首创性删去，没有独立脉络就不另设技术小节。

[对读 · 跨领域复用与贡献判断](coaching.md) · [回到目录](#按问题查找)

## 方法与公式

<a name="q25"></a>

### 25 开篇铺满先验，读者还不知道改哪一步

做推断策略时，只交代理解改动所需的原有规则和哪些量冻结。训练细节另放实验设置。此例限定为每类有多个固定文本提示的零样本分类。

**改前**

> We first review the history of vision-language pretraining and describe the entire training pipeline.

**改后**

> With both encoders frozen, the classifier scores each class by the cosine similarity between the image and its text prompt. We change how scores across prompts for the same class are combined at inference.

**这样问**　把方法开头压到读者能复现基线决策所需的最少先验。说清输入、冻结项、输出和被改变的位置，训练设置移到合适的小节。

[对读 · 方法中的预备知识](method-guide.md) · [回到目录](#按问题查找)

<a name="q26"></a>

### 26 方法全是操作，看不出为什么要做

找出旧信号区分不了的一对输入，再选择能分开它们的操作。若没有真实观察，可用由定义直接得到的反例，不能虚构测量。

**改前**

> We cluster the feature vectors. We rank examples. We choose one candidate from each cluster.

**改后**

> Individual entropy scores do not encode overlap between candidates. To limit repeated selections from the same region, we retain only the highest-entropy candidate in each cluster.

**这样问**　给每个核心操作找一处前文依据，写清原规则把哪两种情况混为一谈、现在增加什么判断。删掉只按代码执行次序串起来的报幕句。

[对读 · BSS · 从共同错误引入标签依据](methods/12.md) · [回到目录](#按问题查找)

<a name="q27"></a>

### 27 五个模块像五个互不相干的技巧

让标题跟着研究问题走。这里先构建共享与任务专属的表示，再交代推断时谁给权重、谁给类别证据。小算子放回各自服务的决定。

**改前**

> Our framework consists of accumulation, storage, projection, weighting and prediction modules.

**改后**

> We first derive shared and task-specific projections from accumulated and per-task statistics. At inference, the shared projection estimates task weights that scale the class scores from the task-specific projections.

**这样问**　把每个模块的输入、输出和所解问题列在稿外。正文归纳为两个相连的核心决策，写出第一步的产物如何进入第二步。真实并行的分支要写出汇合点。

[对读 · IntS² · 两部分如何相接](methods/16.md) · [回到目录](#按问题查找)

<a name="q28"></a>

### 28 公式前没有问题，公式后只是念一遍

式前说缺什么量，式后解释它改变了哪个判断。给一个可复算的边界值，读者能检查公式方向。此例的数值随预测类别改变的次数增加而降低。

**改前**

> We calculate the stability score as follows. The equation computes the stability score.

**改后**

> To measure label stability, let mᵢ count how many of K perturbations (K > 0) change the predicted class for input i. We set sᵢ = 1 − mᵢ/K, so a prediction that never changes receives a score of 1.

**这样问**　遮住公式检查为何需要这个量，再遮住解释检查符号能否复原。重写公式前后的句子，式后说明数值方向、边界或下一步用途，别逐字复述等号。

[对读 · 公式前后与计算路径](method.md) · [回到目录](#按问题查找)

<a name="q29"></a>

### 29 合句把先截断后求和写反了

用一个数值反例检验。两项贡献为 1 和 5，上限为 3，逐项截断再加得 4，先加再截断得 3。例中忽略偏置。方法句必须写清作用对象和先后。

**改前**

> We sum the contributions and cap the result at λ.

**改后**

> We cap each contribution at λ before summing the capped values to obtain the class score, leaving the bias unchanged.

**这样问**　对照公式或伪代码核实运算顺序、归一化轴、是否逐项和偏置处理。用两个数检验压缩前后是否等价。若原文确有算法错误，单独指出。

[对读 · SPCP · 方法 5.1–5.7，式 7–8](methods/03.md) · [回到目录](#按问题查找)

<a name="q30"></a>

### 30 一个符号多种用途，术语来回换

写出每个量的类型、索引范围和使用时点。逐项上限与图像级判别阈值各自命名。若在全文改名，同时核对图注、算法、附录，避免改动已有外部记号。

**改前**

> We apply the threshold to each contribution and use the threshold to classify the image.

**改后**

> We use λ to cap each contribution and τ to threshold the image-level detection score.

**这样问**　建立符号与术语对照，检查同名异物、一物多名、维度、首次定义和训练或推断时能否获得。返回修订正文及受影响的公式、图注位置。

[对读 · SPCP · 方法 5.2–5.3 中的 λ 与 τ](methods/03.md) · [回到目录](#按问题查找)

## 实验与证据

<a name="q31"></a>

### 31 主实验只报告涨了几个点

让两个解释竞争。若额外尾类样本是提升的必要条件，提升最大的划分就不能反而选得更少。只排除这一必要条件，不能据此宣称已经找到了真正原因。

**改前**

> Accuracy increased by four percentage points on split A.

**改后**

> On split A, accuracy rose from 71% to 75% even though the batch contained 10 tail-class examples instead of 12. The gain therefore did not require more tail-class annotations on this split.

**这样问**　用引言的核心判断重读主表，找出最能区分两个解释的一行或一列。把控制条件、关键读数和能排除的解释写成一个段落。不要只复读排名。

[对读 · 主实验如何选择关键列](experiment-guide.md#主实验--先决定哪一列决定胜负) · [回到目录](#按问题查找)

<a name="q32"></a>

### 32 百分比、百分点和优劣方向写混

先确认指标定义。此处 FPR95 越低越好，55.62 到 60.28 是升高 4.66 个百分点。百分比相对变化应除以原值，不能和绝对差混用。

**改前**

> Inference-only clipping improved near-OOD FPR95 by 4.66% on CIFAR-100.

**改后**

> On CIFAR-100, clipping only at inference raised near-OOD FPR95 from 55.62% to 60.28%, a deterioration of 4.66 percentage points.

**这样问**　逐项复算比较基准、原值、终值、单位、指标方向和平均方式。指出百分比与百分点、相对变化与绝对差的混用，并改回可核对的句子。

[对读 · SPCP · 实验 8.4，表 5](experiments/03.md) · [回到目录](#按问题查找)

<a name="q33"></a>

### 33 消融把两次不同的比较合成一句

先锁定同一行，再比较仅差一项的两行。移除匹配时两种检索方向出现取舍，结构项作用需要另设参照。两句留在同一分析段，保留各自指标。

**改前**

> The matching and structure losses consistently improve retrieval.

**改后**

> On FLICKR30K, removing the matching loss lowered text-to-image R@1 from 73.3 to 65.7 but raised text-to-text NDCG@10 from 73.0 to 73.7. With matching retained, adding the structure loss raised these scores from 67.3 to 73.3 and from 72.7 to 73.0, respectively.

**这样问**　给每个消融结论标出表中对应的两行和唯一改变项。比较基准一换就重新点名条件。有反向指标时写清取舍。若同时改变多项，不做单项归因。

[对读 · 图文检索 · 实验 8.3–8.5，表 V](experiments/20.md) · [回到目录](#按问题查找)

<a name="q34"></a>

### 34 可视化看着分开，就断言解释成立

描述图上能看见的对象、投影与对照，限定到展示的样本。若要讨论原空间邻域或总体误差，给出匹配的量化检验。下例只假设有二维图。

**改前**

> The visualization proves that our model eliminates class confusion.

**改后**

> In the two-dimensional projection, the displayed classes overlap less under our model than under the baseline.

**这样问**　先写图上能直接指出的变化、坐标与参照。把关于原空间距离、总体性能或机制的推断分开。缺少直接证据时，在稿外建议一项可以否证它的比较。

[对读 · 可视化的结论边界](experiment-guide.md#可视化--先写读者能在图上指出来的变化) · [回到目录](#按问题查找)

<a name="q35"></a>

### 35 一次均值领先就说稳定显著

这里每个划分只跑一次，划分间差异无法替代随机种子波动。直接写覆盖范围和一处失利。只有做了相应分析才能使用统计显著性措辞。

**改前**

> Our method significantly and consistently outperforms the baseline.

**改后**

> With one run per split, the method improved accuracy on two of the three splits and lowered it by one percentage point on the third.

**这样问**　核对重复次数、误差条、显著性检验和未获益的设置。把 consistently、significantly 等词逐个对应到可检验的证据，保留不支持主张的结果。

[对读 · 实验适用范围与反例](experiment-guide.md) · [回到目录](#按问题查找)

<a name="q36"></a>

### 36 拟议动机实验被写成已知原因

把已经观察到的结果、推断和待做的对照分开。下例标注预算相同，尾类数却未固定。可在相同预算和尾类数下再比较不同冗余程度的批次。改后仅陈述已核实的量，实验设计留给作者讨论。

**改前**

> Our controlled study proves that reduced redundancy drives the gain.

**改后**

> The selected batches covered more clusters on all three splits, but accuracy improved on only two.

**这样问**　把原文逐项区分为已观察、解释和拟议实验。正文保留有依据的最强判断。稿外设计一项控制关键混杂的比较，写清两个解释的不同预测及什么结果会推翻主线。

[对读 · 动机实验与证据的分工](motivation.md) · [回到目录](#按问题查找)
