# 13 · IGM · Introduction

[原稿 PDF](../papers/13-IGM.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** Multimodal learning (MML) [Zhao et al., 2016; Perez et al., 2018; Yang et al., 2019; Li et al., 2020; Du et al., 2022; Liang et al., 2022] has attracted much attention and made promising progress across a wide range of real applications such as speech recognition [Ngiam et al., 2011], sentiment analysis [Zhu et al., 2024], image caption [Chang et al., 2015], multimedia retrieval [Wang et al., 2016; Zhu et al., 2023; Yang et al., 2024a], recommendation system [Xiao et al., 2022], and so on.

## Paragraph 2

**2.1 · p.1** Compared with the single modality method, multimodal learning methods are expected to achieve better performance through fusing rich information from multiple modalities.
**2.2 · p.1** However, as the information among the different modalities is imbalanced, multimodal learning, which usually tries to optimize a uniform objective, falls into the trap of focusing on learning the dominant modality while ignoring the non-dominant modality [Wang et al., 2020; Peng et al., 2022].
**2.3 · p.1** Hence, the overall performance of multimodal learning in practical applications is greatly restricted because of the modality imbalance problem.

## Paragraph 3

**3.1 · p.1** In recent years, many works [Wang et al., 2020; Zong et al., 2024; Yang et al., 2025; Yang et al., 2024b] have explored the modality imbalance problem and various algorithms have been proposed to balance the learning procedure for all modalities.
**3.2 · p.1** The paradigm of these methods is illustrated in the left Sub-Figure 1 (a), where late fusion is used as an example for general MML.
**3.3 · p.1** Among these methods, most of them [Wang et al., 2020; Peng et al., 2022; Fan et al., 2023; Li et al., 2023] focus on designing a learning adjustment strategy to rebalance the learning speeds for different modalities.
**3.4 · p.1** Other representative methods [Wu et al., 2022a; Du et al., 2023] introduce extra networks as the auxiliary module to overcome the modality imbalance problem.
**3.5 · p.1** Unfortunately, these methods usually optimize the multiple modality-specific models simultaneously, thus failing to fully explore the interaction between all modalities and affecting the model performance.
**3.6 · p.1–2** Recent work MLA [Zhang et al., 2024] designs an alternating unimodal adaption algorithm to capture the cross-modality information.
**3.7 · p.2** As shown in the left Sub-Figure 1 (b), MLA employs the orthogonal projection to capture the cross-modal interaction, thus mitigating the interference between different modalities and further relieving the modality imbalance phenomenon.
**3.8 · p.2** However, [Zhao et al., 2023] finds that the orthogonal projection strategy used to transfer gradient information to promote learning leads to poor plasticity problem.
**3.9 · p.2** For MLA, as the alternating learning proceeds, the influence of orthogonal projection is continuously imposed on the model, leading to feasible gradient direction becomes narrow, i.e., poor plasticity.
**3.10 · p.2** This issue results in a suboptimal solution.

## Paragraph 4

**4.1 · p.2** To address this issue, we propose a novel flat projection-based gradient modification (GM) strategy to facilitate the capturing of cross-modal interactions.
**4.2 · p.2** Essentially, flatness and sharpness [Chaudhari et al., 2017; Keskar et al., 2017] characterize the nature of the loss landscape.
**4.3 · p.2** The flatter the direction of gradient transfer, the more the original modal information can be preserved due to the stability of the flat direction.
**4.4 · p.2** More importantly, because the selection of the flat direction is based on the loss of the current modality and independent of the gradient direction of the affected modality, this strategy avoids poor plasticity issue.
**4.5 · p.2** In summary, the flat projection-based strategy can mitigating the interference between different modalities and address the poor plasticity problem simultaneously.
**4.6 · p.2** As plasticity [Sun et al., 2022] refers to a model’s ability to adapt to new modality after learning previous modality, we compare the gradient change histgram by calculating the cosine similarity between the gradients of the old and new modalities in the right Sub-Figure 1.
**4.7 · p.2** The results demonstrate that the flat projection-based gradient modification method (IGM w/o SAM) achieves higher similarity compared to MLA, suggesting that this strategy effectively mitigates the poor plasticity issue.
**4.8 · p.2** In addition, the issue of poor plasticity was further confirmed through accuracy comparisons in Table 1.
**4.9 · p.2** Furthermore, because well-known highly non-convex [Foret et al., 2021; Deng et al., 2021] of the loss of deep neural networks, the loss landscape is usually sharp.
**4.10 · p.2** To further explore and employ the flatness of the loss landscape in multimodal learning, we introduce the SAM-based [Foret et al., 2021] optimization strategy to smooth the learning objective.
**4.11 · p.2** By introducing this strategy, we strengthen the flatness of the loss landscape and thus enhance the effectiveness of interactive learning.
**4.12 · p.2** These two novel strategies are illustrated in the left Sub-Figure 1 (c).

## Paragraph 5

**5.1 · p.2** Our proposed novel approach is named as interactive MML via flat gradient modification (IGM).
**5.2 · p.2** Our contributions can be summarized as follows:

## Paragraph 6

**6.1 · p.2** We propose a novel flat projection-based gradient modification strategy to capture the cross-modal interaction.
**6.2 · p.2** This strategy can avoid the poor plasticity caused by orthogonal projection.

## Paragraph 7

**7.1 · p.2** To further employ the flatness of the loss landscape, we introduce a SAM based optimization strategy to smooth the learning objective.

## Paragraph 8

**8.1 · p.2** Extensive experiments on widely used datasets show that our IGM can outperform state-of-the-art baselines to achieve the best performance.
