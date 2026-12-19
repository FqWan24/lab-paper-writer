# Introduction · 怎样让读者自己推到设计要求

[协作流程](../SKILL.md) · [相关工作](related-work.md) · [摘要](abstract.md)

拿到技术报告，先用中文讨论研究判断。作者选定主线后，默认按四个自然段成文。下面的交互式跨模态检索是**虚构写作练习**，方法、比较、图号和数字均为教学设定，未引用真实论文。写新稿时，用对应的原作和项目证据重新建立每一步。

## 先从第三段倒推

技术报告说“我们训练了两个预测器，在相同提问预算下取得更高准确率”。直接照写，审稿人只能记住组件数量。暂时拿掉预测器，先问三个问题。

1. **旧分析说错了哪一步？** “初始排序越难，越值得提问”混合了两个判断。系统拿不准答案，只能说明有改进的空间。用户回答进入排序后，原本正确的答案也会被替换。
2. **最强的简单补救是什么？** 只挑最有希望纠错的问题。假如这个补救已经足够，第二个预测器就缺少独立理由。应找出纠错次数相同、最终收益却不同的对照。
3. **第一段究竟要许诺什么？** 检索系统要在有限的用户交互下，把更多正确结果排到首位。这个评价标准同时计入新纠正和新引入的错误。它能解释下文为什么要费力区分两种变化。

用同一办法复核旧稿。写下作者当前相信的判断，再写一个同样能解释主表的备选解释。只有某个具体对照能让两者得出不同预期时，才把它放进动机图。若旧分析经受住了比较，保留它，并补出比较依据。

## 四段连读

> Cross-modal retrieval ranks items in one modality in response to a query in another. A brief query often leaves several plausible matches, even when the user has a specific target in mind. Interactive retrieval allows the system to ask for an additional detail before returning a result. With a limited number of questions, the goal is to place the intended item first for as many queries as possible.

> Deciding when to ask requires a criterion for allocating the available questions. A score threshold flags queries with a weak leading match but overlooks close competitors with equally high scores. A margin rule accounts for competition by comparing the two highest scores, yet the margin alone says little about how a particular answer will change the ranking. To account for this change, a policy can prioritize questions by the probability that the answer will correct an initial error.

> However, two questions that correct the same number of errors yield different gains when their answers overturn different numbers of correct rankings. In Figure 1, we replay two types of questions separately on the same 100 queries, starting each replay from the original ranking. Both types correct 17 errors, but they displace the correct item from first place in 3 and 14 cases, respectively. These reversals reduce the gains to 14 and 3 additional correct results. Allocating questions by corrections alone therefore overlooks a cost that directly affects retrieval accuracy.

> We propose to allocate questions by their expected net gain in top-one accuracy. Using training interactions, we estimate the probabilities of correcting an error and introducing one for each query and candidate question. The difference between these estimates gives each question a score before the user responds. We retain the highest-scoring question for each query and select the highest-scoring queries within the interaction budget. On 1,000 held-out queries with a budget of 100 questions, this policy achieves 70.6% top-one accuracy, compared with 69.8% for the policy that prioritizes corrections alone.

## 逐句看它为什么接得上

| 句位 | 接过什么，往前推什么 |
|---|---|
| 1.1 | 用 ranks 说明任务输出。模态名称和应用实例不影响此处的排序目标。 |
| 1.2 | 从 query 的信息不足写到多个候选都合理，区分查询有歧义和用户没有明确目标。 |
| 1.3 | additional detail 回答歧义如何消除，顺手定义交互方式。 |
| 1.4 | 把提问次数固定下来，以首位命中衡量最终收益。若只说改善体验，后文数纠错次数就缺了依据。 |
| 2.1 | available questions 接回预算，段首总领分配依据。 |
| 2.2 | 先写阈值能识别什么，再点出高分候选相互竞争的情况。 |
| 2.3 | competition 复用前句留下的困难。分差解决了它，句尾再换到回答会怎样改变排序。 |
| 2.4 | this change 承接答案进入排序后的变化。为已有策略交代最有力的理由，才值得在下一段检验。 |
| 3.1 | However 后直接给出反常比较。固定纠错数，明确是哪一项变化让净收益不同。 |
| 3.2 | separately 和 original 排除第二个问题继承第一次改动的读法。图须真的支持这样的重放。 |
| 3.3 | 先写相同的 17，再并排放 3 与 14，读者知道哪个量解释组间差异。 |
| 3.4 | 复用 reversals 解释两次减法，把过程证据换回首位命中次数。 |
| 3.5 | 指出只按纠错分配预算漏算的代价，收回首段目标。读者此时已能说出新方法要估计什么。 |
| 4.1 | net gain 将前段的事后计数转成决策目标。expected 提醒读者做决定时还没有答案。 |
| 4.2 | 写明训练证据与两个预测对象，解释为何要估计两个方向。 |
| 4.3 | these estimates 接上句，before 限定评分时点，杜绝测试标签或未来回答参与选择。 |
| 4.4 | 先在同一请求内选问题，再跨请求分配预算。两个动作解决不同的选择。 |
| 4.5 | 报留出集和相同预算，直接对比第二段末尾最强的简单补救。总成绩支持策略比较，纠错与误改的证据另见第三段。 |

## 让动机图接受一次反驳

先画两行计数表，再决定图中哪些数字不可省。假设前述 100 个请求初始均为同一次检索的结果，其中 60 个首位正确。两类提问各自从这个起点独立评价。

| 提问类型 | 原错后对 | 原对后错 | 最终首位正确 |
|---|---:|---:|---:|
| 甲 | 17 | 3 | 60 + 17 − 3 = 74 |
| 乙 | 17 | 14 | 60 + 17 − 14 = 63 |

只画最后一列，读者仍可以解释成甲更擅长纠错。补出前两列，才能排除这个解释。若只有两次准确率缺少逐请求变化，拿它们相减只能得到净变化，同一净值可由多组纠错与误改构成。先从已有预测记录恢复这两列，缺记录再补实验。

还有一个更强的质疑。即使平均误改率不同，谁能在提问前知道哪一问风险高？把这一点交给方法和留出集检验。若估计值与实际误改无关，保留第三段观察，重新评估第四段凭这些量分配预算的主张。动机成立和算法有效需要各自的证据。

## 改稿时先查哪一层

**研究依据。** 先核对图中每组的查询、起始排名、回答来源和重排器。若分别用了不同难度的请求，先写两组观察的差异。若系统只记录实际问过的那一个问题，日志里就缺少另一个问题的回答。可以设计独立收集两种回答的实验，未执行时把方案放在讨论里。一次重放展示取舍，尚不能保证某类提问在所有请求中都更有害。

**推理。** 若原稿从“分差小”直接跳到两个预测器，试着插入只预测纠错的替代方案。新段落必须说明该方案仍分不清什么。若领域近邻已经计算有符号的总收益，就把这层移回[相关工作](related-work.md)，重新检验本文在预测条件、可用反馈或预算分配上还解决了什么。跨领域移用现成决策规则时，说明新任务中哪项可观测变化使它有用。

**英文。** 若写成 *However, these methods may be suboptimal.*，先查 these methods 能否覆盖每个例子，再用可验证的宾语替换 suboptimal。证据只够描述设计时可写 *A score based solely on corrections assigns equal value to questions with identical correction probabilities.* 有误改对照再给后果。直陈已有结论，缺失的事实留给实验。检查每段的末句与下段首句，删掉连接词后仍应能辨认问题和回应。
