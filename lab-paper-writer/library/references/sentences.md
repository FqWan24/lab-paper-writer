# 逐句教写 · 从读者的问题到下一句英文

**先按写作任务选原稿。** 摘要使用[任务范围、卖点与压缩示范](abstract-guide.md)及[22 篇原稿删句试读](../assets/abstracts.html)。引言使用[22 篇逐句写作指南与句位表](intro-guide.md)，从[离线逐句读](../assets/introductions.html)可直接切换原稿与段落职责。相关工作使用[分类与代表句指南](related-guide.md)和[引言与综述对读](../assets/related-work.html)，对照同一项工作在两处的取舍。方法另有[22 篇方法逐句写作指南](method-guide.md)与[80 页方法原版面对读](../assets/methods.html)。主实验、消融、可视化与后续分析先读[实验逐句指南](experiment-guide.md)和[22 篇原文与图表](../assets/experiments.html)。下文用一份连贯的改写示范讲解如何交付。实际写哪一句由本稿证据与两篇对读决定。

可在[离线逐句练习](../assets/sentences.html)切换至“跟写一篇论文”，点击每一句查看讲解，也可以先遮住答案。输入内容仅保留在当前页，关闭前可以导出。

## 实际交付时怎样教

讲解用本次作者的文字和事实，先给可直接阅读的连续正文，句子讲解另放。遇到较长的稿件，把讲解放到独立的逐句笔记中。若只在聊天里交付，就按段落排表，句序与正文对应。用户只要成稿时省略展示，仍做同样的检查。第一阶段尚未选定故事时，只拆中文构思与用户自己写出的句子，保留先讨论再成文的约定。

1. **定位。** 按段落与句序编号，例如 3.2。让作者能用几个英文原词找回它。用自己的话说清这句解决哪个具体疑问。只说“承上启下、引出方法、增强逻辑”无法让作者重写这句。
2. **承接。** 指出从前一句接回的实际对象。为何把它放在主语、让步从句或句首状语？段首要接上一个自然段的具体决定。首段首句交代场景里谁需要做什么。
3. **落笔。** 点出本句新加入的核心谓语和必要条件。告诉作者哪个词固定了比较对象、标明时点或约束因果。必要时指出中文意思很接近的两种英文为什么会导向不同判断。
4. **交接。** 具体写出下一句最需要补什么，或段尾已经回答哪一项目标。若删除本句不影响理解，示范删或并。缺少前提时补足依据，区分报告未提供、推理遗漏和措辞不当。
5. **迁移。** 全文逐句都给解释，但每轮只挑一处薄弱点让作者尝试。给一个新条件，教作者据此换主语、谓语或参照。问题可以跳过，不要求作者逐句回答。用户要自己练时先遮住答案，等其尝试后再示范。

**推荐格式。** 每一行对应成稿中的一句，列出“句位与英文片段｜上句交来的对象与本句新判断｜具体措辞的作用及下句要补什么”。把同一句的多项工作压在一行，少重复原句。只改已有一句时，直接指出原句缺口、给一个可替换句并示范怎样接上下文。长文以实际修订稿的句子为准，图注、公式后的解释和跨段交接都要照顾。不要在英文正文里插教学编号。

**用三句话示范如何教。** 以下为虚构的选帧研究。假设每段视频固定标十帧，五个测试集的结果方向一致。

> Confidence-based sampling prioritizes frames whose predicted labels are most reliable. However, at a fixed annotation budget, selecting the most confident frames improves label accuracy but covers fewer distinct actions than uniform sampling. Figure 1 shows this trade-off on all five datasets when both methods select ten frames per video.

| 句位 | 教作者怎么下笔 | 删掉后会少什么 |
|---|---|---|
| 1 | 主语先写选择规则，prioritizes 后明确它保留什么。这样下句才知道先承认什么收益。 | 如果上段已经交代过这层信息，就让上段末句承担，不再重复。 |
| 2 | at a fixed annotation budget 固定预算，两个并列谓语给同一干预的相反结果。than uniform sampling 给两项变化同一参照。 | 只写覆盖率下降，会丢掉更准却更不全的反差。把第二项改成 overfits 会额外声称一个没有验证的机制。 |
| 3 | this trade-off 一次接回两个方向。把具体的十帧和五个数据集放到读图句，避免转折句负担过重。 | 读者无法核对比较条件与覆盖面。接下来应解释同一动作的重复帧为何不能增加动作覆盖。 |

## 为什么有的转折只要半句，有的要多写两句

先辨认前一段究竟留下什么预期。写下“**谁做什么 → 哪个条件失效或哪两件事分不开 → 直接影响哪个决定 → 如何影响首段目标**”。只写有证据的箭头。若两个相邻环节的主语、时点和证据相同，尝试合句。换了样本、度量、参照、因果层级，就给读者一句解释，通常仍在同一自然段。

| 想写的关系 | 用法 | 最容易写错的地方 |
|---|---|---|
| 指出现有决策的依赖 | rely on + 前提，再用 that 或 when 限定何时失效 | 用 existing methods 开头却只适用于其中一个步骤 |
| 方法动作直接造成后果 | 让完整分句先交代动作，再用 leading to 或 resulting in 接名词短语 | 同时出现两个相关读数并不足以写成因果。修饰对象不清时直接另起一句 |
| 同一次比较呈现一得一失 | 同一主语用 but 连接谓语。两组各有自己的主语时用 whereas | 把两组绝对值的高低写成两组各自相对基线的降幅 |
| 从现象解释原因 | 先给事实，再用另一句交代解释或检验证据 | as 或 because 会把原因写成已成立。若只知道先后，写时间关系即可 |
| 一个反例推翻保证 | 写 A does not guarantee B，再给 A 成立而 B 失败的情形 | 不成立的是充分性。不能据此宣布 A 一直无用 |

去看[原句对读](however.md)的 04.1、04.2、15.1、16.1 和 17.3。先遮住中文解释，指出每句的语法主语、核心谓语与直接后果。若没有后果，判断前句是否已经给出、下句是否补了，还是这里只需要换研究路线。

## 从同一篇论文看清每一句怎样交给下一句

下列 33 句取自[ITP 英文教学稿](structure.md)，包括四段引言、相关工作一段、两部分方法交接和实验分析一段。都是按材料新写的示范，原论文的真实转折见[17 ITP](however.md)。句数只用于对照。新稿按研究事实决定每段句数。阅读时可先通读左列，再看作者怎样把相邻句接起来。

### 第一段　为什么要把陌生输入挡下来

| 句位与英文示范 | 这句为什么这样写 | 换成你的论文 |
|---|---|---|
| **1.1** A classifier deployed in an open environment may encounter objects outside its training categories. | 开篇先写谁在什么环境下工作。`deployed in an open environment` 紧跟分类器，解释它为何会碰到训练类别之外的物体。句尾留下这个陌生物体。 | 你的模型投入使用后，会遇到训练时没覆盖的什么情况？ |
| **1.2** Assigning such an object to a familiar class with high confidence makes it difficult for a downstream system to recognize that the prediction is unreliable. | `such` 接回那个物体。用 `Assigning … with high confidence` 整体作主语，把下游难以察觉错误的原因落在一次过于自信的归类上。下一句才有理由引出拒识。 | 哪个动作让下游更难发现错误？ |
| **1.3** Out-of-distribution (OOD) detection addresses this problem by rejecting unfamiliar inputs while retaining in-distribution (ID) samples for classification. | `this problem` 接住下游的困境。`by rejecting … while retaining …` 一起写出拒绝陌生输入和放行已知样本，同时定义 OOD 和 ID，供下段比较方法。 | 如果把所有输入都拒掉，哪半句能判它失败？ |

### 第二段　为什么会走到按贡献筛选权重

| 句位与英文示范 | 这句为什么这样写 | 换成你的论文 |
|---|---|---|
| **2.1** Existing detectors differ in where they intervene to separate ID and OOD inputs. | 把上段的两个动作合成共同目标 `separate ID and OOD inputs`。用 `differ in where` 预告按干预位置来讲，读者接下来会找每类方法改了哪里。 | 你能用同一个问题问完接下来的每类方法吗？ |
| **2.2** Training-time methods shape the classifier for this purpose but require access to the training process. | 先答在训练时改分类器。`but require access` 把代价紧贴做法，读者自然会问，手里只有已部署的模型怎么办？ | 缺了哪项条件，读者才需要下一类办法？ |
| **2.3** Post-hoc methods can instead score the outputs of a deployed model, although these outputs already reflect contributions from redundant parameters. | `instead` 回答无需重训也能给输出打分。`although these outputs` 复用刚提到的输出，指出冗余参数已参与计算，给下一句一个要减少的影响。 | 只写“效果有限”，读者知道下一步该动哪个量吗？ |
| **2.4** To reduce their influence, contribution-based pruning retains the weights that contribute most to predictions on ID data. | 把减少冗余参数影响的目的放句首。主句写剪枝留下权重，`that contribute most` 再限定按 ID 预测贡献挑谁。下一句就能追问入选后做什么。 | 读者能据此说出谁会入选、凭什么入选吗？ |
| **2.5** This selection provides a compact set of weights for scoring subsequent inputs. | 用 `This selection` 把上句的筛选动作变成主语，再用 `for scoring subsequent inputs` 写出用途。按过去表现选出的一批权重，将给后来的输入打分。下段就查这批权重。 | 你的筛选结果还会用在哪些新样本上？ |

### 第三段　为什么入选了还要再看这一次

| 句位与英文示范 | 这句为什么这样写 | 换成你的论文 |
|---|---|---|
| **3.1** However, some OOD inputs elicit unusually large responses from the very weights retained for their contributions to ID predictions. | `the very weights` 强调偏偏是上段选中的权重。`some` 限定输入范围，`elicit` 直接断言观察到的异常高响应。图接下来要说明“异常”相对谁而言。 | 把“入选权重”换成“模型参数”，会丢掉哪层意外？ |
| **3.2** Figure 1 illustrates this behavior for weight 287 in the airplane classifier of a DenseNet-101 trained on CIFAR-10. | `this behavior` 回指高响应。`illustrates` 表明图举了一个例子。把模型、训练集、飞机类和第 287 号权重交代清楚，下句就能固定它，只换输入。 | 读者要在图中找到同一个比较对象，需要哪几个标记？ |
| **3.3** Although selected for its contribution to airplane predictions, this weight occasionally responds to texture images with contributions rarely observed on airplanes. | 用让步从句重提它因识别飞机而入选，主句却写它在纹理图上偶尔达到真飞机上罕见的贡献值。`rarely observed on airplanes` 给“高”定了参照。接着要解释高了有何后果。 | 你的“异常”是跟同一对象在哪种条件下的表现比？ |
| **3.4** By raising the airplane logit, these responses make the texture images look more like ID inputs to the detector. | `these responses` 接回高响应。`By raising the airplane logit` 先写它推高飞机类得分，再写纹理图在检测器看来更像 ID。读者由此看见误接收风险。 | 删掉这句，从权重的读数到检测器的错误，中间少了哪一步？ |
| **3.5** Rejecting these inputs while retaining useful evidence for known classes therefore requires assessing when a selected weight provides credible evidence for the current prediction. | 重用首段的 `rejecting … while retaining …`，这次要挡住纹理图，又保留有用的分类证据。`requires assessing when` 由此引出下段的任务，判断入选权重这一次是否可信。 | 如果只把固定名单再缩短，哪个判断仍然做不了？ |

### 第四段　两步怎样接起来，结果怎样回答开头

| 句位与英文示范 | 这句为什么这样写 | 换成你的论文 |
|---|---|---|
| **4.1** We propose Instance-Aware Test Pruning (ITP), which uses class-specific contribution statistics to decide both which weights to retain and when to suppress them. | 上段问何时可信，这里用 `which` 从句交代 ITP 依据各类的贡献统计做决定。`both which weights … and when …` 并列“留谁”和“何时抑制”，也定下后两句的顺序。 | 遮住方法名，读者还能说出两个决定各是什么吗？ |
| **4.2** We first remove weights with low mean contributions to their respective classes. | 先答“留谁”。`remove` 直接说去掉哪些权重，`low mean contributions` 和 `their respective classes` 交代看均值、按所属类别看。留下的权重交给下一步。 | 第一步做完后，第二步只需检查哪些对象？ |
| **4.3** For each test input, we then compare the contribution of each retained weight with its own ID distribution and suppress unusually large contributions before scoring the input. | 把每次都变的测试输入放句首。`each retained weight` 接上一步，`its own ID distribution` 指明各自的参照。`before scoring` 说明何时压低过大贡献，下一句才能单看这一步的收益。 | 读者能说清拿谁和谁比、在打分前还是打分后干预吗？ |
| **4.4** On ImageNet-1k with ResNet-50, this second step reduces the mean false positive rate across four OOD datasets from 33.96% to 22.51% at a fixed ID acceptance rate of 95%. | 句首先交代这次换用 ImageNet-1k 和 ResNet-50。`this second step` 指在已有粗筛上加逐例检验。固定 ID 通过率为 95%，用 `from … to …` 报告四个 OOD 数据集的平均误接收率从 33.96% 降至 22.51%，回答首段的双重目标。 | 如果省掉 95%，怎么排除只是把更多已知样本也挡在了外面？ |

### 相关工作　怎样做到一篇一句，又不写成目录

| 句位与英文示范 | 接住什么，又往前推了什么 | 给作者的检查 |
|---|---|---|
| **R1** Post-hoc detectors can either read the output of a fixed classifier or modify which weights contribute to it. | 用 either … or … 画出同一个分类器的两个干预位置，读取输出与改变输出的来源。 | 下面每个代表作都能放在这个比较轴上吗？ |
| **R2** MSP uses the highest softmax probability as a measure of confidence. | 把第一类的依据说实。uses 后的量和 as 后的用途共同定义方法，省去空泛评价。 | 另一篇论文若也读分数，怎么区分它们读取的量？ |
| **R3** The energy score aggregates evidence across class logits, which can still reflect the influence of redundant weights. | 从最高概率换到各类 logits。which 回指 logits，把冗余权重已经影响输出的局限留给下句。 | 这半句局限能解释下一类为什么要改计算过程吗？ |
| **R4** DICE reduces this influence by selecting weights according to their contributions on ID data. | this influence 回指冗余影响，by 后的按贡献筛选是对它的回应。用一个谓语完成转向。 | 若删掉上一句的尾部，this influence 还有具体所指吗？ |
| **R5** LINe uses Shapley values to refine the selection of weights and neurons. | 用新的评分依据和增加的选择对象交代同类中的进一步改进，承认最近工作已把筛选做得更细。 | 哪个进展不能再据为自己的创新？ |
| **R6** For a weight that survives selection, we further examine whether its contribution on the current input is typical of its ID class. | 把已入选的权重前置，只改变判断的时间尺度。读者知道本文接手在哪一步。 | 把这一句改成“继续改善检测”，读者还能想到逐输入复查吗？ |

### 方法　两项设计之间怎样避免只剩 Then

| 句位与英文示范 | 接住什么，又往前推了什么 | 给作者的检查 |
|---|---|---|
| **M1** For each weight connecting feature i to class j, we estimate the mean and standard deviation of its contribution using training examples from class j. | 先定义权重连向哪个类，using 限制估计均值和标准差时只用该类样本。为后面两个尺度共用的参照定范围。 | 换成所有类别一起估计，读数含义会怎样变？ |
| **M2** Ranking the weights by their mean contributions gives a fixed mask that removes weights with little support for their classes. | 接回均值。将排序写成主语，谓语交付固定掩码，定语从句写明它删掉什么。 | 读者知道这张掩码依不依赖当前输入吗？ |
| **M3** The mask identifies which weights to retain across inputs, but assigns the same decision to an airplane and a texture image. | 沿用刚得到的掩码，but 后用飞机与纹理图指出它无法区分的情形。第一步的输出成为第二步的理由。 | 只说“进一步提升性能”，第二个模块还有理由吗？ |
| **M4** To distinguish these inputs, we standardize each retained weight’s current contribution using the class-specific statistics estimated above. | these inputs 接回两个输入，retained 说明只查谁，using 复用已估计的类别统计。 | 哪个量是训练时得到的，哪个量必须等测试样本到来？ |
| **M5** A large positive deviation indicates that the weight contributes more to the class score than it typically does on examples of that class. | 解释标准化值的正方向和基准，读者才知道为什么不惩罚所有偏离。 | 把 positive 去掉是否会误导读者使用双侧检验？ |
| **M6** We suppress contributions above the chosen threshold for this input and compute the detection score with the remaining weights. | this input 限定只对当前输入抑制，remaining weights 把处理后的量送回检测分数。 | 读者能由这一句复原决策顺序吗？ |

**遇到公式。** 公式上句先写为什么缺这个量。式中给出可复算的定义。式后用一句解释方向、退化条件或指向下一个操作。符号若只在式后出现一次，说明它的具体范围。方法里的计算细节见[方法与符号](method.md)。

### 实验　怎样把数字变成对前文的回答

| 句位与英文示范 | 接住什么，又往前推了什么 | 给作者的检查 |
|---|---|---|
| **E1** We examine whether the input-specific test still improves rejection after redundant weights have been removed. | 用 after 锁定“已经粗剪”的前提，still 表明要查在这一步以后额外复查是否还有价值。 | 如果只与原始基线比，还能回答这个问题吗？ |
| **E2** On ImageNet-1k with ResNet-50, the test reduces the mean FPR95 from 58.41% to 51.38% without preliminary pruning and from 33.96% to 22.51% with preliminary pruning (Table 3). | 先锁定模型与数据，再以 without 和 with 并列两组起止值。读者能在相同粗剪状态下算出细剪的边际变化。 | 从哪两行读出 7.03 和 11.45 个百分点？ |
| **E3** The larger reduction after pruning suggests that even weights selected for their high ID contributions leave room for further rejection. | 主语接回两组降幅，after pruning 点出差异发生在哪里。谓语限定在已筛过的权重仍有改善空间。 | 若要宣称逐例复查一定胜过同等数量静态剪枝，还缺哪条对照？ |
| **E4** On Textures, Fig. 3(b) locates this change in the high-score tail, where fewer OOD samples overlap with accepted ID inputs. | 从四个数据集的平均数缩到一个具体分布，where 指向高分尾部的重叠。解释任务收益出现在哪里。 | 这张图能解释哪个数据集，能否替全部数据集下结论？ |

### 摘要和结论怎样压缩

摘要按任务约束、前人做法与局限、最强发现、两个设计的联系、可验证结果来选句。信息很近时合写，缺少设定就补一层。结论只回收读过全文才更清楚的判断，参照[英文段例 17](paragraphs.md)。正式讲稿逐句对应作者实际的摘要和结论，不要求两者重复同一套句子。
