# 19 · AUG · Related Work

[原稿 PDF](../papers/19-AUG.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.3** The goal of multimodal learning [48, 24, 33, 39, 22] is to fuse the multimodal information from diverse sensors.
**1.2 · p.3** Compared to unimodal methods, multimodal learning can mine data information from different perspectives, thus the performance of multimodal learning should be better [30, 38, 20, 16].
**1.3 · p.3** However, due to heterogeneity of multimodal data, multimodal learning often encounters imbalance problems [42, 23] in practice, leading to performance degeneration of multimodal learning.

## Paragraph 2

**2.1 · p.3** Early pioneering works [42, 35, 12, 17] focus more on adaptively adjusting the learning procedure for different modalities.
**2.2 · p.3** Representative approaches in this category employ different learning strategies, e.g., gradient modulation [35, 28] and learning rate adjustment [50], to rebalance the learning of weak and strong modalities.
**2.3 · p.3** Other approaches including MLA [52], ReconBoost [21] and IGM [25] take a different path, focusing on enhancing the interaction between modalities to address the modality imbalance problem.
**2.4 · p.3** For example, MLA [52] designs an alternating algorithm to train different modalities iteratively.
**2.5 · p.3** During the training phase, the interaction is enhanced by transferring the learning information between different modalities.
**2.6 · p.3** ReconBoost [21] balances modality learning by leveraging gradient boosting to capture information from other modalities during interactive learning.
**2.7 · p.3** IGM [25] employs a flat gradient modification strategy to enhance the interactive multimodal learning.

## Paragraph 3

**3.1 · p.3** The aforementioned methods focus on rebalancing the learning process for weak and strong modalities while failing to explicitly facilitate the classification ability of the weak modality.
**3.2 · p.3** In this paper, we aim to address the modality imbalance issue from facilitating the classification ability of weak modality and rebalancing the classification ability of weak and strong modalities.

## Paragraph 4

**4.1 · p.3** Boosting algorithm [13, 14, 29, 8, 37] is one of the most important algorithms in ensemble learning.
**4.2 · p.3** The core idea of boosting is to integrate multiple learners to create a strong learner.
**4.3 · p.3** Adaboost [13], one of the earliest boosting algorithms, adjusts the weights of incorrectly classified data points, giving more attention to the harder-to-classify examples in each iteration.
**4.4 · p.3** Gradient boosting [14], on the other hand, builds models in a stage-wise fashion, minimizing a loss function through gradient descent.
**4.5 · p.3** It iteratively refines the overall model by fitting the negative gradient of the loss function [32] with respect to the model’s predictions.

## Paragraph 5

**5.1 · p.3** The key advantage of boosting lies in its ability to improve model accuracy without requiring complex individual models.
**5.2 · p.3** Therefore, boosting becomes the natural choice for improving the performance of weak classifiers.
