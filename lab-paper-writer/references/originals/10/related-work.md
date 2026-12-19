# 10 · PSKD · Related Work

[原稿 PDF](../papers/10-PSKD.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** OOD Scoring Methods aim to provide suitable measures to indicate the likelihood that a sample originates from the OOD distribution (Lee et al., 2018; Huang et al., 2021; Djurisic et al., 2023; Xu et al., 2024; Xu & Yang, 2025).
**1.2 · p.2** For example, MSP (Hendrycks & Gimpel, 2017) directly uses the maximum SoftMax score as the criterion.
**1.3 · p.2** ODIN (Liang et al., 2018) improves the MSP score by introducing input perturbations and temperature scaling.
**1.4 · p.2** Energy score (Liu et al., 2020) utilizes the logsumexp of the output logits, which is provably aligned with the density of inputs.
**1.5 · p.2** Our work is orthogonal to these methods, as it focuses on establishing a stronger model foundation for OOD detection.

## Paragraph 2

**2.1 · p.2** Training-Time Regularization Methods aim to calibrate the model to address OOD detection.
**2.2 · p.2** One major category of methods involves altering training strategies to provide better discriminative representations for OOD detection (Zhou et al., 2021; Huang & Li, 2021; Zhang & Xiang, 2023).
**2.3 · p.2** LogitNorm (Wei et al., 2022) and T2Fnorm (Regmi et al., 2024) provide alternatives to cross-entropy loss by decoupling the impact of logits and feature norms, respectively.
**2.4 · p.2** SNN (Ghosal et al., 2024) learns the most relevant subspace to tackle the curse-of-dimensionality problem in distance-based OOD detection.
**2.5 · p.2** Zhu et al. (2023) propose UM/UMAP to revert a well-trained model to an earlier stage, aiming to forget memorized atypical samples which hurt OOD detection.
**2.6 · p.2** Another category introduces realistic outliers to facilitate the model in learning more robust decision boundaries (Li & Vasconcelos, 2020; Ming et al., 2022; Yang et al., 2023; 2024).
**2.7 · p.2** OE (Hendrycks et al., 2019) forces the predictive distribution of outliers to be uniform.
**2.8 · p.2** MixOE (Zhang et al., 2023a) mixes ID data and outliers to expand the coverage of different OOD granularities.
**2.9 · p.2** DOE (Wang et al., 2023) utilizes model perturbations to implicitly broaden the coverage of outliers for better generalization.
**2.10 · p.2** While effective in OOD detection, these methods often degrade ID task performance, and realistic outliers are typically costly to acquire.

## Paragraph 3

**3.1 · p.2** Knowledge distillation is a popular learning method where a student model is trained to mimic the behavior of a more powerful teacher model (Gou et al., 2020; Cao et al., 2023).
**3.2 · p.2** The idea originally stems from Bucila et al. (2006), and is later formally popularized by Hinton et al. (2015).
**3.3 · p.2** Different knowledge can be utilized, represented by response-based knowledge (Hinton et al., 2015) and feature-based knowledge (Romero et al., 2015; Ahn et al., 2019).
**3.4 · p.2** Self-distillation is a special case of knowledge distillation, where the same network is adopted for both the teacher and student models.
**3.5 · p.2** Intuitively, it enables the model to refine itself via extended learning of its self-knowledge.
**3.6 · p.2** In this context, Zhang et al. (2019) explore distilling knowledge from the deeper layers of the network into its shallower layers.
**3.7 · p.2** Yang et al. (2019) propose transferring knowledge from the early stages (teacher) of the network to the later stages (student) to facilitate the supervised training process.
**3.8 · p.2** Moreover, Mobahi et al. (2020) provide a theoretical analysis of self-distillation, and Zhang & Sabuncu (2020) empirically demonstrate its improved performance.
