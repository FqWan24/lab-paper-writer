# Related Work · 同一个问题，几种决定

[协作流程](../SKILL.md) · [引言](introduction.md) · [摘要](abstract.md)

先读已确认的引言第二段，圈出它最后提到的那项选择。想象审稿人递来一篇最接近的工作，说“这个决定我们已经做过了”。读完相关工作，他应当能指出双方在什么条件下会做出不同选择。若只找到了名字、网络规模或术语的区别，回到原论文的任务设定和算法核实。

以下沿用**虚构的交互式跨模态检索练习**。所有路线和方法均为教学假设。英文展示怎样压缩和连接事实，没有提供可移植的文献论断。真实稿件中要把核对过的引文放到相应动作旁。

## 先分清两个写作任务

**引言需要说明为什么会走到最近的路线。** 用户只能回答有限个问题，系统要挑选最值得追问的请求。下面这段用最短路径把读者带到“提问本身有何收益”。

> A low retrieval score signals a weak match but misses ambiguity between two strong candidates. Comparing their scores reveals such competition, yet it leaves the effect of a particular question unresolved. An alternative is to estimate how likely the answer is to correct an initial error.

第一句留下两强竞争。第二句接住 their scores，半句说明新判据解决什么，半句把对象换成一个具体问题。第三句给出估计纠错概率的理由。读者已经理解为何考虑回答后的变化，暂时无需知道这个概率从哪种反馈学来。

**综述需要让读者看出类内的区别。** 先假设已核实六种做法。每行列出在稿外应该从原作摘取的事实，正文只保留影响比较的部分。

| 哪个决定 | 方法读取什么 | 做了什么 | 这项工作为何值得写 |
|---|---|---|---|
| 挑请求 | 第一名得分 | 低于阈值时提问 | 给出最简单的绝对判断 |
| 挑请求 | 前两名分差 | 优先处理分差小的请求 | 由绝对分数换为相对竞争 |
| 挑请求 | 多次检索的首位结果 | 首位变化频繁时提问 | 由同一排序内比较换为跨次稳定性 |
| 挑问题 | 前列候选的属性 | 选能将候选均分的问题 | 引入具体问题与候选的关系 |
| 挑问题 | 训练交互中的纠错记录 | 估计回答后改对的概率 | 从候选划分走到首位结果 |
| 挑问题 | 纠错记录和回答成本 | 按单位成本的纠错率分配预算 | 主动检查已有方法是否已经处理了代价 |

表内三种挑请求的做法可以分别与三种挑问题的做法组合。两层之间有决策顺序，层内没有已知的历史继承关系。正文可用一组相连的自然段。

> Interactive retrieval policies use ranking uncertainty to decide which queries merit clarification. A threshold policy requests clarification when the leading score falls below a preset value. A margin policy also considers the runner-up, giving priority to queries whose two highest scores are close. A third policy measures how often the leading item changes across repeated retrieval runs. These criteria identify uncertain rankings but assign no distinct value to alternative questions for the same query.

> Question selection requires comparing the information that different answers provide. One approach favors attributes that divide the leading candidates into two groups of similar size. Another uses training interactions to predict the probability that an answer will move the intended item into first place. A cost-sensitive variant divides that probability by the expected time required to answer. At equal response costs, both correction-based scores favor the same questions, even when the questions differ in how often they displace a correct result. Our policy estimates both changes in rank and uses their net effect to allocate a fixed number of questions.

### 逐句拆解

| 句位 | 写作取舍 |
|---|---|
| 1.1 | 段首先明确比较点是选择请求。ranking uncertainty 说明这一组都在判断排序是否可信。 |
| 1.2 | when 连接得分与动作。阈值的取值不影响此处分类，留给具体实验。 |
| 1.3 | also 接住第一名，runner-up 给出新增的参照。句尾写明为什么分差能改变优先级。 |
| 1.4 | leading item 与前两句共用比较对象，across repeated retrieval runs 交代新证据来自哪里。 |
| 1.5 | 同一请求下这些判据给所有备选问题同一待遇。把归纳对象限定在这三种规则，第二段就有了明确起点。 |
| 2.1 | 直接切换到问题之间的比较。此时任务仍是检索，变的是决策单位。 |
| 2.2 | 用 divide 写候选如何被划分，similar size 给选择依据。避免把信息丰富直接当成首位一定更准。 |
| 2.3 | 训练反馈提供新的依据。move ... into first place 把预测的事件说完整，便于读者发现反方向还未计入。 |
| 2.4 | that probability 复用前句的量，只新增成本。若原作没有除法，就按真实规则重写，不能从 cost-sensitive 猜实现。 |
| 2.5 | 把回答时间固定才能比较两个纠错判据。both 只指最后两项，前面的属性划分按另一种量决策。 |
| 2.6 | 解释本文同时处理哪两个方向，停在选择依据。预测器结构和训练损失交给方法。 |

## 怎样把一篇写成一句

试把最接近的一项工作写三遍。

1. *An existing method improves question selection.* 只有任务与好处，邻近几篇都能用。
2. *A learned ranker predicts the value of a question from previous interactions.* 加了证据来源，value 仍可能指纠错概率、净收益或回答时长。
3. *The ranker uses past interactions to estimate the probability that a question will correct the current top result.* 现在主语承担操作，宾语把价值具体化。后文若要比较误改，这个事件定义必须保留。

选哪一层细节取决于下一句。如果后面讨论罕见问题上缺少历史反馈，就把 *past interactions* 说得更具体。如果后面比较成本，回答时间怎样进入计算比排序器类型更重要。每类通常用两三项就能形成比较，额外一项若只重复结论，可以并引或省去。核对每篇被并引的工作都支持同一判断。

拿到相近工作，先找它在训练中把哪些样本记为成功，再看测试时在候选间优化什么量。若论文摘要只写“提高检索准确率”，无法判断它统计的是纠错次数还是首位准确率的净变化。查定义式中的分母和负例，记录原文页码，再决定它能否归入上面的纠错组。未读到足以区分的证据时，缩小陈述范围，在稿外注明待核出处。

## 何时另写一节技术背景

假设作者从其他领域借来增益估计。若原任务已经有大量工作区分干预前后的结果，需要说明那些方法如何取得对照、迁移到检索后哪些反馈不可见，第二节就有独立用途。若只借一个常规估计器，说明其来源和适用条件即可。不能凭名称相似断定在历史日志上能估出每个未问问题的效果。

**交稿前反查三处。** 文献事实看原文的输入、动作与评价协议。分类逻辑看每项是否真的共享段尾批评的条件。英文表达看主语、谓语、限定词能否一一对应。若已经有人同时计入纠错和误改，保留这项工作，撤回过宽的空白判断。相同决策目标下，若本文改变了可见信息或训练所需监督，再用证据解释这一步的价值。
