# Experiments · 让每一个比较回到引言里的判断

[逐句看原文与图表](../assets/experiments.html) · [引言](intro-guide.md) · [方法](method-guide.md) · [全篇衔接](manuscript.md) · [默认流程](../guide.md)

**先试一句话。** 假如两路准确率都没有变好，融合准确率却高了，作者还应把故事讲成“两个分支都学得更好”吗？[TCMax 表 1](../assets/experiments.html#09/4.5~T1) 恰好给出这种情形。换到 [AUG 表 3](../assets/experiments.html#19/13.2~T3)，视频追赶、音频略升、融合也升。两篇都可以写成 “Our method improves multimodal performance.” 这句话删掉后两篇都没损失。把前一篇写成**单路优势不足以解释联合收益**，后一篇写成**弱路在不压低强路的条件下追上来**，读者才会分别追问交互发生在哪里、为什么要动态分配分类器。

本页的英文段落据组内图表重新撰写，用于示范写法。原句见各篇内置原页。批注区分原文的推理、数据直接支持的部分以及改稿时更值得写的判断。不要将示范中的数据、条件和图号搬进新课题。

## 从技术报告到可写的实验节

**主线还没定时，只用中文讨论。** 优先读最容易出现预期错误的那一组、同一操作带来相反变化的两列、强对手失效而普通对手未失效的那一行。让作者知道哪项结果真正改变了讲法。若引言提出的原因尚未验证，给一个能区分它和最强替代解释的动机实验。动机实验优先看已有路线和未干预状态。用完整方法减删减版只能检验新设计的作用，不能倒推整个领域都有某个问题。按[主线讨论](../guide.md)停下，等待用户选定方向。

**开始写实验或直接收到改稿要求时**，先把下面五项放在稿外的一行。缺哪项就用现有证据能支持的最具体判断成文，再把真正影响故事的缺口告诉作者。

| 引言要保住什么 | 引言第三段预言的错误 | 方法改动的决定 | 哪组读数能区分解释 | 读完后接受什么 |
|---|---|---|---|---|
| 细粒度已知识别与未知拒绝 | 粗语义使两群得分重叠 | 用类别记忆增强文本 | 同等标注下分看已知准确率、误报与分数分布 | 已知类识别与未知拒绝一起改善，分数重叠缩小 |
| 保留视觉与文字内部关系并能跨模态匹配 | 配对变准，内部近邻却丢了 | 保留匹配并加入结构约束 | 去掉匹配时两种读数反向，再单独去掉结构约束 | 先识别代价，再检验能否在保留匹配时减轻代价 |

**选两篇，再选句。** 先在末表选一篇与本文受损对象接近的，再选一篇能帮助区分相邻解释的。打开对应讲义，读引言预期、方法交接、关键实验句及前后句，核对真正用于推理的行列或面板。第一篇借“要看什么”，第二篇借“如何区分”。若作者指定论文或盲测范围，遵守范围，避免任何会泄题的对读。新稿只使用本稿的事实。图表、原稿和日志不一致时按可复核的版本核查，无法判定的数字留在稿外。

### 先排问题，再排表

通常先交代可比条件，再用主结果回答“任务上兑现了吗”，随后用最有辨别力的比较回答“为什么在这里兑现”，最后交代边界、代价和迁移。按证据调整顺序。若分组反转本身是核心发现，先让读者看反转。若方法是否有效取决于选择时机，把时间轨迹紧接主结果。消融不自动占据故事中心。不要为了凑齐小节新增并不存在的图或实验。

- [MDCEE 5–8 段](experiments/18.md)依次读已知分类、联合识别、未标注池、独立检测。一列总分回答不了两种能力，先拆结果再谈机制。
- [GR-LoRA 5–8 段](experiments/11.md)把长序列放在前面，先让时间累积这个担忧接受最直接的考验。随后区分回收和分支选择，投影问题与路由问题各有读数。
- [PAF 7 段](experiments/05.md)把去掉筛选、替换筛选依据和两种筛选错误放在一个分析段里。同一个问题跨表和图就连续写。下一段才换到学习目标。
- [TAI++ 11–12 段](experiments/21.md)先让读者看到不同外观下哪里产生响应，再比较增加提示的收益。证据可以先图后表，关键在于后一项补足前一项还不能回答的内容。

**成文默认一个独立实验问题一个完整分析段。** 同一问题的不同数据集、一张图的三个面板、一张表的若干行和它们的解释留在同一段。协议过多时把复现细节放设置段、表注或附录。两个问题若必须改变参照、读数或结论才讲得通，再分段。段号和句号只用于教学，正文不列提纲。每段首句概括可验证判断或明确比较，段中给条件和最小充分证据，段尾解释读数排除了什么、为何影响任务目标。段尾留下的对象要在下一段实际测量。

## 不同小节里的句子怎样接

### 设置 · 先给后来需要的区别起名字

首句界定输入、监督条件或数据域。下一句说明划分为什么能暴露所说困难，尤其要写清什么在训练可见、什么到测试才出现。然后把基线按要排查的解释分组。指标第一次出现时交代对象、方向、聚合轴和必要阈值。最后补共用底座和预算、独有参数、复现来源和重复方式。主表有两组不同监督或预训练条件就先分组，再在组内比较。不要在这里重复方法推导。

[图文检索 3.3–3.7](../assets/experiments.html#20/3.3) 的关键是先把“什么算检索正确”说清，再让指标随之改变。可压成一段。

> For cross-modal retrieval, we report R@A to measure whether the top A results contain a paired item. In the single-modal and mixed settings, several unpaired items can be relevant to the same query. We therefore use NDCG@A to give greater weight to highly relevant items near the top of the ranking, with relevance estimated from caption similarity using ROUGE-L.

第一句的 paired item 成为第二句的参照。第二句只改变相关性的含义，第三句的 therefore 才有依据。写 OOD 时对应的问题是已知样本被错分与未知样本被误收如何区分。写持续学习时要交代平均增量准确率与最终准确率各自覆盖哪些时点。

### 主实验 · 先决定哪一列决定胜负

1. 开头给一个有范围的主要发现。数据集、监督档、任务长度或缺失条件中，只把改变判断的条件提前。表号附在判断或比较旁。
2. 先汇总已核对的范围，再取一组读者能重算的锚点。比较最强可比对手回答竞争力，比较同协议同底座回答具体变化。若两个对手不同，说明换参照的理由。没有逐列核对就不用 all、consistently 或 best。
3. 下一句处理最强替代解释。换一列检验另一项能力，换难度看收益集中在哪里，或点明例外。不能只拿最大的差值当证据。
4. 末句说清这组比较已经改变了哪个判断。若主表只给最终成绩，就落到任务表现。要讲原因，下一句指向能看见该过程的读数。

**对读 [TCMax 4.3–5.3](../assets/experiments.html#09/4.5) 和 [AUG 6.5–6.9](../assets/experiments.html#19/6.5)。** 前者选择单路集成作为能解释来源的参照，后者检查多套任务上融合有没有超过单路。以 TCMax 为例，表 1 与表 2 可以这样连起来。

> On CREMA-D, TCMax with concatenation improves joint accuracy from 75.0% for the unimodal ensemble to 77.6% (Table 1). Neither branch improves in isolation. Audio accuracy changes from 61.8% to 61.7%, and video accuracy falls from 61.6% to 59.0%. The gain therefore emerges when the two predictions are combined. To examine how the predictions differ, we compare their Jensen–Shannon divergence, which decreases from 0.312 to 0.284 (Table 2).

| 句位 | 这一句为什么在这里 | 再往下写什么 |
|---|---|---|
| 1 | joint 定义要解释的收益，主语带上拼接版本，避免拿同表另一版本的数字。 | 单路本来就更强也能有这个总分。 |
| 2 | in isolation 指定替代解释需要观察的对象，短句承担关键转折。 | 需要两路各自的证据。 |
| 3 | 语义相同的两组数字并列。0.1 点用 changes，另一列给方向。 | 两边都没有提高，读者可以重判总分来源。 |
| 4 | combined 回指首句的 joint，结论落在联合预测上。 | 交互的具体形式还看不见。 |
| 5 | 将 predictions 变成下一张表可测的分布差异。 | 分布更接近也会出现在一起犯错时。若要声称纠错，需分开一致正确、同时错误和一对一错。 |

不把这组结果写成“散度越低融合越好”。同篇 AVE 上共享头版散度最低，融合准确率 64.5% 却低于 QMF 的 65.1%。例外决定末句停在哪里。

**换到 OOD 检测，改用另一种解释。** [MDCEE 表 1](../assets/experiments.html#18/5.3~T1) 和 [表 4](../assets/experiments.html#18/8.4~T4) 使用同一数据和标注预算。联合分数上升也可能只因已知类分得更准，因此直接查未知误报。

> With 20 labels per class on CUB-200-2011, MDCEE improves ID accuracy from 91.75% for CFSG-CLIP to 92.59% (Table 1). At a true positive rate of 95%, it also reduces the false positive rate from 82.17% to 77.28% (Table 4). AUROC rises from 71.84% to 78.95%, extending the detection gain beyond this operating point. The improvement thus covers both recognition of known classes and rejection of closely related unknowns.

第一句固定数据、标注预算与对手。第二句转到单独测量检测错误，给出固定的工作点。第三句用曲线面积回答“是否只在一个阈值有效”。第四句回到引言的双目标。若稿件明确指定正类，可进一步把误报写成相应样本怎样被错判。不要把跨阈值汇总改善说成每个阈值都胜出。下一段可追问得分分布发生了什么变化。

### 消融 · 让比较只改变要解释的决定

先把“模块很重要”换成“在已有 A 的时候，B 还解决哪一种错”。第一句点出最自然的替代操作和它保留的条件，第二句给真正匹配的两行，第三句看原来被混在总分里的对象，末句回到方法中改变的动作。若两行同时多了一次计算和一种策略，给整体差异，单项贡献等待同预算对照。

| 已有证据 | 最有信息的一对 | 能写到哪一步 |
|---|---|---|
| 只给基线、A、A+B | [IntS² 7.1–7.4](../assets/experiments.html#16/7.2) 同一任务切分内分两次读 | A 相对起点，B 在 A 上的条件增量。B 单独能否成立仍未知。 |
| 基线、A、B、A+B 都有 | [ITP 10.1–10.6](../assets/experiments.html#17/10.5) 比较 B 在有无 A 两种情况下的变化 | 先统一方向，再看两次差值之差。双开最好能支持组合有用。谈额外协同时还要算交互、看重复波动并排除预算差异。 |
| 只给两种单开与双开 | [NISP 5.1–5.5](../assets/experiments.html#15/5.3) 用完整行分别对两条单开行 | 可比较两项各自移除的代价，缺全关时无法构造完整交互。 |
| 同一操作可改时机或方向 | [IPRM 8–9 段](../assets/experiments.html#14/9.4) 对比本批使用与下批使用，[TaAM-CPT 14 段](../assets/experiments.html#22/14.4) 固定来源只换方向 | 保留操作，改变最需要解释的决定。前者读时效，后者读谁向谁传递。 |
| 整项去掉损失很大 | [PSKD 13.1–13.3](../assets/experiments.html#10/13.3) 给固定教师也做历史选择 | 51.52% 到 28.18% 说明固定教师已经解决一大部分，28.18% 到 26.08% 才对应渐进更新相对固定方案的差异。 |

**完整写一次 [AUG 表 3](../assets/experiments.html#19/13.2~T3)。** 如果只说 “Removing adaptive allocation reduces accuracy by 4.24 percentage points.”，读者还不知道固定方案有几个分类器，也不知道是哪个模态改变了结果。

> To examine whether the timing of classifier allocation matters, we compare two strategies that both finish with one audio classifier and ten video classifiers on CREMAD (Table 3). Assigning video classifiers adaptively raises video accuracy from 0.6156 to 0.6828, while audio accuracy increases only slightly, from 0.6774 to 0.6835. The gap thus narrows from 0.0618 to 0.0007 as the video branch catches up. Joint accuracy rises from 0.8091 to 0.8515 and remains above the 0.8118 obtained with twelve fixed video classifiers.

第一句把数量相同放进比较条件，第二句用 while 分开两路增量，第三句用 catches up 说清差距怎样消失，第四句用联合成绩回应目标，再给更多固定容量一次机会。相同的是最终数量，累计训练计算量未经匹配。若要论证同算力的优势，还需相同计算预算。若文中没有分支读数，拿掉追赶结论，不能从融合涨点倒推。

**反向结果通常更值得写。** [图文检索表 V](../assets/experiments.html#20/8.4~TV) 里，去掉匹配损失和去掉结构约束回答两个问题。先展示代价，再换回保留匹配的条件评价补救。

> On FLICKR30K, removing the matching loss lowers text-to-image R@1 from 73.3 to 65.7 but raises text-to-text NDCG@10 from 73.0 to 73.7 (Table V). The matching objective therefore improves paired retrieval at a cost to the ranking of neighboring texts in this comparison. With matching retained, adding structure-aware distillation raises the two scores from 67.3 and 72.7 to 73.3 and 73.0, respectively. Preserving neighborhood relations thus recovers part of the within-text ranking quality while improving cross-modal retrieval.

第一句的 but 保留方向分歧。第二句把两列译回两种任务行为。第三句的 With matching retained 明说换了对照，不能把 65.7 到 73.3 算作结构项的贡献。末句用 part，因为 73.0 还没追平 73.7。若要讨论混合检索，再核对相应行，不能把这里的结论写成全任务最佳。

### 可视化 · 先写读者能在图上指出来的变化

同一张图承担的任务可以不同。[MDCEE 17–18 段](../assets/experiments.html#18/17.1)先给分布重叠的判据，[IGM 12–13 段](../assets/experiments.html#13/12.1)把曲面接到分层统计，[TAI++ 11 段](../assets/experiments.html#21/11.4)固定语义改外观，[图文检索 17–18 段](../assets/experiments.html#20/18.6)让错误项的内容直接暴露邻域混杂。选图时先写下“如果旧解释是对的，我也会看到这幅图吗”。会的话，图负责说明现象，把判别交给恰当的定量对照。

**句序按观察动作排。** 开头点出要验证的判断，再交代一根线、一个点或一种颜色代表谁。先读参照在何处犯错，再写同条件下哪个具体区域、时段、类别或排序位置发生变化。将这个变化接回任务读数。若两张图的坐标、归一化或抽样规则不同，只比较有共同意义的关系。图注放数据、条件、颜色、方向与面板定义，正文解释其中最有辨识度的差异。

**分布图与轨迹。** 接前面 MDCEE 主结果段，读[图 4a–c](../assets/experiments.html#18/18.2~F4)。先问已知与未知是否更好区分，避免把所有样本分数一起变大当成成功。

> To examine the reduction in FPR95, we compare the distributions of the maximum logit for ID and OOD samples on CUB-200-2011. With the base text embeddings, the two distributions overlap around their peaks (Fig. 4a). With the enriched embeddings, the ID scores concentrate above most OOD scores, leaving less overlap between the two groups (Fig. 4b). This separation is consistent with the higher AUROC in Table 4. During training, the enriched embeddings also retain a larger fraction of ID samples at most later checkpoints, although the OOD rejection curves cross at several points (Fig. 4c).

第一句复用主表里待解释的错误，给出横轴。第二句指明原来混在哪里。第三句以相同句首换掉文本条件，比较各自面板内部两群的位置，避免把不同横轴直接相减。第四句把图和检测排序接上。第五句换到训练期，按时间限定并保留交叉。若讨论只到测试分布，前四句就够。若引言的核心是筛选行为，优先写图 4c 并给相应时间点。

**热图和失败案例。** [TAI++ 图 4](../assets/experiments.html#21/11.5~F4)并排放入同一张图片，不需要说模型“学到了丰富知识”。先让读者看到热点的具体落点。

> Figure 4 compares the similarity between each class prompt and local image features for the same set of images. In the nighttime example, the strongest response of TAI-DPT lies above the cars, whereas the response of PVP overlaps the cars at the lower right. The latter response also extends onto the road. This example illustrates how the visual prompt responds to an object under poor illumination, even though its response is spatially diffuse.

第一句定义颜色的来源，第二句的 above 和 lower right 允许读者反查位置，第三句保留背景响应，最后一句把证据限制到这张图。表 4 的分类 mAP 可支持识别变化，无法把热图变成像素级定位正确率。要比较定位可靠性，应在匹配图像和同一尺度上检验目标区域覆盖及背景响应。

| 图或诊断 | 先找到什么 | 哪项复核最关键 |
|---|---|---|
| [样本顺序与代表例](../assets/experiments.html#12/12.1) | 同批高分与低分项目有哪些可指认的差别 | 排序能解释谁被提前，收益是否来自顺序要控制样本频次 |
| [训练轨迹](../assets/experiments.html#15/9.1~F6) | 标出干净样本与错误伪标签的曲线，寻找后期分化 | 有无对齐训练时点、重置和采样，能否分开原始噪声率与后期拟合 |
| [低维投影](../assets/experiments.html#22/18.3~F6) | 每个点是样本、类别提示，还是对各提示的相似度向量 | 分步投影坐标未必可比。查原空间距离或表 8 中只更换传递方向的一对 |
| [检索列表](../assets/experiments.html#20/18.6~F7) | 固定查询及截断，在第几位混入何种错误语义 | 配对错误与语义近似可共存。回总体排序指标核验，个例不估计频率 |
| [任务专属信息](../assets/experiments.html#16/10.1~F5) | 对同一样本比较正确类与最强竞争类的差值 | 先复算融合前后的胜负，再核总体有没有受益。不把挑出的成功例外推到所有任务 |

### 其他常见小节怎样收束

- **敏感性。** 先交代控制变量和实际扫描点，说明哪个读数在哪个区间基本不动，越过哪里哪一项先恶化，再给选值理由。[TaAM-CPT 16.3–16.7](../assets/experiments.html#22/16.3)把越过原底座和接近平台分开。不同数据集还同时改变了类别数、模态和底座，若想解释每类覆盖，需同任务变更每类预算。
- **扩展和压力测试。** 固定其余条件，分别计算受压条件下的横向名次与同一方法相对自身起点的变化。[MDCEE 表 3](../assets/experiments.html#18/7.2~T3)中，纯已知池到混合池，MDCEE 为 67.21 到 65.27，CFSG-CLIP 为 65.63 到 63.69。两者都降 1.94 点，正确的落点是保留了 1.58 点优势。写“更抗污染”需要更小的退化或相应证据。
- **效率。** 由新增操作引出成本疑问。先说训练、推理、更新还是数据生成，用同一预算单位和硬件给耗时或显存，再配效果。[TaAM-CPT 表 9](../assets/experiments.html#22/15.6~T9)的 17 与 30 分钟对应冻结旧提示与继续更新。还要读旧类是否保持和新类是否学会。早已发生的初训成本与新增成本不要混算。
- **统计与特殊条件。** 均值有优势就写观察到的方向，重复次数和波动照实给出。显著性需要相应检验。百分数从 20% 到 15% 是降低 5 个百分点，相对降低 25%。mAP、AUROC 按表内 0–1 或 0–100 的尺度报告。缺项不填零，跨列归一化、平均方式、指标方向和缩写先核对。只对同一指标、同一尺度做差。按顶会稿件已有评测协议处理，不自行假定正类、阈值或数据来源。

## 写完一段再教作者读一遍

**先交干净正文，逐句批注另放。** 依次说清这一句接前句的哪个词，读者上一刻还可能怎么解释，这句话用哪行、哪列、哪个图中位置作了什么区分，哪一个英文主语或谓语做到了这件事，下一句为何必须跟进。设置句也要说清它决定了后面哪一组比较。对已有稿，先定位最早的跳跃。缺对照属于研究依据问题，选错参照或把局部结果推成全称属于论证问题，主语含混或分母缺失属于表达问题。能直接修的给出修订段和理由，缺证据就给当前可成立的最强写法以及真正能改变它的最小补测。只要成稿时省去教学。

**最后做三次试读。** 遮住方法名和表号，读者还能认出本稿改了哪一步吗？把“提高”改成具体动词，例如保留、滤除、追上、推迟、恢复、转向，图表真的测到了这个动作吗？删掉末句，读者是否失去一项具体认识？如果末句只有 “These results demonstrate the effectiveness of our method.”，把它换成剩下的判断，或直接让上一句的对照收尾。原文的独立引表句和编号观察供分析，仿写时能合并就合并。不把每段都写成同一长度、同一开头或机械的自我质疑。

## 按要解释的问题选两篇

- [AMSS 10.6](../assets/experiments.html#01/10.6) 与 [BSS 9.4](../assets/experiments.html#12/9.4)　**同样动了样本或参数的选择，怎样分开数量、成员和次序？** AMSS 的均匀组保留动态比例，BSS 的同调度消融保留评分规则以外的调度方式。仿写时说清保留了什么。若主张顺序起作用，还要固定逐样本呈现次数。
- [BEM 7.3](../assets/experiments.html#02/7.3) 与 [ADTE 9.2](../assets/experiments.html#08/9.2)　**平均分上升时，原来最容易出错的对象怎么样了？** BEM 按一图正类数切片，ADTE 把类置信度和该类准确率并读。先选引言点名的易错组，再看方法究竟改变判断还是只改变把握程度。
- [SPCP 8.4](../assets/experiments.html#03/8.4) 与 [图文检索 8.4](../assets/experiments.html#20/8.4)　**同一开关让两列反向，下一句应该改什么条件？** SPCP 固定截断时机同时看近端与远端，再换时机。检索先用匹配开关展示取舍，再固定匹配切换结构项。先让冲突出现，再给出补救的对照。
- [ANGA 11.6](../assets/experiments.html#04/11.6) 与 [ITP 10.5](../assets/experiments.html#17/10.5)　**总方案已经很强，怎样证明第二步仍有工作可做？** ANGA 留住检索与提示，单独加入对齐。ITP 留住总体剪枝，单独加入逐样本筛选。第二步的理由都要从第一步仍留下的错误说起。
- [PAF 7.6](../assets/experiments.html#05/7.6) 与 [NISP 5.3](../assets/experiments.html#15/5.3)　**错误样本减少，究竟是筛得更准，还是不再学错？** PAF 从同一时点的保留率与滤除率看筛选，NISP 把错误伪标签的轨迹放入后期训练。先区分进入训练的错误有多少和错误如何被模型吸收。
- [LFM 7.7](../assets/experiments.html#06/7.7) 与 [AUG 13.2](../assets/experiments.html#19/13.2)　**相同的分支差距能不能代表相同的学习质量？** LFM 的小差距可能伴随低融合分数，AUG 的差距缩小伴随视频追赶。把两路与联合成绩写在一起，用强路变化排除压低强者的解释。
- [AOE 9.2](../assets/experiments.html#07/9.2) 与 [TAI++ 11.5](../assets/experiments.html#21/11.5)　**一个例子为什么有资格代表所说的困难？** AOE 保持异常身份，改变与已知类的语义关系。TAI++ 保持类别，改变可见外观。先按预期的差异组织样例，再选两处可以直接指出的读数或位置。
- [TCMax 4.5](../assets/experiments.html#09/4.5) 与 [MDCEE 18.2](../assets/experiments.html#18/18.2)　**两群分数更近或更远，本身就说明任务变好了吗？** TCMax 预测更近仍需看联合判断是否正确，MDCEE 分布更开仍需看误报与排序。先点明比较的是哪两群，再用独立的任务读数确定意义。
- [PSKD 13.3](../assets/experiments.html#10/13.3) 与 [IPRM 9.4](../assets/experiments.html#14/9.4)　**两个方案都用了历史信息，区别在哪个时点？** PSKD 让一次选出的固定教师与持续更新的教师竞争，IPRM 让下一批纠偏与当前批使用探测结果竞争。主语写成何时采用信息，再控制重训或前向开销。
- [GR-LoRA 7.3](../assets/experiments.html#11/7.3) 与 [IntS² 7.3](../assets/experiments.html#16/7.3)　**末轮领先，能否解释旧任务保持与新任务学习？** GR-LoRA 增加路由读数，IntS² 拆分共享、专属与相关性融合。给各自设计配直接读数，若要声称遗忘减轻还要看旧任务相对先前的退化。
- [IGM 9.1](../assets/experiments.html#13/9.1) 与 [TaAM-CPT 14.4](../assets/experiments.html#22/14.4)　**多路同时学习，哪一条信息传递路径值得保留？** IGM 按修正来源和更新轮次比较双向与单向，TaAM-CPT 固定来源再换箭头方向。读懂每列是哪个时点、哪一路的成绩，不能预设双向一定更好。

### 换领域练一次 · 流式语音识别

以下为虚构教学数据，与组内 22 篇的结果分开。目标是在高负载下少漏短片段。基线与新方案在普通负载下的词错率依次为 8.0% 和 7.2%，高负载下是 13.0% 和 12.2%。高负载下，固定优先处理短片段时词错率 12.7%。改按等待时间提前调度后，短片段漏识率从 15.1% 降至 10.3%，长片段从 4.2% 变为 4.4%。试着用这组数据回应“更抗负载、调度有效、两类同时受益”三个说法。

> Under high load, scheduling short segments by waiting time reduces the word error rate (WER) from 13.0% for the baseline to 12.2%. The same 0.8-point advantage holds under normal load, with WER rising by 5.0 percentage points for both systems as load increases. A fixed policy that already prioritizes short segments achieves 12.7% WER under high load. Incorporating waiting time into this policy lowers WER by a further 0.5 points. The short-segment miss rate drops from 15.1% to 10.3%, while the long-segment miss rate rises slightly from 4.2% to 4.4%.

第一、二句借 [MDCEE 7.2](../assets/experiments.html#18/7.2)，同样领先不等于随压力升高退化更慢。第三、四句借 [AUG 13.1–13.3](../assets/experiments.html#19/13.2)，先给固定优先的成绩，等待时间能解释的比较只有后面 0.5 点。最后一句借 [图文检索 8.4](../assets/experiments.html#20/8.4)，保留两类变化方向不同的事实。分组漏识率直接回答目标。要把整体词错率的变化分摊给短片段，还缺各组词数和错误构成。

## 22 篇逐句讲义与对读入口

打开[离线实验逐句读](../assets/experiments.html)。点“精读”定位本篇的关键比较，点某一类可轮换本篇同类段落，点“跨篇读”看下一篇同类段落。右上选图表，左侧可缩放和回到原句。底部能对读同篇引言与方法。先自己分析会暂时隐藏参考判断和批注，练习可在刷新前导出。讲义里 7.2 指该篇实验第 7 段第 2 个教学单元。页码从所给 PDF 首页起算，文中图表沿用原编号。逐篇讲义与彩色页均在 Skill 内。

| 逐篇讲义 | 原页 | 段 | 句与分句 | 关键句与图表 | 最值得带回新稿的问题 |
|---|---:|---:|---:|---|---|
| [01 AMSS](experiments/01.md) | 6–12 | 15 | 150 | [10.6](../assets/experiments.html#01/10.6) · [表 6](../assets/experiments.html#01/10.6~T6) | 选多少与选哪些。把动态配额放进句首，句子的动词只改变路内抽样。要单独讨论缩放，再固定入选集合比较权重。 |
| [02 BEM](experiments/02.md) | 7–10 | 12 | 52 | [7.3](../assets/experiments.html#02/7.3) · [表 3](../assets/experiments.html#02/7.3~T3) | 总体均值藏住谁。把CLIP放在两种改动中间读。想把反转归给损失，再回表5固定提示组合。 |
| [03 SPCP](experiments/03.md) | 4–7 | 13 | 44 | [8.4](../assets/experiments.html#03/8.4) · [表 5](../assets/experiments.html#03/8.4~T5) | 同一操作何时反向。同一动作带两个相反谓语，下一句才有必要问能否把截断提前到训练中。 |
| [04 ANGA](experiments/04.md) | 5–8 | 16 | 65 | [11.6](../assets/experiments.html#04/11.6) · [表 2](../assets/experiments.html#04/11.6~T2) | 强参照上还缺什么。用 even when 指出已有两种补救后保留的增量。若要解释方向变化，下一步测量重建样本与完整样本更新的夹角。 |
| [05 PAF](experiments/05.md) | 5–8 | 14 | 52 | [7.6](../assets/experiments.html#05/7.6) · [图 3](../assets/experiments.html#05/7.6~F3) | 怎样排除只是筛得更严。两个分母对应两群样本，两个方向共同反驳简单收紧阈值。再用表5核对任务端收益。 |
| [06 LFM](experiments/06.md) | 5–10 | 14 | 103 | [7.7](../assets/experiments.html#06/7.7) · [表 3](../assets/experiments.html#06/7.7~T3) | 分差缩小的两条路径。让同一个分支贯穿递增过程。再读表4出现小差距而融合很差的条件，交代为何仍需要任务监督。 |
| [07 AOE](experiments/07.md) | 5–9 | 16 | 76 | [9.2](../assets/experiments.html#07/9.2) · [表 5](../assets/experiments.html#07/9.2~T5) | 软化和保留语义的区别。先把随机软标签保留什么、破坏什么写清，随后才能解释与学习温度的差异。温度本身另与固定温度比较。 |
| [08 ADTE](experiments/08.md) | 7–10 | 18 | 61 | [9.2](../assets/experiments.html#08/9.2) · [表 4](../assets/experiments.html#08/9.2~T4) | 固定输出校正再看筛选。先把另一条校正路径留住，再追问原本漏掉的尾类是否真的识别正确。置信度增加不能替代准确率。 |
| [09 TCMax](experiments/09.md) | 7–9 | 9 | 39 | [4.5](../assets/experiments.html#09/4.5) · [表 1](../assets/experiments.html#09/4.5~T1) | 弱一些的分支怎样融合得更好。相反方向放在同一句，下一句接表2检验交互。分歧减小还需检查一致正确与一致错误的比例。 |
| [10 PSKD](experiments/10.md) | 5–9 | 15 | 62 | [13.3](../assets/experiments.html#10/13.3) · [表 4](../assets/experiments.html#10/13.3~T4) | 教师存在与教师改变。先给固定教师相对常规训练的收益，further 只落在剩下的2.10点。要区分时机和重训代价，还要配平预算。 |
| [11 GR-LoRA](experiments/11.md) | 6–9 | 10 | 41 | [7.3](../assets/experiments.html#11/7.3) · [表 3](../assets/experiments.html#11/7.3~T3) | 把回收和选错分支分开。把两次增量分配给各自的操作，再读图4的选准率，避免把总收益都记给回收。 |
| [12 BSS](experiments/12.md) | 5–7 | 12 | 63 | [9.4](../assets/experiments.html#12/9.4) · [表 3](../assets/experiments.html#12/9.4~T3) | 评分有效与顺序有效。句首固定调度，两个谓语交代差距如何缩小。要检验先后本身，再保持呈现次数逐样本相同，仅打乱出现顺序。 |
| [13 IGM](experiments/13.md) | 5–7 | 15 | 103 | [9.1](../assets/experiments.html#13/9.1) · [表 3](../assets/experiments.html#13/9.1~T3) | 何时开始需要双向交互。让共同起点与随后分化同句出现。比较前说清每列对应哪一路更新以后，曲面与奇异值留给另一项主张。 |
| [14 IPRM](experiments/14.md) | 4–7 | 17 | 91 | [9.4](../assets/experiments.html#14/9.4) · [表 3](../assets/experiments.html#14/9.4~T3) | 同一批现在改还是以后改。主语直接点明权重生效的时点。若要排除多算一次的影响，给延后组补同等计算但不提前使用权重。 |
| [15 NISP](experiments/15.md) | 4–7 | 11 | 54 | [5.3](../assets/experiments.html#15/5.3) · [表 3](../assets/experiments.html#15/5.3~T3) | 少误收是否牺牲整体识别。先给条件增量与任务结果，再借图6看何时开始拟合错误标签，区分标签质量与学习行为。 |
| [16 IntS²](experiments/16.md) | 5–7 | 10 | 39 | [7.3](../assets/experiments.html#16/7.3) · [表 2](../assets/experiments.html#16/7.3~T2) | 两步分别补回什么。先补任务特异性再谈怎么用。若要分别讨论稳定性和可塑性，继续分读旧任务保持和新任务学习。 |
| [17 ITP](experiments/17.md) | 5–7 | 14 | 47 | [10.5](../assets/experiments.html#17/10.5) · [表 3](../assets/experiments.html#17/10.5~T3) | 全局通过后仍要逐样本检查。把第一步写成第二步的比较条件。再将额外剪枝数量匹配到随机或固定掩码，才好分开稀疏度和输入依赖性。 |
| [18 MDCEE](experiments/18.md) | 6–10 | 19 | 79 | [18.2](../assets/experiments.html#18/18.2) · [图 4](../assets/experiments.html#18/18.2~F4) | 分数平移与两群分开。看每幅图内部两群的相对位置。若所有样本同时右移，检测排序未必有变化，接表4查AUROC和误报。 |
| [19 AUG](experiments/19.md) | 6–10 | 18 | 110 | [13.2](../assets/experiments.html#19/13.2) · [表 3](../assets/experiments.html#19/13.2~T3) | 缩小差距的是哪一侧。先固定最终数量，再让两个增量解释差距。下一句接融合分数，检验弱路追赶有没有转化为任务收益。 |
| [20 图文检索](experiments/20.md) | 5–11 | 18 | 101 | [8.4](../assets/experiments.html#20/8.4) · [表 V](../assets/experiments.html#20/8.4~TV) | 同一次删项让两个目标分化。分别在同一指标内做差。先用反向变化说明冲突，再保持匹配、仅切结构项检验缓解，不能跨指标相减。 |
| [21 TAI++](experiments/21.md) | 5–7 | 13 | 64 | [11.5](../assets/experiments.html#21/11.5) · [图 4](../assets/experiments.html#21/11.5~F4) | 同一类别换外观后看哪里。同一列先指认目标和响应位置，再对照上方TAI-DPT。若想声称通常更准，需在更多带标注的图上测覆盖。 |
| [22 TaAM-CPT](experiments/22.md) | 5–8 | 18 | 78 | [14.4](../assets/experiments.html#22/14.4) · [表 8](../assets/experiments.html#22/14.4~T8) | 共同训练之外还要检验方向。把传递方向放在谓语之前，下一句回查来源模态是否也保住了表现，图6只帮助读者看训练过程。 |

### 范围与句子密度

取 22 份主文的实验设置、结果与相应分析，按原文顺序保留作者的分组或列项。跨页跨栏按句首定位。主段里独立引导语、编号分句和部分并列论据分开批注，共 317 个段或论证单元、1,574 条句子与分句批注。标题、图表内文字、图注、脚注、页眉、参考文献、独立结论和附录不计作实验正文句。部分原页同时含相邻章节。187 处图表入口用于复核版面，包含与实验同页的图表。图注和表格数据用于判断原文主张，不计入句数。

| 主要写作任务 | 涉及篇数 | 段或论证单元 | 句及分句 | 每段单元中位数 |
|---|---:|---:|---:|---:|
| 设置 | 22 | 91 | 485 | 4 |
| 主实验 | 22 | 47 | 256 | 5 |
| 消融 | 21 | 40 | 185 | 4 |
| 可视化 | 15 | 22 | 106 | 5 |
| 其他分析 | 12 | 21 | 99 | 4 |
| 敏感性 | 21 | 44 | 183 | 4 |
| 扩展 | 20 | 38 | 198 | 4.5 |
| 效率 | 13 | 14 | 62 | 5 |

分类取每段主要任务。比如 PAF 在消融中解释图 3，按消融计一次。15 篇有以可视化为主的段落，不能据此推断另 7 篇没有图。中位数只帮助估计一次论证的信息量。主实验常要同时容纳参照、范围、关键一对、第二读数与解释，消融常能把控制条件和对照放在同一句。取它们的密度和推进方式，依照自己的证据决定句数。
