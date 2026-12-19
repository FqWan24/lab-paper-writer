# 研究定位与第二段

以下条目用于定位文献，不能代替核读，也不预设先后顺序。需要讨论新颖性或正式引用时，按用户允许的范围回到原作，特别检查同会后续工作、术语不同的同类方案、最直接的反例和跨领域借用。不能检索时区分用户已给的事实与待核对的线索。只做语言修改时不额外发起检索。

## 先找最近的决定

- 从领域目标倒推出一个能检验的选择。为每类工作记录它可见的输入、依据哪个量、何时行动、已经解决了什么、哪种情形仍处理相同。先找最像本文的做法，再检索已经处理过所提缺口的做法。用原文方法和实验条件核对，保留能定位到原作的出处。
- 只有后一类真正解决了前一类的边界时，才沿边界引出下一类。变化只是数据条件或研究方向时，用并列关系，把共同依赖写在末句。前人已观察到的现象即使反直觉，也要往前放，追到本文才改变的决定。重新读最近邻，检验自己归纳的局限会不会把它说错。
- 至少用一种低成本替代解释冲击所选判断。对照需要改变一个决定，能让读者看清为何要在这里、此时、对此对象做处理。先判断已有证据能否回答。拟议实验分清可控项、参照、测量、反例和会收回的主张。

## 按任务选入口

**分布外检测**　先定目标是已知类识别、未知拒识，还是要兼顾两者。区分部署时读取已有证据、训练时塑造证据、可用外部样本时怎样给监督。只有后处理可用时，深入评分所依赖的量、筛选粒度和校准参照。若继续训练可行，检查提高一侧能力会不会抹去另一侧能力。

[MSP](https://arxiv.org/abs/1610.02136) · [Energy](https://arxiv.org/abs/2010.03759) · [DICE](https://arxiv.org/abs/2111.09805) · [LogitNorm](https://arxiv.org/abs/2205.09310) · [UM](https://proceedings.mlr.press/v202/zhu23g/zhu23g.pdf) · [Outlier Exposure](https://arxiv.org/abs/1812.04606)

**开放集半监督**　先分未标注输入能否赋已知类标签、能否用于其他目标。分别查判别依据、分到哪一组、接下来提供什么信号。不同指标须说明正类与分母。

[OpenMatch](https://arxiv.org/abs/2105.14148) · [SeFOSS](https://arxiv.org/abs/2301.10127) · [CoVer](https://arxiv.org/abs/2410.18472) · [CFSG-CLIP](https://openaccess.thecvf.com/content/CVPR2025/papers/Li_CLIP-driven_Coarse-to-fine_Semantic_Guidance_for_Fine-grained_Open-set_Semi-supervised_Learning_CVPR_2025_paper.pdf)

**类增量与持续学习**　沿旧知识存在哪里、后续如何写入、测试时如何取出组织。核实新旧任务是否共享候选、部署时是否知道任务编号。保留样本、选择提示或分支、限制更新方向能解决不同约束。转向共享约束时说明为什么统一预测需要它，再问约束累积的代价。

[iCaRL](https://arxiv.org/abs/1611.07725) · [L2P](https://arxiv.org/abs/2112.08654) · [EASE](https://arxiv.org/abs/2403.12030) · [InfLoRA](https://arxiv.org/abs/2404.00228) · [MG-CLIP](https://arxiv.org/abs/2507.09118) · [CCA-CL](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_Subspace_Alignment_for_CLIP-based_Continual_Learning_via_Canonical_Correlation_Analysis_CVPR_2026_paper.pdf)

**多模态分类**　开头以联合判别怎样利用互补信息定目标。判清问题发生在样本进入批次前、前向融合时、反向更新时还是单路能力上。分差、交互和任务表现分开查。缺失输入时按替代内容来源、如何共同学习、谁承担代价推进。

[Gradient Blending](https://arxiv.org/abs/1905.12681) · [Modality Competition](https://arxiv.org/abs/2203.12221) · [OGM-GE](https://arxiv.org/abs/2203.15332) · [MLA](https://arxiv.org/abs/2311.10707) · [ReconBoost](https://arxiv.org/abs/2405.09321) · [RAGPT](https://arxiv.org/abs/2501.01120)

**跨模态检索与迁移**　先说清查询、候选和排序方向，再区分单对相似与整批邻域。迁移任务要列清训练与推断各自能用哪些模态、哪些监督被替代、哪些结构仍需复用或重训。

[CLIP](https://arxiv.org/abs/2103.00020) · [ALBEF](https://arxiv.org/abs/2107.07651) · [TaI-DPT](https://arxiv.org/abs/2211.12739) · [TaI-Adapter](https://arxiv.org/abs/2312.04160) · [CLAP](https://arxiv.org/pdf/2206.04769)

**测试时适应**　以可见信息与允许修改的对象分类，分清单个输入、批量与持续流。按筛选、更新与预测的实际顺序定位错误。检查是否能在信息到达前改动某个输出，以及一次错误会不会被后续更新放大。

[Tent](https://arxiv.org/abs/2006.10726) · [TPT](https://arxiv.org/abs/2209.07511) · [ZERO](https://arxiv.org/abs/2405.18330) · [AdaND](https://arxiv.org/abs/2502.14604)

**其他领域**　从报告提取输入约束、行动时点和真正的成功标准，用相同三项查直接前作。若借鉴其他领域方法，分别找到技术最初解决的问题、目标领域最接近的处理与新任务里首次可区分的两种情况。不要套用上面的研究对象或既有发展路线。
