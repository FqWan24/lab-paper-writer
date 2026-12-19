# 14 · IPRM · Abstract

[原稿 PDF](../papers/14-IPRM.pdf) · [全部论文](../README.md)

## Paragraph 1

**1 · p.1** The multimodal imbalance problem has been extensively studied to prevent the undesirable scenario where multimodal performance falls below that of unimodal models.
**2 · p.1** However, existing methods typically assess the strength of modalities and perform learning simultaneously under the imbalanced status.
**3 · p.1** This deferred strategy fails to rebalance multimodal learning instantaneously, leading to performance degeneration.
**4 · p.1** To address this, we propose a novel multimodal learning approach, termed instantaneous probe-and-rebalance multimodal learning (IPRM), which employs a two-pass forward method to first probe (but not learn) and then perform rebalanced learning under the balanced status.
**5 · p.1** Concretely, we first employ the geodesic multimodal mixup (GMM) to incorporate fusion representation and probe modality strength in the first forward phase.
**6 · p.1** Then the weights are instantaneously recalibrated based on the probed strength, facilitating balanced training via the second forward pass.
**7 · p.1** This process is applied dynamically throughout the entire training process.
**8 · p.1** Extensive experiments reveal that our proposed IPRM outperforms all baselines, achieving state-of-the-art (SOTA) performance on numerous widely used datasets.
