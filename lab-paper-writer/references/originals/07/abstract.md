# 07 · AOE · Abstract

[原稿 PDF](../papers/07-AOE.pdf) · [全部论文](../README.md)

## Paragraph 1

**1 · p.1** Out-of-distribution (OOD) detection is essential for deploying machine learning models in open-world and safety-critical scenarios, where test inputs may deviate from the training distribution and overconfident predictions on unknown samples can lead to unreliable decisions.
**2 · p.1** Outlier Exposure (OE) has emerged as a promising OOD detection paradigm by introducing auxiliary outliers during training to enlarge the margin between in-distribution (ID) and OOD samples.
**3 · p.1** Existing OE-based methods typically enlarge this margin by employing uniform labels to maximize the entropy of OOD samples over ID categories.
**4 · p.1** However, we theoretically show that uniform labels inevitably disregard the relations between OOD samples and ID categories, termed the over-softening effect, leading to a suboptimal margin bound.
**5 · p.1** Our theoretical analysis further reveals that explicitly exploiting such relations can instead yield improved OOD detection performance.
**6 · p.1** Motivated by this insight, we propose Adaptive Confidence OE (AOE), a simple yet effective method that leverages temperature scaling to recalibrate outlier labels.
**7 · p.1** Specifically, AOE generates adaptive soft targets from temperature-scaled model predictions for OOD samples, where the learnable temperature smooths the prediction distribution without fully erasing class-wise relational information.
**8 · p.1** By supervising OOD samples with these adaptive soft targets, AOE preserves the semantic proximity between OOD samples and ID categories while encouraging the softened targets to approach a high-entropy distribution, thereby suppressing overconfident OOD predictions and enlarging the separation margin.
**9 · p.1** Extensive experiments across diverse benchmarks demonstrate the effectiveness of AOE.
**10 · p.1** Compared with OE, AOE consistently lowers FPR95 by 2.40% and 2.51% on CIFAR-10, 0.64% and 9.11% on CIFAR-100, and 2.02% and 2.10% on ImageNet-200 under near-OOD and far-OOD settings, respectively.
