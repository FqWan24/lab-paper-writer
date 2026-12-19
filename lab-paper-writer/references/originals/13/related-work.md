# 13 · IGM · Related Work

[原稿 PDF](../papers/13-IGM.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** Because of modality imbalance, MML methods sometimes exhibit the counterintuitive phenomenon of performing worse than unimodal models [Peng et al., 2022].
**1.2 · p.2** Due to the heterogeneity, different models converge at different rates during training, leading to suboptimal performance in MML.

## Paragraph 2

**2.1 · p.2** Some researchers have proposed a serious of approaches [Wang et al., 2020; Peng et al., 2022; Fan et al., 2023; Li et al., 2023; Wei and Hu, 2024] to address this problem by rebalancing the modal learning.
**2.2 · p.2** To be more specific, these approaches aim to slow down the learning of dominant modality by adjusting the gradients to ensure that the learning of both modalities is as balanced as possible.
**2.3 · p.2** Other attempts, including uni-modal teacher (UMT) [Du et al., 2023] and greedy MML [Wu et al., 2022b], employ an extra network module to assist MML.
**2.4 · p.2** Both methods adopt a learning paradigm that updates the parameters of all modalities simultaneously.
**2.5 · p.2** To enhance the interaction among all modalities, MLA [Zhang et al., 2024] employs an alternating learning paradigm for interactive MML, which leads to performance improvement.

## Paragraph 3

**3.1 · p.2** Many efforts have been made to overcome the highly non-convex problem of DNN models by using the properties of the loss landscape.
**3.2 · p.2** Sharpness aware minimization (SAM) [Foret et al., 2021] proposes an effective algorithm to improve the generalization ability by using the relationship between loss sharpness and generalization.
**3.3 · p.2** In particular, instead of learning the original objective, SAM aims to minimize the loss value and loss sharpness simultaneously.
**3.4 · p.2** The learned parameters by SAM usually lie in the neighborhoods that have uniformly loss value of the original objective, leading to converging to flat minima.
**3.5 · p.2** Therefore, the loss landscape will be more flat and the objective will converge to a flat minimum.
**3.6 · p.2** SAM has been applied in many application scenarios successfully.
**3.7 · p.2** For example, FlatMatch [Huang et al., 2023] extends SAM to semi-supervised learning by penalizing the cross-sharpness between the worst-case model and the original model.
