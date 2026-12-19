# 05 · PAF · Abstract

[原稿 PDF](../papers/05-PAF.pdf) · [全部论文](../README.md)

## Paragraph 1

**1 · p.1** Open-set semi-supervised learning (OSSL) has achieved notable progress in exploiting unlabeled data, yet most existing methods overlook the distinct sensitivities of in-distribution (ID) and out-of-distribution (OOD) samples to semantic-preserving perturbations, resulting in suboptimal model performance.
**2 · p.1** To address this limitation, we propose Perturbation-Aware Filtering (PAF), which leverages the behavioral difference between ID and OOD samples under perturbations and extends it into a representation-level signal for reliable OOD filtering.
**3 · p.1** Specifically, PAF identifies OOD samples by measuring the representation instability under semantic-preserving perturbations.
**4 · p.1** We then integrate PAF into a carefully designed two-stage training framework, allowing the model to exploit abundant unlabeled data in the first stage and gradually adapt to the open-set setting with limited labels in the second stage.
**5 · p.1** Extensive experimental results on widely-used OSSL benchmarks demonstrate that our proposed PAF approach achieves superior performance compared to state-of-the-art (SOTA) OSSL methods.
