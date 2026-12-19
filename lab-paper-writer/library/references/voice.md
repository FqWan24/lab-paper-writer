# 组内 22 篇的共同写法

摘要按[22 篇摘要逐句指南](abstract-guide.md)查任务范围、卖点的句位、怎样用主结果收束。引言按[逐句写作指南](intro-guide.md)查 22 篇原句、段落任务与 125 处交接。全文抽样的节奏另见本页下方。

**认准上一步的产物，把它带到下一步。** 引言先替最接近的前人说清楚为什么有效，随即回到它最有说服力的那个对象。方法每小节接住上一节产出的量。实验把引言中的对象再测一次。全文反复出现同一组名词，而动词从描述、比较，转到解释和干预。

## 已经有初步主张时，用这些线索把它讲得更具体

先考虑同行为什么要关心本文，再查下面的表。每篇论文都有很多可解释的观察，只保留能把读者引向关键设计的那一条。

| 从报告出发 | 优先寻找 | 组内例子 |
|---|---|---|
| 结果里保留了一列看似没有变化的数 | 固定不动的那一侧排除了什么解释 | AUG 固定强支，BSS 固定打分规则，PSKD 保留 ID 学习 |
| 指标已经改善，任务却没同步改善 | 同一个好指标背后是否混入另一种情况 | LFM 的差距，PAF 的置信度，图文检索的配对距离 |
| 平均结果很好，局部仍有反常 | 换分母、分组、固定旧对象，或只查通过筛选的部分 | ANGA、IntS²、ITP、BEM |
| 命中了一类错误，但加入第二个模块才稳定 | 第一个操作留下了什么可预见的代价 | GR-LoRA 的分支错配，NISP 的噪声累积，ADTE 的全局参数 |
| 看似只是改了系数、损失、步骤或分支 | 默认选择是粒度、顺序、时刻、方向，还是信息来源 | AMSS、IPRM、IGM、SPCP、AOE |
| 报告没有预实验 | 极端条件下目标是否仍奖励所需能力，或现有输入能否完成下一步 | TCMax、TAI++、TaAM-CPT、MDCEE |

## 每篇对本文的实际启发

阅读时先遮住“设计选择”一列。看完反差，试着独立预测需要保留或改变什么。若自己的引言做不到这一点，就在最弱的转折处补一个读者能复述的理由。

| 组内稿 | 先承认的价值 | 再追一步 | 设计选择 | 原稿定位 |
|---|---|---|---|---|
| 01 AMSS | 整支步幅变小 | 同为 0.2，缩放每个参数与只更新两成参数不同 | 把一个系数拆成选多少、选哪些 | 表 1 与表 6 |
| 02 BEM | 熵最小化提高优势类分数 | 一图多标签时，其他正确类别也在竞争 | 分开估计有几个正类和哪些类更可靠 | 图 1 与表 3 |
| 03 SPCP | 少数单元能支持正确识别 | 保持单元次序，异类也能触发相同峰值 | 在训练期限制单项支配，扩大决策依据 | 图 1、图 2 与表 5 |
| 04 ANGA | 重建让缺失样本参与联合学习 | 分别与自身独训表现比，完整组损失更大 | 保护完整组的更新信号，再扩大可信参照 | 图 1c 与表 2 |
| 05 PAF | 预测波动反映扰动敏感性 | 最大概率接近仍可对应不同表征 | 同种扰动往分类头前移一层测量 | 图 1 与表 5 |
| 06 LFM | 两支差距缩小通常值得追求 | 极端监督使差距最小，联合识别也最差 | 类别之外，再学两路输入是否来自同一事件 | 图 1、表 3–4 |
| 07 AOE | 压低异常样本的分类置信度 | 拒识校车仍应允许它更接近卡车 | 将目标的平滑程度与相对关系分开 | 图 1、定理 1–2 与表 4 |
| 08 ADTE | 低熵增强视图更值得保留 | 类偏差可在投票前改变入选次序 | 先给熵参数自由度，再让参数随类别调整 | 图 1、图 3 与表 4 |
| 09 TCMax | 联合目标鼓励模态交互 | 一支已解释标签时，另一支贡献空间收缩 | 让单支标签信息与模态关系进入同一目标 | 式 (2)、(6) 与表 1 |
| 10 PSKD | 回退到较早模型可以改善拒识 | 继续训练仍能学到有价值的 ID 信息 | 从较早阶段带回不确定性，保留样本学习 | 图 1、图 3 与表 4 |
| 11 GR-LoRA | 投影守住旧知识 | 不能写入共享参数的分量仍可能有用 | 分开存放，再解决任务未知时的错配 | 式 (4)、表 3 与图 4 |
| 12 BSS | 批内优化能缓解强弱不均 | 同一准则反排课程，收益方向改变 | 把出现时机变成新变量，再问谁该先来 | 图 1、表 3 与图 4 |
| 13 IGM | 交替投影能减少相互干扰 | 连续限制方向可能挤压后续适应空间 | 按源模态输出敏感性调整更新方向 | 图 1、表 2–3 与图 4 |
| 14 IPRM | 本批预测能反映模态强度 | 测完时首次融合已完成 | 先探测，同批重算融合，再更新参数 | 算法 1 与表 3 |
| 15 NISP | 伪标签帮助测试时更新 | 早期改善后退化，错误监督会累积 | 分开改善初筛与对残余错误的耐受 | 图 1、图 6 与表 3 |
| 16 IntS² | 累计统计可稳定跨模态匹配 | 固定早期任务看相关能量逐渐流失 | 分开保存两类关系，按输入组合 | 图 1、表 2–3 与图 5 |
| 17 ITP | 平均贡献高的参数值得保留 | 只查入选参数，仍有异常高的个例响应 | 长期排名与当次偏离各有一个判断 | 图 1、图 3 与表 3 |
| 18 MDCEE | 类名为筛选提供语义依据 | 近邻类别共享粗属性，局部属性能区分它们 | 固定类名，交换所附视觉记忆作为对照 | 图 1、图 4 与附表 V |
| 19 AUG | 同步进度可改善失衡 | 保留强支，单独提高弱支分类能力仍有收益 | 拟合残差，再决定何时追加分类器 | 图 1 与表 3–4 |
| 20 图文检索 | 图文配对改善跨模态匹配 | 跨模态召回与文内近邻排序可反向变化 | 从对齐一对样本推进到保留一批邻接关系 | 图 1–2 与表 V |
| 21 TAI++ | 文本替代降低视觉标注需求 | 加描述仍未直接解决类内视觉差异 | 先学伪视觉提示，后迁到文字侧 | 图 1、图 4 与表 4 |
| 22 TaAM-CPT | 文本可以替代多种模态的下游训练输入 | 都用文本仍可能各自重建训练流程 | 说明每次扩展新增什么，已有对象如何复用 | 图 1 与表 7–9 |

## 怎样写得像这一组作者

### 一段只做一次有分量的转向

先用两三句把路线推到最强，再让转折后的主语精确指向末句里的对象。用一至两句完成比较，末句给出新判断。遇到新的因果问题就换段。以下英文均为根据组内材料重新写的示范，目的在于展示句子之间的接力。

**让第二段的终点成为第三段的起点。** 以 ADTE 的前端筛选为例。先用计算代价串起两条路线，再把两者共同的选择写到末句。

> Test-time adaptation methods use multiple views of an image to improve the prediction for that image. Prompt tuning uses selected views to update the prompt, but requires optimization at test time. Aggregating predictions over selected views avoids this update, although the final prediction still depends on which views enter the ensemble. Both strategies favor views with low prediction entropy.

> However, selecting views by Shannon entropy ignores which class receives the highest probability. Two views with identical probabilities assigned to different classes receive the same entropy score. Figure 1(a) shows that CLIP generally assigns higher confidence to classes it recognizes more accurately. Accounting for these differences requires class information at selection time, since correcting the final scores cannot recover a discarded view.

前段末句写两类方法都优先选择低熵视图。后段直接点出按熵筛选忽略了哪项信息，再用交换类别不改变熵的例子解释。图里能读到类别间的置信度差异，是否已经造成具体误筛还要看筛选结果，不能把图说成按样本频次分组的校准实验。末句点明为什么要在筛选时处理，下一段再写可调指数与逐类估计。

**让设计自己制造下一段的需求。** 以 GR-LoRA 为例，第一句话写完成的动作，第二句写新增的推理任务，再用一次具体的误选解释为什么需要处理分支错配。

> We store the excluded update in a task-specific branch. At inference, the model must now select a branch without knowing the task identity. Consider an image from a new class that elicits the highest confidence from an earlier branch. Selecting the most confident branch routes this image to the wrong task.

**用结果说明两个目标为何需要区分。** 以组内图文检索第 7 页表 V 为例，先写两列数字，再精确说出哪两件事能够分开。

> Removing the image–text matching objective lowers image-to-text recall at rank 1 from 85.6 to 78.6 on Flickr30K. The same ablation raises text-to-text NDCG at rank 10 from 73.0 to 73.7. The gain in cross-modal recall thus comes at a small cost to the ranking of textual neighbors.

### 词、语气和句子长短

**核心转折句的语气。** 写完后只读第二段末句和第三段首句。读者应当从这两句看清原先达成的目标和本文确认的缺口。若首句仍是“可能有问题”，按[转折句写法](argument.md)重选主语和谓语。例句中表达一般能力、未测原因的措辞，不能原样移进已经有证据的发现句。

- **优先陈述。** 22 篇摘要里没有直接问号，22 篇引言里仅 5 篇使用问号。构思时大胆追问，成文时让一个明确的主语承担结论。问句适合前文已经铺好两种可能、下一句立刻给出答案的情形。
- **第一人称写决定，研究对象写现象。** 22 篇摘要都使用 we。写设计用 We retain / estimate / decompose / assign。写现象直接用 The gap narrows / The retained fraction declines / Both groups receive …。让正文出现明确动作。
- **把长句留给并行关系。** 两个方案共享操作时，可用 while、whereas 或 both 并排。决定研究方向的那一句尽量短。通过同一名词的重复提示对象未变，通过动词的变化提示新的推理。
- **用顺序表达依赖。** Specifically 后第一句回答核心机制，后一句开头写 Using these scores、Given the selected pairs 等指向上一句输出的短语。只在两个动作确有先后时用 Subsequently。17 篇摘要使用 Specifically 或 Concretely，训练目标、符号和组件密度才是这些词的位置依据。
- **收束有两种节奏。** 原稿中 15 篇引言分项列贡献，另 7 篇将贡献融入连续段落。当前新稿采用后一种，第四段写两项设计，以实验回应第一段的目标。摘要和结论之间务必有信息增量，读完正文后再讲最能代表机制的结果。

### 怎样仿写句子的信息密度

先读[同一位置的英文段例和逐句拆解](paragraphs.md)，把要借的关系用一句中文概括，例如“用同一分组下的两个参照，排除原始难度不同”。随后放下范例，只看新稿事实，把这层关系写成英文。对照的重点是原有名词怎样接住新判断、哪两个事实放在一句里更清楚。不要照搬范例用词或现成结论。

从 22 份组内 PDF 的引言至参考文献前抽取 282 个至少两句的连续英文正文块，按标点粗分约 1,346 句。句长中位数约 19 词，中间一半约 14–25 词。样本偏向首尾完整、公式较少的行文。PDF 文本块受版面影响，不能当作完整自然段统计。只用来警惕整段都像提纲或一个句子塞下整套算法，不按字数修剪。

**密度先看读者能多做出哪个判断。** 一句英文最好有一个清楚的主干，把判断成立的条件、参照或代价贴在它旁边。连续几句只是在替同一结论换形容词，即使句子很长也要删。把词数接近的两句放在一起看。

> Our approach effectively improves multimodal learning by addressing the challenging issue of modality imbalance through a more flexible training strategy.

> With the training pairs fixed, reversing their presentation order reduces fusion accuracy below the random-order baseline.

前句没说训练到底变在哪里。后句同时交代不变量、改变的决定、受影响的读数和比较基线，读者可以据此复原一次比较。后句以 12 BSS 的排序为例，只有同一批训练对、顺序可比时才成立。

| 句子的位置 | 适合压到一个主干里的信息 | 何时另写一句 |
|---|---|---|
| 一类前人方法 | 用什么信号做决定，哪项约束仍在 | 下一类改变的恰好是这一项约束 |
| 第三段首句 | 沿用上段的对象，写出何时偏离预期 | 换到图里的样本、对照和读数 |
| 解释图表 | 相同条件下谁相对谁朝哪边变 | 解释为何这次反差会改变判断，尤其是代理量到任务的那一步 |
| 方法推导 | 已知输入、计算、所得量的含义 | 上一量不能独立解决的困难，需要第二个判断 |
| 结果段 | 一对真正可比的数、比较条件和方向 | 推出哪个解释已能排除，或哪项能力仍受损 |

**压缩的逆向检查。** 把紧凑英文还原成作者原先的几条事实。控制条件、适用对象、参照、方向或先后若有变化，说明删得过头。缺少逻辑前提时允许多写一句。若三句都只在说“有提升”，留下一处有比较对象的实测结果，把篇幅让给为什么有意义。

**试改。** 下面用 14 IPRM 的计算次序演示怎样减少短句。原始提纲中每句话只有一个动作。

> We first fuse the features. We obtain a prediction. We estimate modality strengths. We compute weights. We fuse the features again. We update the model.

把估计所依赖的量和时点写在一起，下一句将条件推进到后果，最后给第二次前向一个清楚的用途。

> We estimate the relative strength of each modality by comparing its prediction with the fused prediction on the current batch. The weights derived from this comparison cannot affect the prediction used to compute them, so we repeat fusion on the same batch with the new weights. Only this second prediction contributes to the fusion loss.

每句现在分别承担“比较什么才知道强弱”“为什么同批重算”“哪次预测进入损失”。**英文压缩时优先合并共享主语和条件的动作。** 把适用范围压进介词短语，把路线边界放到 but 或 while 后，把上一句的量放进下一句主语。转折决定全文方向时可单独用一句。若一句里同时引入两个未定义的量和三重因果，沿已经定义完的量断开，仍留在同一自然段。

### 最后做一次删改

把新稿里的方法缩写暂时盖住。看读者能否说清目标领域留下的决定、本文采取的办法及其理由。借用成熟技术时，尤其检查从任务需求到技术性质的那一步。最后按[逐句审读](manuscript.md)压缩英文。删去重复评价和多余限定，保留让下一句成立的前提。
