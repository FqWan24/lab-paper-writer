# 09 · TCMax · Related Work

[原稿 PDF](../papers/09-TCMax.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** Integrating information from multimodal data is essential for comprehensively addressing and solving real-world problems (Huang et al., 2024a; Wu et al., 2025b;a;c).
**1.2 · p.2** However, training a multimodal model using a joint learning strategy is challenging because different modalities often exhibit varying data distributions, require distinct network architectures, and have different convergence rates (Wang et al., 2020).
**1.3 · p.2** Simultaneously, joint learning makes all modalities contribute to one learning objective, causing weak modalities to be suppressed after strong modalities converge, resulting in modality competition (Huang et al., 2022).
**1.4 · p.2** Several works (Peng et al., 2022; Zong et al., 2024; Wei et al., 2024; Xu et al., 2023; Li et al., 2023a; Yang et al., 2024; Jiang et al., 2025) have recently been suggested to balance modalities.
**1.5 · p.2** Representatively, OGM-GE (Peng et al., 2022) and AGM (Li et al., 2023a) propose balanced multimodal learning methods that correct the contribution imbalance of different modalities by encouraging intensive gradient updating from suboptimal modalities.
**1.6 · p.2** However, rebalance methods are not able to overcome modality laziness (Du et al., 2023) and fail to exploit unimodal features efficiently.
**1.7 · p.2** Some works (Zhang et al., 2023; Wei et al., 2024; Zhang et al., 2024; Wei & Hu, 2024) explicitly or implicitly incorporate unimodal loss into their loss functions to avoid modality laziness.
**1.8 · p.2** Specifically, MLA (Zhang et al., 2024) decomposes the conventional multimodal joint optimization scenario into an alternating unimodal learning scenario and exchanges information using a shared head for different modalities.
**1.9 · p.2** ReconBoost (Hua et al., 2024) alternates between different modalities during the learning process, mitigating the issue of synchronous optimization limitations.
**1.10 · p.2** MMPareto (Wei & Hu, 2024) balances the objectives of joint learning and unimodal learning using the Pareto method.
**1.11 · p.2** By preventing modality laziness in multimodal learning, they achieve performance slightly higher than that of unimodal learning.

## Paragraph 2

**2.1 · p.2–3** Multimodal learning (Radford et al., 2021; Wu et al., 2022; Huang et al., 2024b; Yu et al., 2025) aims to simultaneously understand and integrate information from multiple modalities (such as text, images, audio, etc.) for learning and reasoning.
**2.2 · p.3** For information theory with multimodal learning, mutual information quantifies the correlation between two variables in terms of their distribution.
**2.3 · p.3** Recent works (Belghazi et al., 2018; Hu et al., 2024; Dai et al., 2025) have leveraged neural networks to estimate mutual information, bridging the gap between deep learning and information theory.
**2.4 · p.3** In contrastive learning, the InfoNCE (Oord et al., 2018) loss serves as a lower bound estimate of mutual information, providing a solid theoretical foundation for its use.
**2.5 · p.3** As more applications (Chen et al., 2020b; Radford et al., 2021; Wu et al., 2024; Wan et al., 2024; Li et al., 2025) demonstrate the effectiveness of the InfoNCE loss, the validity of the underlying mutual information theory has been further validated.
**2.6 · p.3** For more than two variables, total correlation (Watanabe, 1960) extends mutual information and serves as a measure of the interdependence among multiple variables.
**2.7 · p.3** In (Hwang et al., 2021), the authors applied total correlation in the Multi-View Representation Learning problem and achieved promising results, demonstrating the utility of total correlation in multi-variable scenarios.
