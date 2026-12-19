# Experiments · 用比较兑现引言里的判断

[回到写作流程](../SKILL.md) · [查看配套方法与符号](method.md)

先把引言第三段最关键的一句话抄到稿外，列出两种都能解释总分上升的原因。找出它们预测方向不同的一组样本、一个时点或一项代价，优先检查这处读数。结果若与原先解释冲突，修改解释，保留反例。故事尚未确定时，用中文讨论哪些判断站得住、怎样补证。未运行的对照始终写成实验设计。

## 从读数到段落

| 要回答的问题 | 首选证据 | 还需查什么 |
|---|---|---|
| 现有决策遗漏了什么 | 不依赖新方法的匹配比较或反例 | 两组是否只差待考察的条件 |
| 方法能否完成任务 | 同协议、同预算或明确交代代价的主结果 | 最接近的对手、强对手、覆盖范围及失利项 |
| 收益来自哪个改变 | 只替换一个依据或时点的对照 | 同时变化的参数量、样本数、计算量与监督 |
| 过程符合预期吗 | 随时间或分组变化的统计、可视化和直接测量 | 坐标、归一化、样本选择和竞争解释 |
| 哪些条件下收益消失 | 极端条件、敏感性、失效案例、成本 | 这些条件是否改变了适用范围或结论 |

一项独立的实验问题通常用一个完整段落回答。首句说清想辨别什么或最重要的发现，中间按问题选择少量有参照的数字，末尾指出这一步排除了什么、还有什么没有解释。实验设置承接复现条件，表格提供完整读数，正文负责带读者完成比较。同一发现横跨多个数据集时合写，切换问题或比较对象时才考虑另起一段。

## 贯穿示范 · 固定接受数量后，哪些预测被留下

**下文所有数据、协议、表格和图示设计均为虚构练习。** 延续方法示例，分类器的原始输出保持固定，系统根据置信度与四次变换后的类别变化频率决定是否接受预测。核心判断是置信度相近时，预测稳定性仍提供与错误有关的信息。最直接的替代解释是新方法只因拒答更多才显得准确。

### 设置先约定分母

> We evaluate all selection rules on the same 1,000 test inputs using a frozen classifier. Coverage is the fraction of inputs retained, and selective risk is the fraction of retained predictions that are incorrect. At each coverage level, all rules retain the same number of predictions and resolve ties by input index. We fit all learned selection rules on a separate calibration set and use test labels only for evaluation.

第一句明确所有规则面对同一批预测。第二句为两个分母分别命名。第三句说明公平比较怎样落实，固定数量不要求每次选中相同样本。第四句分开拟合与测试，避免读者误以为系统知道哪些预测会错。正式稿还应明确训练、校准、诊断和测试的划分，变换强度的选择依据，覆盖率如何确定，以及重复试验和汇总方式。

### 主实验先回答任务问题

表 1 的括号内为接受集合中的错误数。风险越低越好。全文统一按未四舍五入的分子和分母计算差值。

| 覆盖率 | 接受数 | 按置信度排序 | 联合评分 |
|---|---:|---:|---:|
| 80% | 800 | 9.0%（72） | 6.0%（48） |
| 90% | 900 | 11.0%（99） | 9.0%（81） |
| 100% | 1,000 | 12.8%（128） | 12.8%（128） |

> The joint score yielded lower selective risk than confidence alone at matched coverage levels of 80% and 90% (Table 1). At 80% coverage, the number of errors fell from 72 to 48 among 800 accepted predictions, reducing selective risk by 3 percentage points. The gap narrowed to 2 points at 90% coverage and vanished at full coverage, where both rules necessarily accepted every prediction. With the classifier fixed, the gain therefore comes from changing which predictions are retained. To identify the predictions responsible for this difference, we next examine the two acceptance sets at 80% coverage.

| 句位 | 写法与逻辑 |
|---|---|
| 1 | matched coverage 排除拒答更多这个解释。先说有差距的两档，给最后一档留下解释空间。 |
| 2 | 先写共同分母下的两个计数，再写百分点差。若写相对降幅，分母应为原来的 9%，得到约 33.3%。 |
| 3 | 区分观察到的差距缩小与设计必然产生的零差距。只有两个非满额点，不能宣称任意区间都呈相同趋势。 |
| 4 | 依据固定分类器这一条件，把收益限定在选择行为上。总分无法揭示稳定性信号为什么有用。 |
| 5 | 直接点名下一项比较中的集合和覆盖率。若后文没有这项分解，删去预告。 |

### 分解同一批预测，看变化来自谁

> At 80% coverage, the two rules shared 720 predictions containing 36 errors. Of the 80 predictions retained only by confidence ranking, 36 were incorrect, compared with 12 of the 80 retained only by the joint score. The difference between these two groups accounts for all 24 errors removed from the accepted set.

先扣除两组共有的 36 个错误，再比较等大的交换集合。将各组独有的错误数分别加回共有错误数，就能还原表 1 中的 72 和 48。最后一句只做数量分解。系统换掉了一些被接受的输入，分类器给每个输入的预测保持不变。若只有表 1 的汇总值，缺少样本标识和逐项预测，就无法恢复这三个集合，应把分解列入待做分析。

### 消融要让控制条件有用

假设另一张表在相同校准数据上拟合相同形式的评分器，固定 80% 覆盖率。每个对照使用同一组四次变换。原始置信度始终保留，第二项分别用变换后的平均置信度或类别变化频率。

> To test whether the extra predictions alone explain the gain, we replaced the class-change frequency with mean confidence across the same four transformations. At 80% coverage, the mean-confidence variant retained 56 errors, compared with 48 for the frequency-based score. This comparison favors tracking changes in the predicted class over averaging confidence under the tested transformations.

第一句固定额外计算，替换使用预测的方式。第二句给出 8 个错误的差距，对应 800 个预测中的 1 个百分点。第三句把结论落在这两种统计量和当前变换范围。与原始置信度的 24 个错误之差还包含额外预测和拟合规则的影响，不能全部归给频率。若要断言两项信号互补，还需比较只用频率的版本。

### 可视化让读者看到聚合值遮住的区别

在独立诊断集上设计一幅图。横轴是原始置信度区间，纵轴是原始分类错误率。每个区间分别显示四次变换均未改类与至少一次改类两组，附各组样本数。下例只解释其中一个区间。

> Within the confidence bin $[0.80,0.85)$, the classifier made 20 errors among 200 predictions that remained stable and 22 among 100 that changed at least once. The corresponding error rates were 10% and 22%, respectively. Thus, predictions in the same confidence bin differed in error rate when grouped by stability.

首句先把读者带到同一横坐标，再报告两组。第二句让分母差异显出来，第三句说清原始置信度分组后仍可观察到的关系。对照两组在区间内的置信度分布、类别组成和样本难度，再判断差异是否延续。一个区间只能支持局部判断。若用于动机图，应先于方法展示，实验节可回指这幅图，继续分析它预言的收益出现在哪里。

## 最后一次审读

1. 从表注找版本、平均方式、指标方向、样本数和单位。单次运行、跨种子平均、多个任务等权平均与合并全部样本所得结果分别陈述。只有相应检验和不确定性依据齐备时才下显著性判断。
2. 按照方法的实际开销解释主表。示例使用原图和四个变换的预测，报告成本时区分模型求值次数、批量吞吐和端到端延迟。相同接受数不能保证相同算力。
3. 回查摘要和引言的动词。筛选、纠错、降低误报和改善校准需要不同证据。将没有配套测量的机制判断改为已观察到的事实，或在稿外给出最小追加比较。
4. 交付时把连贯英文正文放在前面，稿外逐句注明读的是哪两个格子、为何同列可比、何处开始解释。遇到原始记录与图表冲突，先查分母、实验版本和计算代码，无法确认时保留可核实部分并说明缺口。
