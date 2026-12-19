# 把引言里的判断写到方法的每一个操作里

[按原版面逐句对读](../assets/methods.html) · [符号检查和完整英文小节](method.md) · [引言逐句写法](intro-guide.md) · [实验逐句写法](experiment-guide.md) · [协作阶段](../guide.md)

**一段方法写完，读者要能说出这一步凭什么区分前文混在一起的两种情况，以及区分之后究竟改了什么决定。** 读者能照公式算出结果，却解释不了为什么要算这个量，段落就还停在操作说明。

本页提供选例、动笔、改稿和交付办法。末表列出 22 份逐段讲义。句位 7.2 表示该篇方法讲义的第 7 个段落或独立论证单元第 2 处，式号沿用 PDF。点句位看原版面。不同论文的段号独立，和引言的段号也分开。

## 构思时就试着解释操作

首次讨论技术报告，先在内部把最有辨识度的操作还原到一个具体决定。取报告中的一个对象，把现有做法用在它身上，再看新操作在哪里第一次产生不同结果。简述为什么这个区别会妨碍引言首段的目标。如果两种故事都能解释总成绩，优先考虑能解释这次分歧、预言哪个条件下差别消失的讲法。只用中文和作者讨论最关键的一处，主线确认前不写英文方法。

写或改方法时，先找两篇。第一篇看它怎样从类似的困难引出操作，第二篇看与本稿相同的计算关系，例如先估计后使用、共用求解器、训练与测试换输入。读具体讲义中相邻两段、关键式前后、模块交接处的实际句序。打开对应页核对英文与数学版面，尤其是上下标、转置、求和域和条件分支。每篇的“原文版面”都在 Skill 内，可直接查看，无需回到 PDF。选择依据和借到的关系只放在稿外讲解中。

### 写前用两句话定下两部分

**第一句**说清已有量能回答什么、仍混淆哪两种情况、第一步新增什么可用的依据。**第二句**说清拿到这项依据后，读者仍做不了哪个决定，下一步怎样把它落实到损失、更新、采样或预测。若第二步并不接收第一步的输出，就说明它补上哪项仍未满足的要求、两路在哪里相遇。

| 报告里最突出的变化 | 第一部分交给读者的东西 | 第二部分为什么值得单独展开 | 先读这两处 |
|---|---|---|---|
| 已有指标把两类样本混在一起 | 增加能区分两者的测量 | 有分数仍需决定怎样用它改变训练数据 | [BSS 7.1–9.1](methods/12.md) 与 [PAF 3–5、12–13 段](methods/05.md) |
| 数量与选择依据分别变化 | 一侧应获得多少更新名额 | 知道名额还得选出真正值得更新的参数 | [AMSS 10–14 段](methods/01.md) 与 [AUG 8–11 段](methods/19.md) |
| 测量发生在使用之前 | 当前样本或当前批次的诊断值 | 读者要知道何时能用、是否重算、哪次输出参与学习 | [IPRM 13–19 段](methods/14.md) 与 [NISP 6–12 段](methods/15.md) |
| 某项信息被压缩、丢弃或遗忘 | 一组可以保留的状态、历史教师或任务分支 | 推理时用户不会给出正确模块，或训练时还要决定具体学哪部分 | [GR-LoRA 11–14 段](methods/11.md) 与 [PSKD 5–10 段](methods/10.md) |
| 前一阶段解决冷启动或缺少参照 | 一份能给第二阶段使用的初值、记忆或标签 | 必须解释继续学习、冻结、检索、再注入分别改变谁 | [TAI++ 4–8 段](methods/21.md) 与 [MDCEE 9–12 段](methods/18.md) |
| 并行约束各自解决一件事 | 一项约束已达到的效果和仍存在的缺口 | 另一项作用在不同的对象或时点，共同进入一次更新 | [ANGA 19–21 段](methods/04.md) 与 [图文检索 11–13 段](methods/20.md) |
| 同一个原理在两种范围使用 | 共同求解器和两组不同来源的统计量 | 归一化范围、信息可靠度与融合时机决定如何使用 | [IntS² 10–16 段](methods/16.md) 与 [TaAM-CPT 8–11 段](methods/22.md) |
| 理论揭示了可干预对象 | 一个受条件限制的性质或理想目标 | 实际训练缺哪个量、如何估计、如何把优化方向传进去 | [AOE 13–18 段](methods/07.md) 与 [TCMax 7–15 段](methods/09.md) |

### 在真正需要转折的地方停下来

**遇到“为什么还要这一步”，写最小反例。** 一致性高的两支也能一起答错，所以只按一致性会把一部分不可靠样本排在前面，标签相关损失才有独立用途。若原报告无法排除两种情况，明确缺的是一个量、一项研究依据还是一组对照。不要把待验证的机制写成已有观察。

**遇到“这个工具别人早已用过”，写新任务里它服务的判断。** [19 AUG](methods/19.md) 中，增加分类器用于补足弱侧分类能力。若编码器共享，新增头还改变旧头接收的特征。把这层联动写出来，读者才知道为什么只拟合残差仍需维护旧头。判断贡献时问引入该原理后哪个原有困难终于可以处理。

**遇到“步骤太多”，在改变决策或可用信息时换段。** 提特征、算内积、选 Top-K、求均值若共同生成一条记录，就按一条计算路径写。切到如何跨批更新、如何读取这条记录时才需要新的任务句。只因插入一条展示式、一个 where 或一个缩写而换段，会把读者刚刚建立的联系切断。若两种算法是备选实现，先给共同接口，再平行说差异，避免让读者执行两遍。

## 从开头写到推理，每个句位做什么

按本稿需要选用下面的句位。同一段内可以合并相邻职责。新稿默认两个核心部分，预备知识、框架图、训练与推理收束、必要理论不计为新增模块。保留原始研究的真实步骤和共享关系。

| 所在段 | 句子怎样依次推进 | 下句为什么能接上 |
|---|---|---|
| 预备知识 | ① 当前阶段能看见什么。② 给输入、标签、索引和粒度。③ 用原有计算得到本文将改变的量。④ 举出该量遗漏的区分，停在这里。 | 原方法的最后一个有效输出就是新方法的起点。若改推理，先给训练后留存的状态。若改 CLIP 候选，先说明原提示、编码、比较和候选集合。见 03、08、16、17。 |
| 总览 | ① 将引言第三段的后果缩到一个具体判断。② 给统一原则。③ 第一步产生什么。④ 第二步用它做什么，训练或推理在哪里结束。 | 同一输入走一遍就能复述两步。图中可以有很多操作，正文只命名两个需要解释的决定。见 10、11、21。 |
| 第一部分开头 | ① 承认原量能解决的部分。② 给一个不能区分的具体情形。③ 由情形推出还要捕捉哪项信息。④ 说明已有数据中谁能提供它。 | 下一句的动词已经被限定，如比较两个视图、积累类别统计、估计当前强度。见 05、12、18。 |
| 第一部分主体 | ① 固定一个样本、任务或批次。② 给比较对象、取值范围和运算理由。③ 用式子定义中间量。④ 只解释新符号与最容易看错的性质。⑤ 说清该量大、小、为零时接下来有什么区别。 | 给出可以复用的名词和一个真实读法。只说输出更有判别性，第二部分拿不到可操作的条件。见 03、07、14。 |
| 两部分交界 | ① 收回已经获得的量或能力。② 点明在新条件下仍缺什么。③ 用旧量作下句主语、输入或对照，给出下一步选择。 | 若没有新缺口，直接以第一步产物起句。若两路并行，写共同输入与不同职责。见 01、04、11、16。 |
| 第二部分主体 | ① 声明这个决定发生的时点。② 展开选择、权重或校正。③ 把结果代回原更新或原判别式。④ 说明哪一项改变、哪些能力或路径保留。 | 后续可以直接写总目标或最终分数。若一个样本在两侧得到矛盾的动作，先核对条件分支。见 14、15、17、19。 |
| 优化和推理收束 | ① 先合并同一目的下的分项，再写总式。② 点名可更新、冻结、阻断梯度和仅缓存的量。③ 说明换到测试时哪些量消失、哪些沿用。④ 给候选集合、分数方向及最终决定。 | 可从结果表中的变体逆向还原训练和推理，尤其核对多标签、任务未知和无真值情形。见 02、06、10、21、22。 |
| 必要的理论解释 | ① 明确待说明的现象。② 写假设与对象。③ 给界或结论。④ 翻译它约束的那个量。⑤ 说清怎样影响具体操作，证明细节给出可查位置。 | 界只支持界中的对象。梯度、分数、损失差的性质与任务精度之间若缺证据就分别陈述。见 07、09、11、19。 |

## 公式前后最容易断的五处

| 读者停在哪儿 | 式前给什么 | 式后第一处补什么 | 后一句拿它做什么 |
|---|---|---|---|
| 为什么要比较这两个量 | 给相同样本上的两端预测，说明要识别哪类分歧 | 标出分布方向与小值含义。非对称散度不能默换两端 | 写哪个分支会得到更大权重，再进入同批重算。见 [14 的 14.1–16.2](methods/14.md) |
| 为什么只改这一项 | 先展开旧式，让能造成过大的项单独可见 | 新阈值作用在哪个粒度。给一个退回基线的极限 | 把改写的项代回实际下游得分。见 [03 的 5.1–5.7](methods/03.md) |
| 归一化在谁之间发生 | 先固定查询，再写候选和集合边界 | 解释分母在枚举类别、任务、视图还是两个对照 | 说明从哪个集合取最大、汇总或再加权。见 [16 的式 9–13](methods/16.md)、[18 的式 7 和 11](methods/18.md) |
| 同一公式为什么出现两次 | 第一处写全计算，第二处先指出变了哪个输入、条件或索引域 | 比较两次产物的含义及寿命，能复用的记号保留 | 明确后文到底读哪一次输出。见 [14 两遍前向](methods/14.md)、[21 两阶段提示](methods/21.md) |
| 为什么要把几项加起来 | 每项先对准一个失败情形和一组实际参与的样本 | 给系数的位置、优化对象、哪一项不传梯度或在哪个阶段停用 | 展示最后组合进入训练的入口，避免只给损失清单。见 [02 式 6–8](methods/02.md)、[10 式 4 与 9](methods/10.md)、[20 的结尾](methods/20.md) |

**英文和数学共同构成句子。** 先用主句说明动机和量的来源，动词选择取决于数据关系。已有对象用 *given* 或 *using* 接回，首次引入局部符号用 *let … denote*，新定义用 *we define*，带假设的推论用 *under …*。式子接续小写 *where* 时，按同一句处理，在式尾保留逗号，释义完毕再落句号。下一句独立解释性质时让式子以句号收束。多个新量最好按读者遇到的次序说明，已定义的量只在语义或范围改变时复述。句首反复使用 “This can be formulated as follows.” 时，改用有对象的动作引出公式。

## 连写示范一　从操作清单到一段能解释选择的英文

对读 [12 BSS 的 6.3–9.1](methods/12.md) 和[第 8 段的式 6](../assets/methods.html#12/8.3)。以下按原稿的计算关系重新组织，改用便于教学的局部记号，展示的是使用固定排序的情形。实际论文需保留自己的记号、数据范围与引用。

**报告里的信息。** 计算两路预测余弦相似度和带标签的总损失。分别做极差归一化，相减后排序，先取排序靠前的样本。

**照步骤写会丢什么。** “We first compute the cosine similarity and the training loss. We then normalize them and calculate a balance score. Finally, we use the score for scheduling.” 读者知道有两个数，却不知道为什么需要第二个数、正负号为什么这样放，以及高分会让样本在哪个时点出现。

**改写后的两个相邻段落**

The two modalities describe the same training example, so agreement between their predictions provides a natural measure of consistency. Both branches can nevertheless assign high confidence to the same incorrect class. To distinguish such agreement from agreement supported by the label, we pair the cosine similarity \(a_i\) between the two prediction vectors with the supervised training loss \(\ell_i\) on example \(i\). Let \(A=\{a_j\}_{j=1}^{n}\) and \(L=\{\ell_j\}_{j=1}^{n}\) collect these quantities over the training set. For nonzero ranges, we define the balance score as
\[
s_i=\frac{a_i-\min A}{\max A-\min A}
    -\frac{\ell_i-\min L}{\max L-\min L}.
\]
Rescaling the two terms places them on the same scale. Among examples with equal agreement, a lower supervised loss yields a higher score.

We use this ordering to control which examples enter training first. In the fixed schedule, we rank the examples once by decreasing \(s_i\) and draw early batches from the top of the ranking. As training progresses, we expand the eligible set to include lower-scoring examples.

| 句位 | 这句怎么写，为什么不能跳 |
|---|---|
| 1.1 *the same training example* | 先固定同一个对象再比较两个输出。若两路描述不同样本，用它们的一致性衡量该样本已失去依据。 |
| 1.2 *the same incorrect class* | 把“两支都错”压到一个可想象的反例，上一句的高一致现在有了两种含义。 |
| 1.3 *To distinguish …* | 读者此刻需要正确性依据，因此把标签和损失一起引入，给相似度与损失各一个样本下标。 |
| 1.4 *over the training set* | 先定义极值在哪一组数据上取，避免把训练集归一化误读为逐批重新计算。 |
| 1.5 *For nonzero ranges* 和展示式 | 分母必须非零。若实现有常数列处理办法，在此写真实规则。原稿没有明确的分支不能擅加数值。 |
| 1.6 *on the same scale* | 回答不同量纲为什么能相减，避免逐项念一遍分式。 |
| 1.7 *with equal agreement* | 固定其中一个量看另一个，读者自己就能验算减号方向。还给下一段确定了谁排在前面。 |
| 2.1 *this ordering* | 接住上一段的大小关系，将评分的用途改写成哪个训练样本先出现。 |
| 2.2 *once* 与 *early batches* | 明确固定方案的排序频率、取样端和时点，让它与随模型反馈变化的调度可区分。 |
| 2.3 *expand the eligible set* | 给出后续低分样本如何进入，避免写成永久丢弃难样本。正式稿继续给出实际比例和抽样规则。 |

最后做一个反事实检查。若把这段交给 [14 IPRM](methods/14.md)，分数就不能被解释为控制样本先后。IPRM 需要写的是同一个批次为什么重算，第一次前向产生哪些依据，第二次前向产生哪一项损失。决定一换，整段的主语、比较时点和最后一句都应跟着换。

## 连写示范二　公式后用一句话把读者带到下一步

[03 SPCP 的 5.1–5.7](methods/03.md) 把阈值作用层次、边界情形、下游使用写在一起。下面将其关系压成教学示例。设分类器第 \(c\) 类的 logit 已写为 \(z_c(x)=b_c+\sum_j r_{cj}(x)\)，其中 \(r_{cj}\) 是第 \(j\) 项的带符号贡献。

A large positive contribution from a single feature can dominate the class score. We therefore cap each contribution before summing over features,
\[
\tilde r_{cj}(x)=\min\{r_{cj}(x),\lambda\},
\qquad \tilde z_c(x)=b_c+\sum_j\tilde r_{cj}(x),
\]
where \(\lambda\) bounds individual contributions. Terms below the cap remain unchanged, and the original logit is recovered as \(\lambda\) tends to infinity. We use the modified logits to compute the classification loss.

首句先找风险所在的最小单位。第二句的 *before summing* 规定操作次序，右式把新量接回分类器。*where* 只解释新阈值，下一句用极限说明改动边界。末句指出真正被损失读取的量。若改成先求和后截断，算法已经变了。若继续写检测，还要另交代检测分数和整图决策阈值。

### 三种容易误用的交接句

- **初值交接。** [21 的 5.1–5.3](methods/21.md) 可以写 “We initialize the visual prompts with the class-specific prompts learned in the first stage and jointly update them with the text prompts.” *initialize* 交代继承，*jointly update* 排除冻结的误读。只有在两阶段参数身份一致时才可这样写。
- **存储与读取。** [16 的 10.1–11.3](methods/16.md) 可以写 “We update the shared projections after each task and retain a separate projection pair for each observed task. At inference, the task identity is unknown, so we estimate task relevance from the shared scores.” 第一处写生命周期，下一处先换信息条件再给估计依据。
- **问题互补。** [04 的 19–21 段](methods/04.md) 可以写 “Aligning the gradients controls how reconstructed examples affect the update. The reconstruction still lacks semantic details available in the retrieved neighbors. We use these neighbors to condition the prompts supplied to the model.” 第一处说明梯度修正能管到哪里，第二处指向另一个仍缺的对象，第三处接回先前邻居。新稿应再按实际计算图交代前向与反向顺序。

## 跨领域试写　同一批候选经过打分和归一化，哪句话能让两步连起来

以下为虚构的流式检索报告，独立于原稿统计。借 [12 的 7.1–9.1](methods/12.md) 以一次误排引出第二个依据，借 [16 的 14.2–16.6](methods/16.md) 拆开候选集合与权重。这里的有效性检查只依赖公式，无实测性能主张。

At time \(t\), the cache contains a unit embedding \(v_i\) and timestamp \(t_i\) for each past segment \(i\) in the current window \(C_t\). Ranking by similarity alone places an old duplicate ahead of a slightly less similar recent segment. To account for age, we score each segment against the current unit embedding \(q_t\) as
\[
s_i=q_t^\top v_i-\lambda(t-t_i),\qquad i\in C_t,
\]
where \(\lambda>0\) sets the penalty per unit of time. A newer segment outranks an older one when its similarity deficit is smaller than the difference in their age penalties.

For a nonempty cache, let \(S_t\) contain the indices of the \(\min(K,\lvert C_t\rvert)\) highest-scoring segments, where \(K\) is a positive integer. We normalize the scores over the selected set to form the retrieved representation
\[
r_t=\sum_{i\in S_t}\frac{\exp(s_i/\tau)}{\sum_{j\in S_t}\exp(s_j/\tau)}v_i,
\]
where \(\tau>0\) is the softmax temperature. If the cache is empty, we return \(r_t=q_t\).

**第一段。** 开头给缓存中已有的信息，第二句只改变时间和相似度的相对优势。第三句才引入年龄惩罚，式后解释每单位时间的代价。末句给出旧片段和新片段会互换次序的条件，因此 *highest-scoring* 能在下段直接接住它。

**第二段。** 先把排序结果变成有边界的集合。下一句只在入选项内做归一化，分母与外层求和的索引域相同。若只有一项入选，它的权重应为一。空缓存由最后一句另外处理。报告没有给截断处并列规则，若重现依赖该规则就查实现，不随意指定。

## 符号要沿计算路径维护

| 每次改写追踪什么 | 正文应出现在哪里 | 试一次就能发现的错误 |
|---|---|---|
| 对象名称、符号、类型、形状 | 新对象首次使用前或所附公式紧接的 where，通用记号在先验，局部变量临用再给 | 给 x 代入一个批次，检查 i 是样本还是类别。用矩阵实际行列验乘法，见 22 式 1 与 7 之间的相似度矩阵。 |
| 索引域与固定项 | 在求和、排序、取极值、归一化之前说明固定谁和遍历谁 | 遮住分子看分母，18 的式 7 枚举 C 类，式 11 只含两个文本对照。 |
| 尺度、符号、阈值和等号 | 阈值首次定义时说明高分代表谁，式后写保留或抑制哪个对象 | 输入一个极大值和边界值，分别走一遍文字、展示式和算法。17 右尾异常要被去掉，保留掩码的方向与异常判断相反。 |
| 训练状态与梯度 | 目标之后声明哪些参数参与哪一次更新，何处只取数值、何处冻结整网 | 02 的前向分数拉齐后，偏移量若参与反传，梯度路径就变了。参数冻结也不等于输入端完全没有梯度。 |
| 状态何时产生、保存、读取 | 训练转测试、前后两次前向、教师替换、逐任务累积时写清时点 | 将测试标签和真实任务编号遮住再跑一遍。若无法从剩下的量做决定，缺的是推理规则。 |
| 文字与伪代码版本 | 正文说明规则，算法按执行顺序列出。二者比较同一条件下的接收对象 | [19 的 11.2–11.4](methods/19.md) 正文在差值大于阈值时给视频加头，算法 1 第 10–12 行给音频加头。讲义标出冲突，无法仅凭文字定实现。 |

### 交稿前的读法

1. **遮公式读一遍。** 每段首句有对象和目的，末句留下能被下一段接住的量或要求。每个新增动作都能回答“少了它，会把哪两种情况混在一起，或者哪一步做不下去”。纯粹为了计算便利的步骤如实解释，不强赋研究贡献。
2. **只沿公式走一遍。** 指定一个样本、一个时点，手写每个量的来源与去向。从加权、掩码到最终输出逐项代入。核对冻结范围、空集合、并列分数、零分母、不同分支的有效范围。确实遇到冲突时查本稿实现，未核实的条件留在稿外。
3. **再看英文。** 已知对象放回下句主语或介词短语，动词推进关系。检查 *it*、*this* 和 *which* 的唯一所指。连续三次 *then* 往往藏着没有说明的作用。相同对象的定义、公式和释义尽量落在一个完整自然段，两层目的不同再分段。
4. **按作者需要教学。** 正文先交。稿外逐段注明借鉴的原稿句位和实际迁移的写法，再逐句讲清对象、英文选词、放在这里的理由与上下文。每个展示式旁另讲式前为何需要、关键符号与范围、式后怎样读、下一步用在哪里。长稿另附教学笔记。只让改一段时核对上下游，交付范围仍限于该段。只要成稿时保留内部检查。

## 逐篇索引

| 逐篇讲义 | 页 | 段 | 句与分句 | 展示式 | 关键式与交接句位 | 值得学的写法 |
|---|---:|---:|---:|---:|---|---|
| [01 AMSS](methods/01.md) | 3–6 | 23 | 106 | 21 | [式 4 · 10.7](../assets/methods.html#01/10.7) / [11.1](../assets/methods.html#01/11.1) | 数量与成员。互信息率决定各模态更新多少，Fisher 分数决定抽谁，两者合成掩码再分析梯度偏差。 |
| [02 BEM](methods/02.md) | 3–7 | 14 | 74 | 8 | [式 6 · 12.6](../assets/methods.html#02/12.6) / [12.1](../assets/methods.html#02/12.1) | 理想条件与可见信息。检索配文给出名词数，决定图文各自绑定多少项，低熵样本再供两组提示各更新一步。 |
| [03 SPCP](methods/03.md) | 2–4 | 9 | 51 | 11 | [式 7 · 5.2](../assets/methods.html#03/5.2) / [5.6](../assets/methods.html#03/5.6) | 局部改动回到原判别。把类别得分拆成贡献之和，才可逐项截断再求和，新的得分继续供交叉熵和能量评分使用。 |
| [04 ANGA](methods/04.md) | 3–5 | 21 | 68 | 16 | [式 13 · 17.8](../assets/methods.html#04/17.8) / [20.1](../assets/methods.html#04/20.1) | 并行补足两个缺口。检索给出补全样本与邻居，前者按预测熵排序参与锚点构造，后者为适配器提供生成提示的上下文。 |
| [05 PAF](methods/05.md) | 2–5 | 23 | 77 | 12 | [式 5 · 12.5](../assets/methods.html#05/12.5) / [13.5](../assets/methods.html#05/13.5) | 先学可靠的尺再筛样本。第一阶段训练稳定且可区分类别的特征，第二阶段按扰动得分筛出候选，再依置信度和稳定性决定学习权重。 |
| [06 LFM](methods/06.md) | 3–5 | 12 | 44 | 8 | [式 1 · 6.5](../assets/methods.html#06/6.5) / [7.1](../assets/methods.html#06/7.1) | 从组合目标到控制变量。双向匹配和监督分类先组成总损失，内层据此更新模型，外层再看分类效果来学习匹配权重。 |
| [07 AOE](methods/07.md) | 3–5 | 19 | 70 | 12 | [式 7 · 15.3](../assets/methods.html#07/15.3) / [14.1](../assets/methods.html#07/14.1) | 理论量转入训练量。先把过度平滑写成前两名 logit 差值的收缩，再把可调收缩量交给温度学习和模型更新。 |
| [08 ADTE](methods/08.md) | 3–7 | 21 | 80 | 13 | [式 8 · 16.6](../assets/methods.html#08/16.6) / [17.2](../assets/methods.html#08/17.2) | 公式早于参数的求法。由伪标签分组均值迭代估计先验，再映射为 qˡ，供 ADTE 筛选视图并聚合预测。 |
| [09 TCMax](methods/09.md) | 3–7 | 22 | 77 | 16 | [式 6 · 7.10](../assets/methods.html#09/7.10) / [9.1](../assets/methods.html#09/9.1) | 从要优化的性质到能计算的目标。先将 TC 分解为已知目标和对齐项，再用预测头估计其下界，取负得到训练损失。 |
| [10 PSKD](methods/10.md) | 3–5 | 13 | 62 | 9 | [式 6 · 6.4](../assets/methods.html#10/6.4) / [7.2](../assets/methods.html#10/7.2) | 总目标先留下两个待填项。在验证集及其扰动图像上比较 AUROC，胜出的模型为训练集提供输出和特征，再把两层蒸馏合回总风险。 |
| [11 GR-LoRA](methods/11.md) | 3–6 | 24 | 84 | 15 | [式 8 · 12.6](../assets/methods.html#11/12.6) / [12.1](../assets/methods.html#11/12.1) | 第一步成功后才出现的新风险。回收后形成多个候选模块，熵选择可能被错误自信误导，训练时用 LMS 抑制局部错配，训练后用 GMS 重训分类头。 |
| [12 BSS](methods/12.md) | 2–5 | 19 | 60 | 12 | [式 6 · 8.3](../assets/methods.html#12/8.3) / [9.1](../assets/methods.html#12/9.1) | 评分交给调度。各分支输出产生逐样本分数，调度器再把分数变成候选集或抽样概率。 |
| [13 IGM](methods/13.md) | 2–4 | 15 | 66 | 15 | [式 4 · 9.4](../assets/methods.html#13/9.4) / [10.2](../assets/methods.html#13/10.2) | 先定方向，再改善局部几何。源模态的特征统计生成矩阵 T，目标模态的 SAM 梯度经 T 修正后更新分类层。 |
| [14 IPRM](methods/14.md) | 2–4 | 20 | 56 | 14 | [式 2 · 14.9](../assets/methods.html#14/14.9) / [15.1](../assets/methods.html#14/15.1) | 同一批次内的测量与执行。第一次预测与各单路预测的 KL 散度导出即时权重，第二次用它重算融合损失并反传。 |
| [15 NISP](methods/15.md) | 2–4 | 17 | 62 | 15 | [式 6 · 6.5](../assets/methods.html#15/6.5) / [7.1](../assets/methods.html#15/7.1) | 从含噪判断转为差异化学习。粗分组提供两类掩码，适配后各头的高分类别集合用于计算 Jaccard 一致度。 |
| [16 IntS²](methods/16.md) | 2–5 | 17 | 60 | 14 | [式 10 · 14.3](../assets/methods.html#16/14.3) / [10.3](../assets/methods.html#16/10.3) | 离线存下什么，在线怎样使用。离线从两套统计导出投影，在线以共享投影推断任务权重，并用它调节专属投影给出的类别分数。 |
| [17 ITP](methods/17.md) | 2–5 | 13 | 71 | 15 | [式 10 · 9.11](../assets/methods.html#17/9.11) / [9.1](../assets/methods.html#17/9.1) | 同一对象在两个尺度上判断。按类估计的贡献均值产生固定掩码，均值与标准差共同校准测试贡献，两张掩码相乘后再算检测分数。 |
| [18 MDCEE](methods/18.md) | 3–6 | 20 | 53 | 15 | [未编号式 1 · 9.2](../assets/methods.html#18/9.2) / [10.1](../assets/methods.html#18/10.1) | 写入、读取、构造参照。记忆库只存了细节。把同类和异类记忆分别注入同一文本，才能要求图像对两者作不同判断。 |
| [19 AUG](methods/19.md) | 3–6 | 16 | 60 | 10 | [式 3 · 6.11](../assets/methods.html#19/6.11) / [9.2](../assets/methods.html#19/9.2) | 可调能力与何时调。持续提升让分支能增加分类器，但强弱在训练中变化。把分类器个数交给置信差决定，第二步才有必要。 |
| [20 图文检索](methods/20.md) | 3–5 | 13 | 71 | 5 | [未编号式 2 · 12.6](../assets/methods.html#20/12.6) / [12.1](../assets/methods.html#20/12.1) | 由个体对齐推进到关系保持。实例蒸馏说明单个样本应向谁靠近，结构蒸馏再比较整批样本之间的关系，二者共用同一批次。 |
| [21 TAI++](methods/21.md) | 3–5 | 16 | 85 | 12 | [式 3 · 4.17](../assets/methods.html#21/4.17) / [5.1](../assets/methods.html#21/5.1) | 预学初值交给协同学习。第一阶段提供有类别含义的初值，第二阶段才让两端协同调整，再将提示带到真实图像测试。 |
| [22 TaAM-CPT](methods/22.md) | 3–5 | 12 | 85 | 8 | [式 7 · 10.6](../assets/methods.html#22/10.6) / [9.1](../assets/methods.html#22/9.1) | 共同索引让两项约束相遇。每个提示池覆盖同一类表。模态内排序先定义正负项，模态间对齐才有共同索引可把强侧知识用于弱侧。 |

**阅读口径。** 以所给 PDF 的方法主文为准，包含相关任务设定、独立预备知识、训练与推理以及紧接方法的理论、命题、证明和解释。22 篇共 379 个段或独立论证单元、1,522 条句子与分句批注、276 组展示式。其中 222 组有原编号，54 组无编号。公式连着引导语或 where 的长句会拆开讲，同一编号的多行式按一组看，个别同一目的连续无编号式合读。段内编号、定理或模板示例按写作职责拆读，计数不等于排版句号数。正文讨论的算法和图在原页保留，图表文字、算法逐行指令、页眉脚注、实验章节和附录不另作逐句统计。

**如何定位。** 逐篇文字版列出句首、页码、具体职责和理由，复杂公式以附带的 80 个原版页面为准。句首含数学字符时采用可读转写。点击句位可以看原页的英文全文和公式，跨页时从上方切换页码，再按定位回到原处。按段落选句或按公式跳转，可先自行分析再看批注。原稿的做法用于比较和学习，不能据此认定为导师逐条明示的要求。新稿结构依作者偏好，技术事实依本稿证据和实现。
