# Method · 从一个未解决的判断写到可复现的决定

[回到写作流程](../SKILL.md) · [用实验检验本节的判断](experiments.md)

读者看完方法，应能拿两个输入走完计算，指出它们第一次在哪里受到不同处理，以及这个区别为何有助于任务。作者还在选择故事时，用中文解释这处分歧即可。主线确定后，把它作为组织英文方法的依据。

## 先确定两个部分各自回答什么

在稿外给报告中的每个操作补上主语和用途。把为了得到同一个结果而执行的变换归到一起。用一句话概括第一部分交付的东西，再写一句说明有了它还缺什么，第二部分怎样完成最终决定。算法中的函数个数与方法小节数可以不同。

| 报告中的操作关系 | 第一部分交付什么 | 第二部分接住什么 |
|---|---|---|
| 先测量，再选择 | 旧评分遗漏的差别怎样变得可见 | 多个信号冲突时依据什么分配有限名额 |
| 先学习，再部署 | 训练时借助额外信息学到的映射 | 部署时怎样仅凭允许的输入使用该映射 |
| 两项约束并行 | 第一项限制哪个自由度，留下哪类歧义 | 第二项如何消除歧义，两项在哪个目标汇合 |
| 先估计，再更新 | 哪一时刻取得怎样的状态 | 谁读取这个状态，更新结果从何时开始生效 |

若有必要，先用一段预备知识交代输入、输出、固定模型和可用监督。保留理解后文需要的已有规则，引用实际来源。与本文无关的训练历史、文件结构和实现选项放回设置或附录。默认把核心机制写成两个相接的部分。实际并行的运算要标清共同输入和汇合点，互斥变体要交代各自的使用条件。

## 连贯示范 · 选择性分类

以下方法、动机观察与配套实验均为虚构教学材料。选择性分类允许系统拒答。设定为整批输入可见，必须接受固定数量的预测。假设在独立诊断集上，即使最高类别概率相近，预测类别在轻微变换后频繁改变的样本仍有更高的错误率。方法要回答两个问题。怎样测到这种变化？它与原置信度不一致时，该信哪一个？

### 预备知识与总览

> Given a batch of $n$ unlabeled inputs, we retain exactly $b$ predictions from a frozen classifier, where $1\le b\le n$. For an input $x_i$, let $p_k(x_i)$ denote the probability of class $k$ among $K$ classes. The classifier predicts $\hat y_i=\arg\max_{1\le k\le K}p_k(x_i)$ with confidence $c_i=p_{\hat y_i}(x_i)$. We measure how often this prediction changes under label-preserving transformations and use the resulting frequency together with confidence to rank the predictions by estimated error risk.

第一句固定决策单位与预算，读者已经知道后面可以对整批排序。第二、三句区分类别、预测和概率，避免把 $c_i$ 误用成真实类别的概率。最后一句先给两步之间的依赖，留下怎样测量和怎样使用两个问题。若实际系统逐条在线接收输入，整批排序依赖尚未到达的数据，需根据真实协议改写算法和评测。

### 第一部分 · Measuring prediction changes

> Among inputs with similar confidence, we observed higher error rates for predictions that changed more often under small input transformations. To measure these changes relative to the original decision, we apply the same $M$ predefined label-preserving transformations $T_1,\ldots,T_M$ to each input and compute
>
> $$
> d_i=\frac{1}{M}\sum_{m=1}^{M}
> \mathbf{1}\!\left[\arg\max_{1\le k\le K}p_k(T_m(x_i))\ne \hat y_i\right],
> $$
>
> where the indicator equals one when the transformed input changes the predicted class. A value of zero means that every transformed prediction agrees with the original one. A consistently wrong prediction also receives zero, so we retain the original confidence as a second source of evidence.

| 句位 | 为什么这样写 |
|---|---|
| 1 | Among 保留观察成立的比较条件。真实稿件应指回引言的分析或对应图表。只有猜想时先陈述旧分数没有记录变换后的反应，不能把预测写成已观察的错误率。 |
| 2 | relative to 先钉住原始预测这个参照。相同的变换集合保证两次计数指的是同一种操作。公式只剩比较对象与聚合方式需要读者辨认。 |
| 公式及续句 | $m$ 遍历变换，$k$ 遍历类别，$\mathbf{1}$ 记录类别发生变化的事件。除以正整数 $M$ 得到频率。公式行末用逗号，where 延续同一句。 |
| 3 | 先解读零值，给出一个任何读者都能复核的边界。 |
| 4 | 用稳定地犯错作为反例，解释第二部分为什么还需要原始证据。置信度是否真有增量，要交给对照实验。 |

### 第二部分 · Selecting predictions under a fixed budget

> To estimate how the two signals jointly relate to errors, we fit a logistic model on a labeled calibration set disjoint from the classifier training and test sets. For each calibration example, the target $e_i=\mathbf{1}[\hat y_i\ne y_i]$ records whether the original prediction differs from the ground-truth label $y_i$. We estimate the probability of error as
>
> $$
> r_i=\sigma\!\left(\alpha(1-c_i)+\beta d_i+\gamma\right),
> $$
>
> where $\sigma$ is the logistic sigmoid and $\alpha,\beta,\gamma$ are scalar parameters fitted by minimizing binary cross-entropy against $e_i$. At inference, we freeze these parameters and retain the $b$ original predictions with the lowest estimated risks, breaking ties by input index. The transformations affect which predictions we accept and leave the predicted classes unchanged.

第一句用 two signals 接住上段末尾的反例，同时交代拟合数据。第二句只定义训练用的错误指示量。第三句及公式给出风险的估计方式，$1-c_i$ 让两个输入都沿不确定性增大的方向表达。系数由数据估计，不能在没有符号约束时声称模型对两项都严格单调。倒数第二句回答新批次上谁能看到什么、按什么方向选、并列时怎么处理。末句限定新方法的能力，此后实验应检验保留集合的变化。

## 改稿时先定位断点

若技术报告写成 *We compute a consistency score and feed it to the selection module to improve reliability.*，先别忙着更换同义词。这句省略了评分参照、分数方向和选择依据。逐层判断该改哪里。

| 发现的问题 | 优先处理 |
|---|---|
| 前文称“一致性”，公式却在数预测改变的次数 | 核对实现，统一用 change frequency，或把公式与所有下游运算一起换成方向相反的一致率。只改名字会留下排序歧义。 |
| 公式定义清楚，却直接从频率跳到接受名单 | 补充稳定地犯错的反例，再说明两个量在哪里合并、按哪一个量排序。 |
| 数据尚未比较稳定与不稳定两组的错误率 | 只描述设计要检验的关系。在稿外提出分组分析，待结果可核实后再写动机观察。 |

厘清计算后可改为 *For each input, we measure how often the transformations change its predicted class and use this frequency alongside confidence to estimate the risk of accepting the original prediction.* 具体公式仍负责定义风险模型。若前文已经定义了频率，直接以 *This frequency* 接续，避免重复计算步骤。

## 写完后让一个样本走到底

假设两个样本的 $c_i$ 都为 0.8，四个变换中分别有零次、两次改变预测。取演示参数 $\alpha=2$、$\beta=1.6$、$\gamma=-2$，则两个 $d_i$ 为 0 和 0.5，风险约为 0.168 和 0.310。若整批只有这两个样本且只留一个，选择第一个。计算全程没用真实标签。若把风险从大到小取前一名，含义恰好颠倒。用同样方法核对本稿公式、伪代码和实现。

- **查定义。** 每个下标只有一个索引集合。向量相乘前写明维度与运算，归一化写清对谁求和。若有空集合、并列、零分母或越界，按实际实现说明处理办法。这里规定 $M\ge1$，类别并列时固定选择最小类别索引。
- **查时点。** 对每个可学习量写明谁提供监督、谁参与求导、何时冻结。例中类别翻转是离散事件，拟合只更新三个标量。若报告还说端到端更新分类器，应回查梯度路径。
- **查可复现性。** 在实验设置补充实际采用的变换种类、强度、选择依据、校准集规模、拟合与正则化细节。确认变换在任务中保留标签，报告新增推断开销。示例中的演示参数不可充当真实实验配置。
- **查行文。** 删去所有小标题，再读相邻段的最后一句和第一句。若第二段只剩 *Next, we introduce another module.*，把交接处改成尚未满足的条件。改稿时先指出逻辑从哪句断开，给出连续替换段，再在稿外按句解释关键取舍。
