# 14 · IPRM · Related Work

[原稿 PDF](../papers/14-IPRM.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** Recently, multimodal learning has been observed to be less effective than unimodal models for certain tasks such as multimodal classification [Wang et al., 2020; Peng et al., 2022; Zong et al., 2024].
**1.2 · p.2** To mitigate this gap and fully leverage complementary representations of different modalities, various approaches [Wang et al., 2020; Peng et al., 2022; Li et al., 2023; Hua et al., 2024; Zhang et al., 2024] have been proposed.

## Paragraph 2

**2.1 · p.2** Several approaches attempt to address this problem from a theoretical standpoint.
**2.2 · p.2** [Huang et al., 2021] demonstrates that leveraging multiple modalities leads to a lower population risk compared to utilizing only a subset of those modalities.
**2.3 · p.2** [Huang et al., 2022] examines this issue through the lens of joint training.
**2.4 · p.2** In multimodal learning, models corresponding to different modalities tend to compete during training, causing the encoder network to focus on learning only a subset of the modalities.
**2.5 · p.2** [Wu et al., 2022] investigates the inherent greediness of deep models in multimodal learning scenarios and introduces an algorithm designed to balance the conditional learning rates across modalities during training.

## Paragraph 3

**3.1 · p.2** Other attempts [Peng et al., 2022; Li et al., 2023; Hua et al., 2024; Zhang et al., 2024] focus on designing specific algorithms to address this issue.
**3.2 · p.2** [Peng et al., 2022; Fan et al., 2023; Li et al., 2023] propose algorithms based on gradient modulation to balance the learning performance across different modalities.
**3.3 · p.2** [Yao and Mihalcea, 2022] seeks to achieve consistency in learning speeds by dynamically adjusting the learning rates of models across different modalities.
**3.4 · p.2** [Yang et al., 2025] defines an adaptive element-wise score function for parameter updates based on modal significance to rebalance optimization across modalities.
**3.5 · p.2** [Zhang et al., 2024; Hua et al., 2024; Fan et al., 2024] design an alternating learning paradigm to enhance the interaction across different modalities during training.

## Paragraph 4

**4.1 · p.2** Mixup is a widely used data augmentation strategy proposed by [Zhang et al., 2018], aiming at improving model generalization and robustness.
**4.2 · p.2** It generates virtual training samples by linearly interpolating between pairs of examples and their corresponding labels.
**4.3 · p.2** Some variants of mixup have been proposed to improve the original mixup strategy.
**4.4 · p.2** For instance, CutMix [Yun et al., 2019] proposes to cut and paste the patches into images to improve the robustness of model against input corruptions.
**4.5 · p.2** Manifold mixup [Verma et al., 2019] design to improve the generalization of deep neural networks by applying linear interpolation not in the input space, but in the hidden representations of the model.
**4.6 · p.2** Additionally, several mixup strategies [Fang et al., 2022; Oh et al., 2023] for multimodal data have also been proposed.
**4.7 · p.2** Representative geodesic multimodal mixup [Oh et al., 2023] provides a powerful tool to establish the correlation relationship across modalities, capturing the heterogeneous representation within hypersphere.
