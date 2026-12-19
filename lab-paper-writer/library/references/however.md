# 组内 22 篇的 However 原句与衔接

要学习完整引言的每一句，先读[22 篇逐句指南](intro-guide.md)。本页只检查转折在整段中的职责。

可以直接打开[离线逐句练习](../assets/sentences.html)，按论文或写法挑选，先试写，再看下方对读。

## 先看一句话要完成哪件事

**核心转折最有说服力的地方，是让读者看见原本合理的做法在什么条件下漏掉了什么，进而妨碍了哪个任务目标。** 问题和不良后果常要连着写。后果指直接受影响的选择、信号或能力，不必在这句报实验数字。数字回答“有什么证据”，后果回答“为什么值得管”。

| 读到上句时读者已经相信什么 | 这句该写什么 | 下一句还欠什么 |
|---|---|---|
| 知道哪条规则，理解它为何合理 | 写出该规则依赖的条件与失效后的直接后果 | 用图或受控对照说明这种情况确实出现 |
| 已有一个可以反驳的明确预期 | 说出谁的变化偏离预期、方向如何 | 指定参照与比较条件，排除最直观的误读 |
| 只知道一种做法，尚不知道它依赖什么 | 先指出必要条件、适用范围或相同处理的两种对象 | 举例走到具体错误，再解释任务代价 |
| 还在选择研究路线 | 把这一路线的局限贴在它擅长的动作后 | 让下一类方法恰好补上该条件。不要在每处转折重复全文动机 |

## 一句还是两句

先问，读者看见前半句后，能否不加新知识就理解后果？如果能，把动作、失效条件和后果压在一句中。若需要另设参照、解释代理变量或补充中间决定，就在同一段里用下一句补齐。**能拆的是句子，不能断的是问题到后果的推理。** 如果后果仍然只有性能不佳，继续追问哪种输出变错、谁受损、哪项约束被破坏。

**示范 A · 一步就能看见后果。** 15 NISP 的预期是先筛出可靠数据再适应。下面逐项拆开 15.1 的英文原句。

| 英文片段 | 为什么用在这里 | 换到自己的论文要填什么 |
|---|---|---|
| their thresholding schemes | 从上句的检测方法缩到两者共有的判定动作 | 写清是谁做哪一步，少用笼统的 existing methods |
| rely on idealized priors | 谓语说明这一步依赖什么才成立 | 说出已核实的前提，给下文一个可检查的对象 |
| that fail under complex real-world distributions | that 修饰先验，under 限定在哪种条件失效 | 写你的适用条件，能说清分布改变在哪里就进一步具体化 |
| leading to erroneous pseudo-labeling | 直接点名出错的产物，下一句可以检查筛选表现 | 写最靠近该动作的后果。若还隔着一层机制，另写一句 |

**示范 B · 必须交代参照。** 04 ANGA 先给两组独训参照，04.2 仅说结果偏离预期，再用 whereas 明确哪组受损。若仿写时省掉上句的参照，this expectation 就没有着落。新稿把最强判断提前，例如下面两句为重写。

> However, when 70% of the text is missing, joint training reduces AUROC more for complete pairs than for reconstructed pairs. Figure 1(c) compares each group with its own performance under separate training.

第一句固定缺失条件，用 more … than … 对比降幅。第二句补出两条参照线。若换成两组绝对分数，样本难度也能解释高低。这两句仍未回答原因，不能直接把降幅归因于某个梯度分量。

**示范 C · 先说出无法保证的事。** 17 ITP 第三次转折重新检查已被筛选的权重。它从异常贡献走到已知类分数，再到把陌生输入当成已知样本。直接说“选中的参数损害检测”会跨过最重要的中间一步。具体看[逐句带练](sentences.md)第 3.1–3.5 句。

**再练一对近邻。** 21.1 先写标注成本高，下一句才说样本不足影响学习。22.1 通过 which 从句把代价带到鲁棒分类器的开发。写新稿时先判断“数据少”是否已经是给定条件。缺这一前提时，只写成本约束，下一句转向更便宜的监督来源。

## 统计口径与原稿差异

复核之前保存的 22 份原稿文本，按 Introduction 正文到下一节的范围逐句检查，剔除摘要、页眉、页脚和图注，合并跨栏和跨页断词。19 篇有 However，共 32 句。其中 3 篇未用，8 篇用了一次，9 篇用了两次，2 篇用了三次。原句中有 5 句用了 may，另有 2 句用了 can。新稿沿用作者明确的偏好，核心转折直陈已成立的判断。保留原文中的限定词、写作差异与语病只供辨析，不能把所有原句当成推荐句式。

| 标记 | 按本句主要作用归类 | 句数 | 逐句位置 |
|---|---|---:|---|
| 同 | 同句把依据、条件或做法与直接后果连起来 | 12 | 04.1、05.2、07.1、08.1、09.1、09.2、09.3、13.1、13.2、15.1、18.1、22.1 |
| 邻 | 本句报问题、反常或总领局限，邻句补具体表现、解释或代价 | 12 | 03.1、04.2、05.1、11.1、14.1、16.1、17.1、17.2、17.3、19.1、20.1、21.1 |
| 限 | 本句落在限制，接着转向解决途径或另一项限制 | 5 | 02.1、03.2、08.2、10.2、22.2 |
| 转 | 换研究前提、划分近邻或重申任务要求 | 3 | 10.1、19.2、21.2 |

这是教学归类，数字描述这批稿件。按宽口径，直接后果含误判、证据遗漏、假设失效与额外开销，因果也允许先果后因。05.1 和 18.1 是边界例。前者主要说明现实数据为何违背假设，伪标签受损由下句展开。后者直接用 rendering 把同分布假设失效写成后果。21.1、22.1 最适合比较同类题材怎样决定句界。

## 逐篇核对

编号为组内稿号加本篇引言中的出现次序，页码从所给稿件首页算起。英文按保存文本还原断行及跨页词，保留原文引文、语气和基本措辞。未用 However 的三篇各给一句功能相近的原文。每句下方的“承接”和“推进”是中文讲解，涉及原因时区分原作者的归因与图中能直接看到的变化。参见[同一编号的全文对读](close-reading.md)。

### 01 · AMSS

**未用 However · 第 2 页**

*Within this mechanism, a uniform scaling factor is applied to scale gradients for parameters within the same modality, disregarding the distinctions in importance among different parameters.*

**承接** 从全支统一调节转到同一分支内部。**推进** disregarding 直接点出统一缩放忽略参数间的重要性差异。前句先讲统一比例，这里才能把更新粒度变成问题。

### 02 · BEM

**02.1 · 限 · 第 2 页**

*However, positive label sets are not known in advance in real applications.*

**承接** 从同时提高前 k 类的设想接过正标签集合。**推进** 点明测试时还不知道哪些标签为真。下文要给没有真值的学习目标，不能跳过信息限制。

### 03 · SPCP

**03.1 · 邻 · 第 1 页**

*However, when deployed in real-world scenarios, deep models may fail by confidently yet erroneously classifying OOD data as one of the predefined training classes (Nguyen, Yosinski, and Clune 2015; Bendale and Boult 2016; Yang et al. 2021).*

**承接** 从已知任务上的成功切到真实部署。**推进** 先把错误写成自信地判为已知类。下一句才谈这种错误的风险，再引出拒识任务。

**03.2 · 限 · 第 1 页**

*However, such outlier data may not always be readily available in practice.*

**承接** 接住训练时引入的额外异常样本。**推进** such outlier data 复用上句的资源。条件一变，下一句直接转到不需要外部样本的训练约束。

### 04 · ANGA

**04.1 · 同 · 第 1 页**

*However, such modality-invariant learning methods often overlook modality-specific cues [9], resulting in suboptimal performance.*

**承接** 上句刚肯定跨模态语义一致性。**推进** overlook 的宾语点出丢掉的线索，resulting in 落到性能。仿写时尽量把泛泛的性能不足换成具体错判。

**04.2 · 邻 · 第 2 页**

*However, we observe a substantial deviation from this expectation.*

**承接** 上句给两组各自的独训参照。**推进** this expectation 只负责唤回预期。下一句用 whereas 交代谁偏离、谁接近。新稿优先把反差提前，别单抄这句。

### 05 · PAF

**05.1 · 邻 · 第 1 页**

*However, such assumptions rarely hold in practice, as real-world unlabeled datasets frequently contain samples belonging to previously unseen classes [23], termed out-of-distribution (OOD) samples [40].*

**承接** 接住有标签和无标签数据同分布的假设。**推进** as 从句解释假设为何不成立。伪标签受污染及边界受损在后面另讲。

**05.2 · 同 · 第 1–2 页**

*However, directly measuring confidence level changes alone may not fully capture subtle representation variations, as confidence is essentially a shallow reflection of deeper representation instability.*

**承接** 接住以置信度变化筛选的依据。**推进** 先写仅查置信度会漏掉的表征变化，as 再讲依据。下一句把遗漏落实为单向蕴含，才有换读数的理由。

### 06 · LFM

**未用 However · 第 2 页**

*Although the aforementioned approaches can boost performance in MML, these solutions are based on the phenomenon of inconsistent learning speed itself and do not study the underlying causes of modality imbalance.*

**承接** 先承认改善，再追问原因。**推进** Although 让前人的收益继续成立。主句指出处理学习速度仍未解释它为何不同，再转向类别监督。

### 07 · AOE

**07.1 · 同 · 第 1 页**

*However, this assumption often fails in real-world settings, where models are exposed to out-of-distribution (OOD) samples and suffer significant performance degradation, particularly in safety-critical applications [1–4].*

**承接** 从训练测试同分布的假设转向部署。**推进** where 引出陌生输入与性能下降。下一句把风险落到拒识目标，尚未进入均匀标签的核心矛盾。

### 08 · ADTE

**08.1 · 同 · 第 2 页**

*However, VLMs (e.g., CLIP), as discussed in research (Allingham et al., 2023; Parashar et al., 2024; Zhu et al., 2023; 2024; Wu et al., 2025a; Ke et al., 2025), are pretrained on imbalanced web-scale datasets, inevitably possessing inherent prediction bias.*

**承接** 低熵视图选择要依赖预测分数。**推进** 数据分布不均与模型预测偏向写在同句。下一句再分开读不同类的置信度。因果力度是作者原说法，仿写须另查证据。

**08.2 · 限 · 第 2 页**

*However, there are two major difficulties in applying TE in TTA practice: (i) manually tuning the optimal value of q in standard TE is impractical for various test distributions; and (ii) the optimal parameter ˆq for each category may also differ, since each category is affected by bias differently, as discussed earlier.*

**承接** 前文已经说明调节熵指数有价值。**推进** 列出换分布时要调参、同分布内类间也有差异两项限制，下一句给按类自适应的办法。

### 09 · TCMax

**09.1 · 同 · 第 1 页**

*However, recent studies (Wang et al., 2020; Huang et al., 2022; Peng et al., 2022) uncover an intriguing phenomenon in multimodal classification: the best-performing unimodal network surpasses the joint learning network, which can be attributed to the differences in convergence and generalization rates among modalities.*

**承接** 融合原本应当优于单支。**推进** 先亮出单支反胜联合的结果，which 从句再给作者归因。观察与归因的证据强度不同，顺序也可从结果回到原因。

**09.2 · 同 · 第 1 页**

*However, modality competition (Huang et al., 2022) points out that despite joint learning allowing for modality interaction, it easily causes the model to saturate dominant modalities prematurely, neglecting unimodal features that are difficult to learn but conducive to generalization.*

**承接** 接住联合学习允许交互的优势。**推进** despite 保住前句的优点，主句写强支提前饱和，neglecting 再说哪些有益特征被忽略。后文才有单支监督的位置。

**09.3 · 同 · 第 2 页**

*However, directly integrating joint learning loss, unimodal loss, and alignment loss (i.e., contrastive learning loss) with inherently conflicting optimization objectives requires introducing extra hyperparameters, additional structures, and algorithmic procedures to balance their contributions during training.*

**承接** 直接把三种学习目标加在一起看似顺理成章。**推进** 把朴素组合放在主语，requires 后写为了协调冲突要增加的参数、结构和过程。接下来才有统一目标的价值。

### 10 · PSKD

**10.1 · 转 · 第 1 页**

*However, having a well-trained model with a solid basis for OOD detection is an essential prerequisite.*

**承接** 前文讨论如何打分。**推进** 写出能用好分数的前提，下一句就有理由从推理走到训练。它负责换研究位置。

**10.2 · 限 · 第 2 页**

*However, determining the extent of model backtracking is labor-intensive and needs to be empirically found by the users.*

**承接** 接住回退到早期模型这一已有补救。**推进** 本句说回退幅度要人手找。下一句用 More importantly 另提遗忘样本的代价，后者并非调参费力导致。

### 11 · GR-LoRA

**11.1 · 邻 · 第 1 页**

*However, existing PTM-based CIL methods still grapple with distinct limitations.*

**承接** 先肯定预训练表示和轻量更新。**推进** 这里只是总领。下文分述模块误选、原型估计与投影各自留下的困难。脱离后句，这句话没有可迁移的具体观点。

### 12 · BSS

**未用 However · 第 1–2 页**

*Although these optimization- and architecture-based methods have shown promising results, they generally overlook an important aspect: MML can be highly sensitive to the sequence in which training samples are presented at different stages.*

**承接** 把既有方法按共同遗漏归为一类。**推进** 让步从句写优化和结构两条路，主句把遗漏落在训练对出现的顺序上。下一步用反排实验查证方向。

### 13 · IGM

**13.1 · 同 · 第 1 页**

*However, as the information among the different modalities is imbalanced, multimodal learning, which usually tries to optimize a uniform objective, falls into the trap of focusing on learning the dominant modality while ignoring the non-dominant modality [Wang et al., 2020; Peng et al., 2022].*

**承接** 多路融合本应利用互补信息。**推进** as 写信息不均的前提，主句写统一优化偏向强支，while 写被忽略的弱支。后文再把弱支学不到接回总体表现。

**13.2 · 同 · 第 2 页**

*However, [Zhao et al., 2023] finds that the orthogonal projection strategy used to transfer gradient information to promote learning leads to poor plasticity problem.*

**承接** 交替学习借投影传递信息。**推进** 把操作与可塑性受限直接相连。下一句才解释反复投影如何收窄可行方向。

### 14 · IPRM

**14.1 · 邻 · 第 1 页**

*However, recent studies have revealed that multimodal models sometimes underperform compared to unimodal models in specific scenarios [Wang et al., 2020].*

**承接** 联合模型应优于单模态。**推进** 先给多模态有时输给单模态的反常事实，后面解释不同模态的差异。此处只立领域问题，后面才转到干预时机。

### 15 · NISP

**15.1 · 同 · 第 1 页**

*However, their thresholding schemes rely on idealized priors (e.g., balanced bimodality) that fail under complex real-world distributions, leading to erroneous pseudo-labeling.*

**承接** 已有方案依赖阈值决定谁参与适应。**推进** 先写阈值依赖的先验，that 限定先验何时失效，leading to 点名伪标签出错。下一句用图核对，后文才追问错标会怎样影响更新。

### 16 · IntS²

**16.1 · 邻 · 第 2 页**

*However, the observed decline indicates that shared knowledge increasingly dominates the joint space, while task-specific knowledge is progressively lost.*

**承接** 上句刚给出共享与特有关系都应保留的预期。**推进** 本句解释图中下降，while 并列两类知识的不同命运。下一句才把失衡推到稳定性与可塑性，图本身只测相关能量。

### 17 · ITP

**17.1 · 邻 · 第 1 页**

*However, when deployed in open-world environments, DNNs may fail by producing confident yet erroneous predictions for OOD data.*

**承接** 从封闭评测走到开放环境。**推进** 先交代陌生样本上的自信误判。后一句用风险说明为什么值得检测。

**17.2 · 邻 · 第 1 页**

*However, these methods overlook the fact that DNNs are typically over-parameterized to fit complex data distributions.*

**承接** 前文刚介绍从模型取分数。**推进** 本句指出打分遗漏了过参数化的影响。下句才把冗余参数、噪声与检测不稳串起来，引出剪枝。

**17.3 · 邻 · 第 2 页**

*However, as illustrated in Figure 1, our empirical findings reveal that these selected important parameters are not always beneficial for OOD detection.*

**承接** 刚刚通过筛选的重要参数重新成为主语。**推进** 先推翻入选必然有益的预期。下文依次写异常贡献、已知类高分和误接收。三个环节共同解释逐样本检查的必要性。

### 18 · MDCEE

**18.1 · 同 · 第 1 页**

*However, real-world settings are often open-world, rendering the standard SSL assumption of identical training and test distributions invalid.*

**承接** 半监督学习原有的分布假设。**推进** 开放环境使同分布假设失效。这里的后果止于假设，不等同于已经报告精度下降。下一句再解释未见类从哪里来。

### 19 · AUG

**19.1 · 邻 · 第 1 页**

*However, contrary to expectations, multimodal learning has been surprisingly shown to underperform compared to unimodal ones in certain scenarios [42, 35, 46].*

**承接** 多路信息本应提升判别。**推进** 先写融合反输单支，再把原因追到失衡和分类能力差异。图里的冻结实验进一步定位弱分类器。

**19.2 · 转 · 第 2 页**

*However, unlike our approach, ReconBoost uses gradient boosting to iteratively learn complementary information across modalities.*

**承接** 上一句承认两项工作都使用 boosting。**推进** unlike 引出增强对象的差别。这里是在划清与近邻的边界，无需指责对方有缺陷。

### 20 · 图文检索

**20.1 · 邻 · 第 1 页**

*However, experiments suggest that the effectiveness of aligned modal instances is inferior to the data augmentation technique in single-modal contrastive learning.*

**承接** 前句说把配对模态用作正锚点。**推进** 本句给跨模态配对与单模态数据增强的效果对照。下一句才解释噪声与模态信息不足，随后追踪邻域结构。

### 21 · TAI++

**21.1 · 邻 · 第 1 页**

*However, constructing adequate labeled visual data is costly.*

**承接** 已有提示学习需要标注图像。**推进** 只说获得足量标注图像很贵。下句写训练数据不足如何影响识别，再转向文本监督。与 22 的第一句对照读。

**21.2 · 转 · 第 2 页**

*However, for multi-label image classification, learning a wide range of discriminative visual-level information for each category is essential and indispensable due to the heterogeneity between images and texts.*

**承接** 从生成文本的低成本走向图像测试。**推进** 句子重申每一类还要覆盖视觉差异。下一句拿同类物体的外形举例。这里说的是必须满足的要求。

### 22 · TaAM-CPT

**22.1 · 同 · 第 1 页**

*However, sufficient modality-specific labeled data necessitates considerable manual effort, which, in the face of labeled data limits, can impede the development of robust object classification networks.*

**承接** 逐模态用标注数据调提示。**推进** 主句写人工代价，which 从句说明标注有限时鲁棒分类器的学习受限。下文把条件推到完全没有标签。

**22.2 · 限 · 第 1–2 页**

*However, these strategies require the design of sophisticated text prompts, visual prompts, or adapter frameworks, as well as the deployment of a text encoder to encode the prompts.*

**承接** 上句说生成文本已能替代人工文本。**推进** 列明仍要设计提示、适配器和编码过程。下一句另指出每加一种模态还要独立训练，随后收束为扩展要求。
