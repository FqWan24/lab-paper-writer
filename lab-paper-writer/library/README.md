# 组内论文精读 · 22 篇

[改稿手册 · 36 个常见问题](references/editing.md) · [返回 Skill](../SKILL.md) · [完整写作指南](guide.md) · [按写作困难选文](references/close-reading.md) · [论文目录与版本说明](papers/README.md) · [材料使用说明](NOTICE.md)

**在 GitHub 直接阅读**　点论文名打开 PDF，点同一行的章节读逐句讲义。各篇的句位编号与离线阅读器一致。关键论断与公式以论文原页为准。

**在电脑里对读和练习**　[下载完整 Skill](https://github.com/FqWan24/lab-paper-writer/releases/latest/download/lab-paper-writer.zip)，先解压，在浏览器打开 `lab-paper-writer/library/index.html`。可搜索标题和判断、按领域筛选、切换论文、对照原图、练习删句与续写。从顶部的“改稿手册”可按症状查找英文对照并复制提问。GitHub 的 HTML 文件页只显示源码。离线页面在本机运行，练习记录请在关闭前导出。

## 先根据问题选两篇

- 早一点干预究竟改变了什么？对读 [BSS 的样本先后](references/introductions/12.md)和 [IPRM 的同批校正](references/introductions/14.md)，写一句只有各自方法才会需要的理由。
- 怎样把一个现象再追深一层？看 [PSKD 从训练历史找依据](references/abstracts/10.md)和 [LFM 从收敛快慢追到标签拟合](references/introductions/06.md)。
- 怎么让前一步的结果成为下一步的依据？读 [GR-LoRA](references/methods/11.md)和 [IntS²](references/methods/16.md)，各选一个样本从输入走到最终预测。
- 什么证据能避免只报涨点？比较 [TCMax 的联合表现](references/experiments/09.md)和[图文检索中的两类排名](references/experiments/20.md)。

## 按论文查章节

每个编号对应一个版本。讲义包含原文、句首摘录、写作分析与教学改写。改写和新增示范不属于论文原句。

### 多模态学习

| 编号 · 简称 | 论文 PDF 与阅读问题 | 逐句讲义 |
|---|---|---|
| **01 · AMSS** | [Learning to Rebalance Multi-Modal Optimization by Adaptively Masking Subnetworks](papers/01-AMSS.pdf)<br>同样调梯度，整支乘一个系数抹去了什么参数差异？ | [摘要](references/abstracts/01.md) · [引言](references/introductions/01.md) · [相关工作](references/related/01.md) · [方法](references/methods/01.md) · [实验](references/experiments/01.md) |
| **04 · ANGA** | [Anchor-Guided Gradient Alignment for Incomplete Multimodal Learning](papers/04-ANGA.pdf)<br>缺失率高时，重建样本与完整样本哪一组离自身上界更远？ | [摘要](references/abstracts/04.md) · [引言](references/introductions/04.md) · [相关工作](references/related/04.md) · [方法](references/methods/04.md) · [实验](references/experiments/04.md) |
| **06 · LFM** | [Facilitating Multimodal Classification via Dynamically Learning Modality Gap](papers/06-LFM.pdf)<br>拟合类别标签这一共同动作怎样影响模态差距？ | [摘要](references/abstracts/06.md) · [引言](references/introductions/06.md) · [相关工作](references/related/06.md) · [方法](references/methods/06.md) · [实验](references/experiments/06.md) |
| **09 · TCMax** | [Multimodal Classification via Total Correlation Maximization](papers/09-TCMax.pdf)<br>模态间对齐值得补，为什么不能直接再加一项损失？ | [摘要](references/abstracts/09.md) · [引言](references/introductions/09.md) · [相关工作](references/related/09.md) · [方法](references/methods/09.md) · [实验](references/experiments/09.md) |
| **12 · BSS** | [Balance-Aware Sequence Sampling Makes Multi-Modal Learning Better](papers/12-BSS.pdf)<br>同一批样本改变出现顺序，早期训练会有什么差别？ | [摘要](references/abstracts/12.md) · [引言](references/introductions/12.md) · [相关工作](references/related/12.md) · [方法](references/methods/12.md) · [实验](references/experiments/12.md) |
| **13 · IGM** | [Interactive Multimodal Learning via Flat Gradient Modification](papers/13-IGM.pdf)<br>保留旧模态信息的投影在哪些方向上阻碍新模态学习？ | [摘要](references/abstracts/13.md) · [引言](references/introductions/13.md) · [相关工作](references/related/13.md) · [方法](references/methods/13.md) · [实验](references/experiments/13.md) |
| **14 · IPRM** | [Towards Equilibrium: An Instantaneous Probe-and-Rebalance Multimodal Learning Approach](papers/14-IPRM.pdf)<br>已经用失衡的融合结果学习后再纠偏，哪里已经来不及？ | [摘要](references/abstracts/14.md) · [引言](references/introductions/14.md) · [相关工作](references/related/14.md) · [方法](references/methods/14.md) · [实验](references/experiments/14.md) |
| **19 · AUG** | [Rethinking Multimodal Learning from the Perspective of Mitigating Classification Ability Disproportion](papers/19-AUG.pdf)<br>训练进度调平之后，弱侧分类能力真的跟上了吗？ | [摘要](references/abstracts/19.md) · [引言](references/introductions/19.md) · [相关工作](references/related/19.md) · [方法](references/methods/19.md) · [实验](references/experiments/19.md) |
| **20 · 图文检索** | [Rebalanced Vision-Language Retrieval Considering Structure-Aware Distillation](papers/20-Vision-Language-Retrieval.pdf)<br>跨模态配对更近时，单模态内部的近邻结构还在吗？ | [摘要](references/abstracts/20.md) · [引言](references/introductions/20.md) · [相关工作](references/related/20.md) · [方法](references/methods/20.md) · [实验](references/experiments/20.md) |

### 测试时适应与迁移

| 编号 · 简称 | 论文 PDF 与阅读问题 | 逐句讲义 |
|---|---|---|
| **02 · BEM** | [Multi-Label Test-Time Adaptation with Bound Entropy Minimization](papers/02-BEM.pdf)<br>一张图有多个正类时，抬高最高分帮助了谁？ | [摘要](references/abstracts/02.md) · [引言](references/introductions/02.md) · [相关工作](references/related/02.md) · [方法](references/methods/02.md) · [实验](references/experiments/02.md) |
| **08 · ADTE** | [Adaptive Debiasing Tsallis Entropy for Test-Time Adaptation](papers/08-ADTE.pdf)<br>预测偏差怎样进入不确定性计算，进而改变视图选择？ | [摘要](references/abstracts/08.md) · [引言](references/introductions/08.md) · [相关工作](references/related/08.md) · [方法](references/methods/08.md) · [实验](references/experiments/08.md) |
| **15 · NISP** | [Open-Set Test-Time Adaptation in VLMs via Noise-Immune Self-Purification](papers/15-NISP.pdf)<br>开放输入中的一次误筛怎样演变成后期性能下滑？ | [摘要](references/abstracts/15.md) · [引言](references/introductions/15.md) · [相关工作](references/related/15.md) · [方法](references/methods/15.md) · [实验](references/experiments/15.md) |
| **21 · TAI++** | [TAI++: Text as Image for Multi-Label Image Classification by Co-Learning Transferable Prompt](papers/21-TAI-plus-plus.pdf)<br>文本数量够了，同一类图像的形状和属性变化从哪里来？ | [摘要](references/abstracts/21.md) · [引言](references/introductions/21.md) · [相关工作](references/related/21.md) · [方法](references/methods/21.md) · [实验](references/experiments/21.md) |
| **22 · TaAM-CPT** | [Text as Any-Modality for Zero-Shot Classification by Consistent Prompt Tuning](papers/22-TaAM-CPT.pdf)<br>省掉模态标注后，新增一种模态还要重新训练几套模型？ | [摘要](references/abstracts/22.md) · [引言](references/introductions/22.md) · [相关工作](references/related/22.md) · [方法](references/methods/22.md) · [实验](references/experiments/22.md) |

### 分布外检测与开放集

| 编号 · 简称 | 论文 PDF 与阅读问题 | 逐句讲义 |
|---|---|---|
| **03 · SPCP** | [Shaping Parameter Contribution Patterns for Out-of-Distribution Detection](papers/03-SPCP.pdf)<br>少数参数主导预测，异常输入触发它们会怎样？ | [摘要](references/abstracts/03.md) · [引言](references/introductions/03.md) · [相关工作](references/related/03.md) · [方法](references/methods/03.md) · [实验](references/experiments/03.md) |
| **05 · PAF** | [PAF: Perturbation-Aware Filtering for Open-Set Semi-Supervised Learning](papers/05-PAF.pdf)<br>置信度变化很小，能否据此断定内部表征也稳定？ | [摘要](references/abstracts/05.md) · [引言](references/introductions/05.md) · [相关工作](references/related/05.md) · [方法](references/methods/05.md) · [实验](references/experiments/05.md) |
| **07 · AOE** | [AOE: Exhaustive Out-of-Distribution Detection via Recalibrating Outlier Labels](papers/07-AOE.pdf)<br>用统一目标处理异常样本后，语义相近和相远者的位置还合理吗？ | [摘要](references/abstracts/07.md) · [引言](references/introductions/07.md) · [相关工作](references/related/07.md) · [方法](references/methods/07.md) · [实验](references/experiments/07.md) |
| **10 · PSKD** | [Strengthen Out-of-Distribution Detection Capability with Progressive Self-Knowledge Distillation](papers/10-PSKD.pdf)<br>提前回退能恢复什么，同时又让模型忘掉什么？ | [摘要](references/abstracts/10.md) · [引言](references/introductions/10.md) · [相关工作](references/related/10.md) · [方法](references/methods/10.md) · [实验](references/experiments/10.md) |
| **17 · ITP** | [ITP: Instance-Aware Test Pruning for Out-of-Distribution Detection](papers/17-ITP.pdf)<br>通过总体筛选的同一参数，面对当前输入仍然可信吗？ | [摘要](references/abstracts/17.md) · [引言](references/introductions/17.md) · [相关工作](references/related/17.md) · [方法](references/methods/17.md) · [实验](references/experiments/17.md) |
| **18 · MDCEE** | [Memory-Driven Contrastive Embedding Enhancement for Fine-Grained Open-Set Semi-Supervised Learning](papers/18-MDCEE.pdf)<br>类别级语义很丰富，为什么相近类别仍难区分？ | [摘要](references/abstracts/18.md) · [引言](references/introductions/18.md) · [相关工作](references/related/18.md) · [方法](references/methods/18.md) · [实验](references/experiments/18.md) |

### 类增量学习

| 编号 · 简称 | 论文 PDF 与阅读问题 | 逐句讲义 |
|---|---|---|
| **11 · GR-LoRA** | [GR-LoRA: Gradient-Recycling Low-Rank Adaptation for Class-Incremental Learning](papers/11-GR-LoRA.pdf)<br>投影一次丢掉的方向怎样变成长期可塑性损失？ | [摘要](references/abstracts/11.md) · [引言](references/introductions/11.md) · [相关工作](references/related/11.md) · [方法](references/methods/11.md) · [实验](references/experiments/11.md) |
| **16 · IntS²** | [Integrating Task-Specific and Shared Cross-Modal Knowledge for CLIP-based Class-Incremental Learning](papers/16-IntS2.pdf)<br>共享统计更稳定时，单个任务特有的知识还剩多少？ | [摘要](references/abstracts/16.md) · [引言](references/introductions/16.md) · [相关工作](references/related/16.md) · [方法](references/methods/16.md) · [实验](references/experiments/16.md) |

## 按章节学写作

[摘要的取舍](references/abstract-guide.md) · [引言四段的衔接](references/intro-guide.md) · [相关工作的分类](references/related-guide.md) · [方法的符号与依赖](references/method-guide.md) · [实验的证据与解释](references/experiment-guide.md)

离线入口有[精读室](index.html)、[转折句与逐句练习](assets/sentences.html)和[故事线练习](assets/story-practice.html)。盲测时请先隔离目标论文和相关讲义，等独立构思完成再打开。
