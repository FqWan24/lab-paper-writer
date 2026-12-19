# 20 · Vision–Language Retrieval · Abstract

[原稿 PDF](../papers/20-Vision-Language-Retrieval.pdf) · [全部论文](../README.md)

## Paragraph 1

**1 · p.1** Vision-language retrieval aims to search for similar instances in one modality based on queries from another modality.
**2 · p.1** The primary objective is to learn cross-modal matching representations in a latent common space.
**3 · p.1** Actually, the assumption underlying cross-modal matching is modal balance, where each modality contains sufficient information to represent the others.
**4 · p.1** However, noise interference and modality insufficiency often lead to modal imbalance, making it a common phenomenon in practice.
**5 · p.1** The impact of imbalance on retrieval performance remains an open question.
**6 · p.1** In this paper, we first demonstrate that ultimate cross-modal matching is generally sub-optimal for cross-modal retrieval when imbalanced modalities exist.
**7 · p.1** The structure of instances in the common space is inherently influenced when facing imbalanced modalities, posing a challenge to cross-modal similarity measurement.
**8 · p.1** To address this issue, we emphasize the importance of meaningful structure-preserved matching.
**9 · p.1** Accordingly, we propose a simple yet effective method to rebalance cross-modal matching by learning structure-preserved matching representations.
**10 · p.1** Specifically, we design a novel multi-granularity cross-modal matching that incorporates structure-aware distillation alongside the cross-modal matching loss.
**11 · p.1** While the cross-modal matching loss constraints instance-level matching, the structure-aware distillation further regularizes the geometric consistency between learned matching representations and intra-modal representations through the developed relational matching.
**12 · p.1** Extensive experiments on different datasets affirm the superior cross-modal retrieval performance of our approach, simultaneously enhancing single-modal retrieval capabilities compared to the baseline models.
