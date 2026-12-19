# 10 · PSKD · Introduction

[原稿 PDF](../papers/10-PSKD.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** In real-world scenarios, deep learning models are inevitably exposed to unseen classes of samples that lie outside the training distribution (Yang et al., 2021), known as OOD data.
**1.2 · p.1** Persisting in classifying OOD data into one of the predefined training classes is meaningless.
**1.3 · p.1** Such unreliable behavior could lead to disastrous consequences, particularly in safety-critical fields like autonomous driving (Geiger et al., 2012) and medical diagnosis (Litjens et al., 2017).
**1.4 · p.1** This highlights the necessity of OOD detection to ensure AI system reliability by enabling models to identify and reject predictions for OOD inputs.

## Paragraph 2

**2.1 · p.1** Up to now, many efforts have been made in pursuing reliable detection methods.
**2.2 · p.1** Early methods, represented by MSP (Hendrycks & Gimpel, 2017), ODIN (Liang et al., 2018) and Energy (Liu et al., 2020), focus on developing suitable scoring functions for OOD uncertainty estimation.
**2.3 · p.1** However, having a well-trained model with a solid basis for OOD detection is an essential prerequisite.
**2.4 · p.1** To this end, a series of studies delve into training-time regularization methods, which can be categorized into two main areas (Zhang et al., 2023b).
**2.5 · p.1** The first involves exploring alternative training strategies to train stronger models with better discriminative representations (DeVries & Taylor, 2018; Sehwag et al., 2021; Wei et al., 2022; Pei, 2024).
**2.6 · p.1** The second involves introducing realistic outliers to help OOD detectors learn more robust decision boundaries (Hendrycks et al., 2019; Liu et al., 2020; Wang et al., 2023; Jiang et al., 2024).
**2.7 · p.1** Despite the promising performance achieved by these methods, limited attention is given to the models’ intrinsic OOD detection capabilities, which constrains their full potential.

## Paragraph 3

**3.1 · p.2** To provide an intuitive explanation of this issue, we monitor the model’s performance on the ID classification and OOD detection throughout the entire training process, as shown in Figure 1.
**3.2 · p.2** The results show that the model’s optimal OOD detection performance occurs at an intermediate stage before convergence, rather than at the final well-trained state.
**3.3 · p.2** Moreover, Zhu et al. (2023) have confirmed that this phenomenon is prevalent across a variety of training settings.
**3.4 · p.2** They attribute this to the model’s tendency to memorize atypical samples during later stages of training, which benefits ID generalization but leads the model to become more confident about OOD data, thereby hurting OOD detection (Zhu et al., 2023).
**3.5 · p.2** In response, they propose Unleashing Mask / Unleashing Mask Adopts Pruning (UM/UMAP), which uses gradient ascent to forget these atypical samples, thereby backtracking the model to an earlier state with better OOD detection capabilities.
**3.6 · p.2** However, determining the extent of model backtracking is labor-intensive and needs to be empirically found by the users.
**3.7 · p.2** More importantly, directly forgetting atypical samples can sacrifice ID generalization and limit the model’s OOD detection capability.

## Paragraph 4

**4.1 · p.2** Targeting these important problems, we propose a novel self-learning framework termed Progressive Self-Knowledge Distillation (PSKD), designed to leverage self-provided uncertainty-embedded targets for more effective learning from both typical and atypical samples.
**4.2 · p.2** Concretely, PSKD adaptively selects the teacher model with the most reliable uncertainty estimation from the current training history, which can be assisted by generated pseudo-outliers.
**4.3 · p.2** Multi-level distillation, applied to both features and responses, is then used to facilitate more effective learning of OOD knowledge from uncertainty-embedded targets provided by the teacher model.
**4.4 · p.2** This can mitigate overconfident predictions caused by treating training samples with varying uncertainties uniformly via one-hot targets.
**4.5 · p.2** As a result, PSKD achieves more reliable uncertainty estimation for OOD detection, while also offering the additional benefit of improved ID generalization.
**4.6 · p.2** Moreover, PSKD can be integrated as a plugin, leveraging self-distillation to restore the model’s intrinsic OOD detection capability.
**4.7 · p.2** This establishes a solid OOD detection model basic for most existing methods, thereby pushing their performance further.
