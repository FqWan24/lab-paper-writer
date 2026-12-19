# 12 · BSS · Related Work

[原稿 PDF](../papers/12-BSS.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** Recent research [Peng et al., 2022; Huang et al., 2022] has shown that many multi-modal models fail to outperform the best unimodal counterpart.
**1.2 · p.2** This phenomenon is attributed to modality imbalance [Fan et al., 2024; Wei et al., 2024b], where each modality cannot be fully learned due to inhibition between them.
**1.3 · p.2** Considering the existence of both strong and weak modalities, several representative [Wang et al., 2020; Fan et al., 2023; Zong et al., 2024] methods focus on balancing the optimization of individual modalities.
**1.4 · p.2** In particular, OGM [Peng et al., 2022] introduces an on-the-fly gradient modulation technique, which adaptively adjusts the optimization process for each modality by monitoring the discrepancy in their contributions to the learning objective.
**1.5 · p.2** PMR [Fan et al., 2023] uses prototypes to control the update direction for improved unimodal performance.
**1.6 · p.2** Other studies [Du et al., 2021; Wu et al., 2022] attempt to boost MML performance by introducing supplementary modules.
**1.7 · p.2** For instance, UMT [Du et al., 2021] trains the multi-modal model with knowledge distillation [Gou et al., 2021] from well-learned teacher encoders to obtain richer unimodal representations.
**1.8 · p.2** However, these methods increase model complexity and training costs.
**1.9 · p.2** In this paper, from the perspective of sample sequences, we address modality imbalance by guiding the model to progressively learn training samples in a balanced-to-imbalanced manner, without the need for additional modules.

## Paragraph 2

**2.1 · p.2** Sequence-oriented MML is crucial in machine learning, enabling models to train on a meaningful subset derived from the original dataset distribution.
**2.2 · p.2** These strategies are primarily applied in two areas: curriculum learning (CL) [Soviany et al., 2022] and noisy label learning (NLL) [Patel and Sastry, 2023].
**2.3 · p.2** CL is a training paradigm that progresses from easier samples to harder ones.
**2.4 · p.2** By guiding the model toward a better parameter space, CL has been widely adopted across various fields, including large language models [Wang et al., 2024], action recognition [Tong et al., 2023], and reinforcement learning [Narvekar et al., 2020].
**2.5 · p.2** A typical curriculum system consists of two main components: a difficulty measurer to evaluate the learning difficulty of samples and a scheduler to manage the assignment of training subsets.
**2.6 · p.2** On the other hand, sequence-oriented MML in NLL focuses on selecting clean samples from a noisy training set for model learning.
**2.7 · p.2** Commonly used criteria for identifying noisy labels, such as training loss [Wei et al., 2020], Jensen-Shannon divergence [Xu et al., 2025], and representation similarity [Ortego et al., 2021], facilitate reliable data selection and ultimately enhance model robustness.
**2.8 · p.2** Inspired by the core idea of sequence-oriented MML, we prioritize balanced samples to address modality imbalance.
**2.9 · p.2** This strategy helps rebalance the training process, enabling our method to learn robust feature representations while avoiding early-stage optimization dilemmas.
