# 06 · LFM · Introduction

[原稿 PDF](../papers/06-LFM.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** Multimodal learning (MML) [3, 38, 47, 41, 10, 26, 31, 43, 13] integrates heterogeneous information from different modalities to build an effective way to perceive the world.
**1.2 · p.1** Over the past decades, multimodal learning has made incredible progress [31, 10, 13] and become a hot research topic with a wide range of real applications including image caption [6, 14], cross-modal retrieval [21, 44, 54, 37], vision reasoning [32, 8], action recognition [23, 28], and so on.

## Paragraph 2

**2.1 · p.1** In multimodal learning, several recent studies [38, 31] have revealed an interesting phenomenon, i.e., the performance of the multimodal model is far from the upper bound or even inferior to the uni-modal in certain situations.
**2.2 · p.1** The root of this problem lies in the existence of the modality imbalance phenomenon [38].
**2.3 · p.1** Concretely, there commonly exists dominant modality and non-dominant modality in heterogeneous multimodal data.
**2.4 · p.1** Multimodal learning usually adopts a uniform objective.
**2.5 · p.1** Due to greediness [42], the optimization tends to dominant modality while neglecting the non-dominant one during joint training, thus leading to unsatisfactory performance in real applications.

## Paragraph 3

**3.1 · p.1** Recently, many impressive works [38, 11, 31, 13, 24] have been proposed to address the modality imbalance problem.
**3.2 · p.1–2** Early pioneering approaches, such as gradient blending (G-Blend) [38], on-the-fly gradient modulation (OGM) [31], adaptive gradient modulation (AGM) [24], and prototypical modality rebalance (PMR) [13], focus on designing customized learning strategies for different modalities to adjust the optimization of dominant and non-dominant modality.
**3.3 · p.2** These methods demonstrate that suppressing the optimization of the dominant modality can alleviate the modality imbalance problem to a certain extent.
**3.4 · p.2** Besides, several attempts, including uni-modal teachers (UMT) [11] and balanced multimodal learning [42], try to introduce extra networks as an auxiliary module to facilitate multimodal learning.

## Paragraph 4

**4.1 · p.2** Although the aforementioned approaches can boost performance in MML, these solutions are based on the phenomenon of inconsistent learning speed itself and do not study the underlying causes of modality imbalance.
**4.2 · p.2** We can’t help but ask what is the essential reason behind this phenomenon.
**4.3 · p.2** Is there a bias in the process of fitting category labels for different modalities?
**4.4 · p.2** We carry out a simple experiment on KineticsSounds dataset to seek answers.
**4.5 · p.2** We adopt two types of labels to explore the influence of fitting labels.
**4.6 · p.2** The first type is one-hot labels which indicate the category of each sample, where the loss is denoted as LS.
**4.7 · p.2** The second type is label free, i.e., uniform label 1/c for all samples, where c denotes the number of categories.
**4.8 · p.2** The second loss is defined as LU.
**4.9 · p.2** Furthermore, we define a mixed loss 0.7LS + 0.3LU, which is actually the label smoothing [35] strategy, by combining one-hot labels and uniform labels.
**4.10 · p.2** The accuracy is reported in Figure 1.
**4.11 · p.2** From Figure 1, we can observe that with proper intervention by using uniform labels, the performance is slightly better than the model that fits one-hot labels.
**4.12 · p.2** More importantly, the performance gap becomes smaller if we learn from uniform labels.
**4.13 · p.2** This means that the difference between audio and video modalities is smaller in feature space when we reduce the weight of one-hot labels.
**4.14 · p.2** The experiment inspires us that appropriate intervention label fitting can alleviate the difference in the learning ability of different modalities.
**4.15 · p.2** In this way, we can reduce the modality performance gap and further mitigate the modality imbalance phenomenon as the smaller the difference in modality performance, the less severe the modality imbalance [39, 20, 52].
**4.16 · p.2** This also implies that fitting category labels is a core cause of modality imbalance in multimodal learning.

## Paragraph 5

**5.1 · p.2** How do we impose positive intervention in multimodal learning so that the impact of fitting labels on modality imbalance is as low as possible without affecting the overall performance?
**5.2 · p.2** For multimodal learning, although the models are learned from the heterogeneous data, we hope that multimodal data describing the same entity should be as close as possible in the feature space, which is usually modeled as contrastive learning [33].
**5.3 · p.2** Contrastive learning aims to learn similar representations for data pairs of different modalities [12], thus aligning the multimodal representations for all modalities.
**5.4 · p.2** Ideally, contrastive learning can also mitigate the effect of modality imbalance problem.
**5.5 · p.2** Hence, we introduce contrastive learning to impose positive intervention in multimodal learning to alleviate the impact of fitting labels.

## Paragraph 6

**6.1 · p.2** In this paper, we propose a novel multimodal learning approach by integrating unsupervised contrastive learning and supervised multimodal learning dynamically.
**6.2 · p.2** Specifically, after demonstrating the effectiveness of unsupervised contrastive learning in multimodal learning, we design two dynamical integration strategies, i.e., a heuristic and a learning-based integration strategy.
**6.3 · p.2** Our contributions are outlined as follows:

## Paragraph 7

**7.1 · p.2** We observe a key phenomenon: fitting category labels leads to a larger performance gap between different modalities.
**7.2 · p.2** To the best of our knowledge, this is the first time that the modality imbalance problem has been analyzed from the perspective of category label fitting.

## Paragraph 8

**8.1 · p.2** We propose a novel multimodal learning approach by integrating unsupervised contrastive learning and supervised multimodal learning.
**8.2 · p.2** Two strategies are designed for dynamic integration.

## Paragraph 9

**9.1 · p.2** Extensive experiments on widely used datasets show that our proposed approach can significantly outperform other baselines to achieve state-of-the-art performance.
