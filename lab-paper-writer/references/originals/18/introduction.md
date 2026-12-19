# 18 · MDCEE · Introduction

[原稿 PDF](../papers/18-MDCEE.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** Semi-supervised learning (SSL) [10] is a prominent learning paradigm, as it effectively exploits both labeled and unlabeled data.
**1.2 · p.1** However, real-world settings are often open-world, rendering the standard SSL assumption of identical training and test distributions invalid.
**1.3 · p.1** This indicates that unlabeled data in real-world scenarios frequently include a substantial number of previously unseen classes.
**1.4 · p.1** This problem setting, termed open-set semi-supervised learning (OSSL) [35, 36, 25, 17, 1], has gained increasing research interest in recent years.

## Paragraph 2

**2.1 · p.1** To address the challenges of OSSL, extensive efforts have been made in the literature.
**2.2 · p.1** Early approaches [2, 21, 30] rely on traditional deep learning models, which provide limited semantic priors and are therefore less reliable under open-set noise.
**2.3 · p.1** Recent advances in foundation models have brought new perspectives to OSSL.
**2.4 · p.1** Large-model-based approaches [17] enhance the ability to distinguish between in-distribution (ID) and out-of-distribution (OOD) samples by exploiting the rich semantic representations of foundation models such as CLIP [24].
**2.5 · p.1** Consequently, they have demonstrated strong effectiveness in OSSL applications.

## Paragraph 3

**3.1 · p.1** Despite achieving strong performance, existing approaches [17] usually rely on coarse-grained class-level text representations, limiting their ability to capture fine-grained semantic differences.
**3.2 · p.1** This issue becomes especially critical in open-world settings, as some OOD categories exhibit only fine-grained differences from ID categories.
**3.3 · p.1** For example, distinguishing between a Corgi, a Husky, and a German Shepherd cannot be reliably achieved using class-level semantics alone.
**3.4 · p.1–2** By incorporating fine-grained attributes such as a Corgi’s short legs and golden fur, the discrimination task becomes substantially easier, as illustrated in Figure 1.
**3.5 · p.2** This raises a natural question of how to obtain fine-grained and distinctive representations.
**3.6 · p.2** Such subtle characteristics are inherently encoded in visual images.
**3.7 · p.2** Accordingly, a natural solution is to extract fine-grained visual features and leverage them to enhance text-side representation learning, thereby injecting sufficiently discriminative information into textual representations.

## Paragraph 4

**4.1 · p.2** Motivated by this insight, in this paper, we introduce a memory-driven contrastive embedding enhancement method that injects fine-grained visual contrastive cues into class-level text representations.
**4.2 · p.2** First, to preserve fine-grained visual information, we design a class-level memory bank.
**4.3 · p.2** Each memory vector is updated by incorporating patch-level visual features that are most relevant to the corresponding text cues.
**4.4 · p.2** As a result, each memory vector aggregates the most discriminative visual cues of its associated class.
**4.5 · p.2** Then, leveraging the fine-grained visual memory bank, we enhance in-class textual embeddings by incorporating discriminative visual cues, thereby enriching class semantics and improving the model’s ability to distinguish subtle differences.
**4.6 · p.2** Meanwhile, we combine dissimilar visual cues from the memory bank with base textual embeddings to construct a poisoned out-of-class text feature, further strengthening discriminative capability.
**4.7 · p.2** By constructing these two contrastive text features, we inject rich and fine-grained visual information into textual embeddings, which improves the model’s ability to distinguish between in-distribution and out-of-distribution samples during training.
**4.8 · p.2** Consequently, the proposed approach significantly improves discriminative performance in OSSL settings.
**4.9 · p.2** Our main contributions are listed as follows:

## Paragraph 5

**5.1 · p.2** A novel fine-grained visual memory bank is designed, which captures discriminative visual cues that are closely associated with class-level semantics.

## Paragraph 6

**6.1 · p.2** A cross-modal contrastive learning mechanism that supports both in-class and out-of-class learning is proposed.
**6.2 · p.2** By leveraging a fine-grained visual memory bank, rich visual cues are injected into textual embeddings, thereby improving the model’s ability to distinguish between ID and OOD classes.

## Paragraph 7

**7.1 · p.2** Extensive experiments reveal that our proposed method achieves the best performance on various benchmarks compared with SOTA baselines.
