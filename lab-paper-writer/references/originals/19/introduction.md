# 19 · AUG · Introduction

[原稿 PDF](../papers/19-AUG.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** In recent years, multimodal learning [33, 48, 43, 47, 21] has received growing attention for its ability to effectively integrate heterogeneous information.
**1.2 · p.1** As extra information from multimodal data can be utilized, multimodal learning is expected to achieve better performance compared with unimodal approaches.
**1.3 · p.1** However, contrary to expectations, multimodal learning has been surprisingly shown to underperform compared to unimodal ones in certain scenarios [42, 35, 46].

## Paragraph 2

**2.1 · p.1** The root of this problem lies in the existence of the modality imbalance [42].
**2.2 · p.1** Concretely, different modalities in a joint-training paradigm typically converge at different speeds [35, 45].
**2.3 · p.1** The faster-converging modality, i.e., strong modality [49], tends to achieve higher performance, while the weak modality performs poorly.
**2.4 · p.1** Subsequently, this disproportion in classification ability often leads to modality imbalance [42], ultimately resulting in lower performance.

## Paragraph 3

**3.1 · p.1** Researchers have explored the modality imbalance issue from various perspectives in multimodal learning [42, 35, 52].
**3.2 · p.1** Given the inconsistent learning progress between strong and weak modalities, a natural idea [42, 35, 28, 50] is to manually intervene in their learning processes to achieve rebalancing.
**3.3 · p.1** Another type of method is to bridge the information gap between modality training phases and enhance the interaction between different modalities during training.
**3.4 · p.1–2** To be specific, impressive works [52, 11] such as MLA [52], ReconBoost [21] and DI-MML [11] focus on bridging the learning gap of different modalities through injecting the optimization information between modalities.

## Paragraph 4

**4.1 · p.2** Although the above methods can rebalance multimodal learning, they focus more on balancing the learning process while failing to enhance the classification ability explicitly.
**4.2 · p.2** Compared to weaker modalities, stronger modalities typically yield more robust classifiers due to their more sufficient information [49].
**4.3 · p.2** Is there a way to directly improve the performance of weak classifiers to balance the classification performance between strong and weak modalities?
**4.4 · p.2** A natural choice is boosting [13, 14], which utilizes the ensemble technique to enhance the ability of the weak classifier.
**4.5 · p.2** We conduct a toy experiment to illustrate this idea on CREMAD dataset [4], where the classifier of weak modality is enhanced by the gradient boosting [14].
**4.6 · p.2** The results in Figure 1 present the comparison among naive MML, a model learning adjustment-based MML approach (G-Blend [42]), and gradient boosting-based MML (MML w/ GB).
**4.7 · p.2** For MML w/ GB, we apply the gradient boosting algorithm to further improve the trained video model using naive MML, while keeping the audio model fixed.
**4.8 · p.2** We can find that the classification gap between video and audio modalities of naive MML and G-Blend is relatively large.
**4.9 · p.2** More importantly, for MML w/ GB, the accuracy of audio modality remains unchanged, but the accuracy of video is greatly improved, leading to the improvement of overall accuracy.
**4.10 · p.2** This demonstrates the feasibility and effectiveness of using boosting to balance the classification ability of strong and weak modalities in mitigating modality imbalance.

## Paragraph 5

**5.1 · p.2** According to the aforementioned observations, in this paper, we propose a novel multimodal learning approach by designing a sustained boosting algorithm to facilitate the classification ability of the weaker modality.
**5.2 · p.2** Concretely, we first propose a sustained boosting algorithm by jointly optimizing the classification loss and residual error, aiming to enhance the classification performance of the weak modality.
**5.3 · p.2** The algorithm takes features extracted by the encoder as input and provides predictions for the given data.
**5.4 · p.2** Then, we employ the confident score [35] to monitor the learning status during joint training, and further propose an adaptive classifier assignment (ACA) strategy to adjust the classifier of weak modality.
**5.5 · p.2** To this end, we can enhance the classification ability for the weak modality, thereby rebalancing the classification ability of strong and weak modalities.
**5.6 · p.2** Meanwhile, we theoretically show that, under the boosting algorithm framework, the gap between different losses is provably convergent.
**5.7 · p.2** In Figure 1, we present the classification enhancement results of our method (Ours).
**5.8 · p.2** We can find that the performance of our method outperforms that of MML w/ GB thanks to the sustained boosting and adaptive classifier assignment strategy.
**5.9 · p.2** Furthermore, it is worth mentioning that ReconBoost [21] also employs the gradient boosting algorithm for multimodal learning.
**5.10 · p.2** However, unlike our approach, ReconBoost uses gradient boosting to iteratively learn complementary information across modalities.
**5.11 · p.2** Our main contributions are outlined as follows:

## Paragraph 6

**6.1 · p.2** A novel sustained boosting algorithm in MML is proposed.
**6.2 · p.2** This algorithm aims to simultaneously minimize the classification and residual errors to facilitate the classification ability of the weak modality.

## Paragraph 7

**7.1 · p.2** A novel adaptive classifier assignment strategy is proposed to dynamically enhance the classification ability of weak modality based on the learning status, thus rebalancing the classification ability of all modalities.

## Paragraph 8

**8.1 · p.2** We theoretically analyze the impact of the boosting algorithm on the loss gap between different modalities and prove its convergence.

## Paragraph 9

**9.1 · p.2** Experiments reveal that our approach can outperform SOTA baselines to achieve the best performance by a large margin on widely used datasets.
