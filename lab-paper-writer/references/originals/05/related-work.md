# 05 · PAF · Related Work

[原稿 PDF](../papers/05-PAF.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** Semi-supervised learning leverages abundant unlabeled data to enhance model performance, especially when labeled data are limited.
**1.2 · p.2** Recent advances mainly fall into two categories: consistency regularization and pseudo-labeling.
**1.3 · p.2** Early consistency-based methods [19, 26, 30, 32] enforce prediction stability under input perturbations or across teacher-student networks.
**1.4 · p.2** Later works further enhanced consistency regularization using strong augmentations [39], MixUp strategies [2, 3], and simplified pseudo-label consistency techniques [31].
**1.5 · p.2** These advancements have also been extended to related tasks such as domain adaptation [4] and similarity graph matching [50].
**1.6 · p.2** Meanwhile, pseudo-labeling methods evolved from basic self-training [21] to adaptive strategies that refine label quality, including adaptive thresholding [13, 36, 47] and confidence-weighted soft labels [6].
**1.7 · p.2** Despite remarkable closed-set progress, these methods implicitly assume all unlabeled samples belong to known classes.
**1.8 · p.2** Our work addresses this limitation by explicitly considering an open-set scenario.

## Paragraph 2

**2.1 · p.2** Open-set semi-supervised learning tackles a more realistic setting in which unlabeled data inevitably include OOD samples from unknown classes that are absent from the labeled set [1, 22, 28, 41, 42].
**2.2 · p.2** Early methods in OSSL, such as MTCF [44], propose a multi-task curriculum framework that alternately refines sample-wise OOD scores and selects likely ID unlabeled samples for training.
**2.3 · p.2** However, these methods still have clear limitations, especially in the accuracy of OOD detection.
**2.4 · p.2** To overcome these issues, recent studies have developed more advanced techniques.
**2.5 · p.2** OpenMatch [29] employs a consistency-based One-vs-All (OVA) detection framework that learns decision boundaries to dynamically classify unlabeled samples as ID or OOD.
**2.6 · p.2** IOMatch [23] fuses the predictions of a closed-set classifier and a multi-binary classifier to construct unified open-set targets, where all OOD samples are treated as a single additional class for open-set pseudo-labeling.
**2.7 · p.2** Despite these advances, current OSSL methods remain somewhat static in nature—typically relying on confidence derived from single-view predictions, failing to exploit instability signals under perturbations.
