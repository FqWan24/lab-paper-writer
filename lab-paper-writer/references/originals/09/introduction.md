# 09 · TCMax · Introduction

[原稿 PDF](../papers/09-TCMax.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** Humans better perceive the world through diverse sensory inputs, i.e., text, audio, and vision.
**1.2 · p.1** Likewise, multimodal fusion models (Yang et al., 2021; Yao & Mihalcea, 2022; Li et al., 2023b; Zhang et al., 2024; Wei et al., 2024; Zong et al., 2024), which integrate different modalities, are expected to learn more robust and generalized representations than unimodal counterparts.
**1.3 · p.1** However, recent studies (Wang et al., 2020; Huang et al., 2022; Peng et al., 2022) uncover an intriguing phenomenon in multimodal classification: the best-performing unimodal network surpasses the joint learning network, which can be attributed to the differences in convergence and generalization rates among modalities.
**1.4 · p.1** In such inconsistent convergence states cases, some dominant modalities are adequately overfitted to the training data, causing the multimodal model to overly rely on dominant modalities while neglecting others, ultimately resulting in suboptimal performance.

## Paragraph 2

**2.1 · p.1** To address it, several studies (Peng et al., 2022; Xu et al., 2023; Li et al., 2023a; Fan et al., 2023; Wei et al., 2024) are committed to balancing multimodal joint learning.
**2.2 · p.1** Representatively, OGM-GE (Peng et al., 2022) modulates the gradient of modality-specific encoders according to their contribution to prediction, inhibiting modalities that converge faster.
**2.3 · p.1** AGM (Li et al., 2023a) dynamically adjusts the gradient contributions from different modalities.
**2.4 · p.1** However, modality competition (Huang et al., 2022) points out that despite joint learning allowing for modality interaction, it easily causes the model to saturate dominant modalities prematurely, neglecting unimodal features that are difficult to learn but conducive to generalization.
**2.5 · p.1** Followed by some works are proposed to harness the benefits of the unimodal learning strategy, e.g., QMF (Zhang et al., 2023) explicitly incorporates a unimodal loss and a regularization term, evaluating the quality of the truncated samples into the loss function.
**2.6 · p.1** MLA (Zhang et al., 2024) decomposes joint learning into alternating unimodal learning, with a lightweight shared head for modality interaction.
**2.7 · p.1–2** MMPareto (Wei & Hu, 2024) considers both the direction and magnitude of gradients, ensuring that unimodal gradients do not interfere with multimodal training.

## Paragraph 3

**3.1 · p.2** Despite significant progress in existing methods, current approaches still primarily rely on joint learning or a combination of joint learning and unimodal learning, with little consideration given to the inherent alignment properties of multimodal data.
**3.2 · p.2** However, directly integrating joint learning loss, unimodal loss, and alignment loss (i.e., contrastive learning loss) with inherently conflicting optimization objectives requires introducing extra hyperparameters, additional structures, and algorithmic procedures to balance their contributions during training.
**3.3 · p.2** In this paper, through an information-theoretic analysis, we demonstrate that maximizing the total correlation between the features encoded by each modal encoder in the multimodal model and the labels avoids modality competition while learning inter-modal interactions and incorporating alignment between modalities.

## Paragraph 4

**4.1 · p.2** Inspired by Mutual Information Neural Estimation (Belghazi et al., 2018), we propose the TCMax loss, which employs Total Correlation Neural Estimation to estimate the lower bound of total correlation.
**4.2 · p.2** By maximizing this lower bound, we enhance the total correlation between features and labels.
**4.3 · p.2** We theoretically demonstrate that the output of the model optimized by the TCMax loss possesses the same mathematical significance as that of a model trained using joint learning.
**4.4 · p.2** Consequently, our method does not require the introduction of additional hyperparameter or structural modifications.
**4.5 · p.2** Merely employing the TCMax loss during the training phase suffices to achieve favorable results.
**4.6 · p.2** In summary, our contributions are as follows:

## Paragraph 5

**5.1 · p.2** From an information-theoretic perspective, we elucidate the underlying causes of modality competition and propose that maximizing the total correlation between multimodal features and labels can amalgamate the advantages of joint learning and unimodal learning while incorporating inter-modal alignment

## Paragraph 6

**6.1 · p.2** We introduce Total Correlation Neural Estimation and, based on this, propose the TCMax loss.
**6.2 · p.2** Theoretically, we prove that optimizing the TCMax loss can increase total correlation and demonstrate that models utilizing TCMax are capable of estimating the joint distribution of multimodal data and the label.

## Paragraph 7

**7.1 · p.2** Comprehensive experiments showcase the considerable improvement over previous joint and unimodal learning methods on various multimodal datasets.
