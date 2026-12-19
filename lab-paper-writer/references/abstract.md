# Abstract · 在一段里留下最有价值的判断

[协作流程](../SKILL.md) · [引言](introduction.md) · [相关工作](related-work.md)

写摘要前先找出最舍不得删的一句。方法名、实现细节和总成绩全部遮住，读者仍应能复述一个改变做法的理由。若只能说“方法更有效”，回到引言的动机对照，找出一个原来被混在一起的区别。若只能说“两个量不同”，追问这个差别究竟影响哪项决定。

## 先查什么该概括

| 技术报告常给的信息 | 摘要需要保留的部分 | 哪些内容可以后移 |
|---|---|---|
| 若干种应用共用一种分类方法 | 多模态分类的共同目标和影响判断的条件 | 具体对象、数据集列表、各分支结构 |
| 图找文、文找图，用户能回答问题 | 跨模态检索、交互机会、能耗用多少次反馈 | 实际查询文本、界面和单次得分 |
| 在历史记录上训练，部署时只看到当前输入 | 训练目标从哪里来，在线依据什么估计 | 日志存储、预测器层数和批次大小 |
| 换一项先前在别处使用的技术 | 移到本任务后补出了哪种信息，改变哪项选择 | 来源领域的发展史和通用推导 |

把“只能得到部分标注”删掉是否让任务变得更容易？把“在下一次回答前”删掉是否会让方法读起来像能预知结果？这样的词影响研究判断，保留。背景的范围由任务决定，主实验能概括多大则由实测覆盖决定。

## 从同一份材料写两种长度

以下是和[四段引言](introduction.md)相同的**虚构练习**。没有真实引文，所有数字只用来演示证据怎样进入行文。假设重放时足以独立评估两种提问，测试时只能按当下信息选择问题。预算相同，各策略共用检索器和重排规则。

### 常规版

> Interactive cross-modal retrieval aims to identify the intended item with a limited number of clarification questions. One way to allocate this budget is to prioritize questions that are likely to correct an initial retrieval error. However, answers also overturn correct rankings, so equal correction rates conceal differences in net accuracy gains. In separate replays on the same 100 queries, two question types each corrected 17 errors but introduced 3 and 14 new errors, respectively. We therefore select questions by their expected net gain in top-one accuracy. Using training interactions, we learn to estimate the probabilities of both outcomes before the user answers. We subtract the estimated risk of introducing an error from the probability of correcting one and allocate the budget to the highest-scoring query–question pairs, with at most one question per query. On 1,000 held-out queries with 100 questions, this policy achieved 70.6% top-one accuracy, compared with 69.8% for selection by correction probability alone.

| 句位 | 为什么写在这里 | 英文怎样交接 |
|---|---|---|
| 1 | 把用户负担和检索成功放进同一个目标。 | limited 对应结尾相同的提问次数。 |
| 2 | 只保留最有可能替代本方法的一种选择。 | this budget 沿用约束，correct 给出后文要检查的动作。 |
| 3 | 明确旧判据遗漏的反方向，直接给出后果。 | also overturn 把正向变化补成双向，so 接净收益的区别。 |
| 4 | 只给一组足以看见差别的观察。 | same 固定请求，each 固定纠错数，respectively 让读者把两种误改数分别配回去。 |
| 5 | 把观察到的收益转化成可提前使用的目标。 | expected 是关键。决策时只能估计接下来发生什么。 |
| 6 | 把训练所见和决策时点写在一起。 | both outcomes 回指纠正与误改，before 限定不会读到未来回答。 |
| 7 | 告诉读者估计了两个量之后怎样选择。 | subtract A from B 给出运算方向，at most one 保留分配限制。 |
| 8 | 换到独立留出集，给出相同预算和最直接的对手。 | alone 对应第二句，最终能判断额外计入误改是否值得。 |

第 4 句和第 8 句用了两种不同的证据。动机对照中，两次重放的净增分别为 14 次和 3 次。主实验则比较两种分配策略，首位准确率相差 0.8 个百分点。不能把两次重放的 11 次之差当成算法在留出集上的增益。

两个概率还要有同一个分母。设 100 个请求里原先有 40 个答错、60 个答对。某类提问纠正 17 个、误改 3 个，按全体请求计算净收益为 14 个百分点。如果改为分别在初始错误组和正确组里计算，就会得到 17/40 和 3/60。直接相减已经失去原来的含义。写摘要时可以省公式，写之前要确认正文的估计目标与这里的净收益确实一致。若正文采用分组条件概率，先按各组占比加权。

### 短版

> In interactive cross-modal retrieval, questions with equal correction rates yield different accuracy gains because their answers overturn different numbers of correct rankings. We estimate the probabilities of correcting and introducing errors from training interactions and rank questions by the difference before observing the answers. With 100 questions for 1,000 held-out queries, our policy achieved 70.6% top-one accuracy versus 69.8% for selection by correction probability alone.

短版第 1 句合并任务、共同判据和反向结果。第 2 句顺次回答学什么、怎样用和何时用。第 3 句仍保留比较条件、指标和参照。它省略了动机图的读数和每个请求最多一问的操作约束。若这条约束影响和基线的公平性，优先补回。限字数时先试删，再读完整段，最后按投稿方的计数方式核对。

## 怎样判断还缺哪一句

**从问题跳到名字。** 若原稿写 *Clarification remains challenging. We propose a new ranking model.*，读者无法推断该估计什么。先补 *A question that repairs one ranking sometimes overturns another.* 再写两个事件对同一目标分别贡献多少。若日志只记了改对的请求，无法证实误改率。此时可以确定地说旧评分只记录了纠错，在稿外提出新增测量。

**同一句中塞了四个组件。** 尝试拆成两个有依赖的动作。前句把输出说成读者能理解的量，后句让这个量真正影响排序。若两项代价同时优化，用并列关系说明各约束作用于谁。避免用 first 和 then 硬造执行顺序。若创新是借用其他领域的做法，点明这次怎样把两类变化放到同一比较尺度。

**末句只剩泛泛胜出。** 同样的例子，若把对手换成按分差排序的策略，70.6% 对 69.2% 可以说明整体方案超过初始排序规则。要强调对误改的建模，优先保留与 69.8% 的比较。若仅核实了多个基准上的均值，写明平均口径和重要例外即可，省去应用名单。一个基准独有的精确数字需要能够定位到对应评测。

**交稿时做一次复述。** 用一句中文概括这篇工作的独特判断，指出英文里哪几个词承担了它。逐句检查相邻主语是否保持同一个比较对象，收益数字是否对应之前承诺的任务，训练得到的监督是否被误写成推断时可用的信息。除非作者要求只看成稿，另附逐句短评，解释一处必须保留的关系和一处可以让位的细节。
