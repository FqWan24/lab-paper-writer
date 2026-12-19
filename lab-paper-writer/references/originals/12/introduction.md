# 12 · BSS · Introduction

[原稿 PDF](../papers/12-BSS.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** Multi-modal learning has emerged as a prominent research area in artificial intelligence across various scenarios [Yin et al., 2021; Xu et al., 2023; Yang et al., 2021], including speech recognition [Hu et al., 2023], information retrieval [Yang et al., 2024b], and recommender systems [Ye et al., 2025].
**1.2 · p.1** By integrating information from diverse sensors, MML has become a driving force in improving performance across these applications.
**1.3 · p.1** Despite these promising outcomes, MML faces a significant challenge: modality imbalance.
**1.4 · p.1** Specifically, the inherent heterogeneity of data endows each modality with distinct properties, such as convergence speed [Peng et al., 2022].
**1.5 · p.1** As a result, the learning process tends to be dominated by the stronger modality (i.e., the one that converges faster) during joint training, which can lead to insufficient learning of other modalities.
**1.6 · p.1** In extreme cases, this imbalance may even cause the multi-modal model to perform worse than its best unimodal counterpart [Wang et al., 2020].

## Paragraph 2

**2.1 · p.1** Recently, many impressive studies have been proposed to address the modality imbalance problem from various perspectives [Du et al., 2021; Peng et al., 2022; Li et al., 2023; Yang et al., 2024a; Yang et al., 2025].
**2.2 · p.1** Considering the inherent modal differences, a straightforward idea is to manually control the optimization process between strong and weak modalities to achieve rebalancing, such as learning rate adjustment [Yao and Mihalcea, 2022] and gradient modulation [Fan et al., 2023; Peng et al., 2022].
**2.3 · p.1** Other approaches attempt to facilitate multi-modal learning through neural architecture design [Du et al., 2021; Xiao et al., 2020].
**2.4 · p.1–2** Although these optimization- and architecture-based methods have shown promising results, they generally overlook an important aspect: MML can be highly sensitive to the sequence in which training samples are presented at different stages.
**2.5 · p.2** This motivates us to investigate the role of sample sequences in addressing modality imbalance.

## Paragraph 3

**3.1 · p.2** Since the standard training paradigm is characterized by random data shuffling, this process inevitably introduces imbalanced samples into the early training stages (Figure 1 (a1)), which may further exacerbate modality imbalance and ultimately degrade overall performance.
**3.2 · p.2** To support our viewpoint, we conduct a toy experiment on the Twitter2015 dataset to investigate the relationship between different training sequences and MML performance.
**3.3 · p.2** Inspired by curriculum learning (CL) [Wang et al., 2022; Soviany et al., 2022], we first evaluate the balance degree of sample pairs based on both correlation criteria (e.g., prediction similarity) and information criteria (e.g., training loss), and then rank them to construct new training sequences (Figure 1 (a2)).
**3.4 · p.2** The comparison results in Figure 1 (b) reveal an interesting phenomenon: CL effectively boosts MML performance, while anti-CL (i.e., learning from imbalanced to balanced samples) leads to performance degradation across all criteria.
**3.5 · p.2** This experiment suggests that introducing balanced samples in the early training stages can guide the model toward a more stable and robust optimization path, thereby enhancing overall performance.

## Paragraph 4

**4.1 · p.2** Based on our findings, in this paper, we attempt to address the modality imbalance by adjusting the sample sequences, a training paradigm that provides appropriate training samples to the model at different stages.
**4.2 · p.2** Concretely, we first design a multi-perspective measurer from both correlation and information criteria to evaluate the balance degree of each sample.
**4.3 · p.2** Via sample evaluation, we propose a heuristic scheduler that progressively constructs training sequences in a balanced-to-imbalanced manner.
**4.4 · p.2** Moreover, considering that the heuristic scheduler is relatively coarse and may neglect feedback from the current model, we propose a learning-based scheduler that dynamically reconstructs training sequences by assigning sampling probabilities to each data point (Figure 1 (a3)), further enhancing MML performance as shown in Figure 1 (c).
**4.5 · p.2** To sum up, our contributions are outlined as follows:

## Paragraph 5

**5.1 · p.2** We highlight the critical role of training sequences in addressing modality imbalance, and show that well-structured sequences can significantly improve MML performance.

## Paragraph 6

**6.1 · p.2** We define a multi-perspective measurer to quantify the balance degree of each sample.
**6.2 · p.2** Based on the resulting balance scores, we then propose both a heuristic and a learning-based sampling method to adjust the training sequences.

## Paragraph 7

**7.1 · p.2** Extensive experiments demonstrate that our proposed method outperforms existing baselines and achieves SOTA performance across widely used datasets.
