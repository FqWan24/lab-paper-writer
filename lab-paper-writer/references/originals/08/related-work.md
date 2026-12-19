# 08 · ADTE · Related Work

[原稿 PDF](../papers/08-ADTE.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** TTA methods (Shu et al., 2022; Karmanov et al., 2024; Zhu et al., 2024; Wu et al., 2025c; Zhou et al., 2025) dynamically adjust pre-trained models using unlabeled test data during inference, e.g., detection (Ouyang et al., 2024; Zhao, 2024; Edstedt et al., 2024; Zhao et al., 2026) tasks.
**1.2 · p.2** TTA has been explored in various settings, including “fully” TTA (Wang et al., 2021; Zhao et al., 2023a), “online” TTA (Lee & Chang, 2024; Lee et al., 2024a), and “continuous” TTA (Liu et al., 2024; Song et al., 2023).
**1.3 · p.2–3** TPT (Shu et al., 2022) is one of the first works to apply prompt tuning for adapting VLMs to previously unseen distributions.
**1.4 · p.3** Zero (Farina et al., 2024) demonstrates that minimizing entropy does not alter the dominant class prediction, providing a theoretical basis for this approach.
**1.5 · p.3** Other works have introduced new techniques: Frolic (Zhu et al., 2024) uses label-free prompt distribution learning and bias correction, ML-TTA (Wu et al., 2025c) employs a bound entropy minimization objective in multi-label scenarios, and BCA (Zhou et al., 2025) leverages Bayesian principles to refine predictions as new data arrives.

## Paragraph 2

**2.1 · p.3** Entropy Minimization (EM) (Grandvalet & Bengio, 2004; Berthelot et al., 2019; Gilo et al., 2024; Yang et al., 2024; Wan et al., 2024; Wu et al., 2025b; Dai et al., 2025; Zeng et al., 2025a) is a common strategy for reducing prediction uncertainty and promoting clearer decision boundaries.
**2.2 · p.3** Early work (Grandvalet & Bengio, 2004) used minimum entropy regularization to leverage unlabeled data, while MME (Saito et al., 2019) and Tent (Wang et al., 2021) showed its effectiveness for adapting to varied test distributions.
**2.3 · p.3** Recently, Tsallis Entropy (TE) has emerged as an alternative with a tunable parameter q controlling the sharpness of the entropy landscape.
**2.4 · p.3** In domain adaptation and self-training (Lu et al., 2023; Liu et al., 2021; Lee et al.; Zhao et al., 2023b), TE has been optimized to improve pseudo-label reliability and robustness to noise in supervised or source-free settings, focusing on feature representation learning.
**2.5 · p.3** While EM minimizes standard Shannon entropy, TE offers a more flexible formulation that may extend to online test-time adaptation.

## Paragraph 3

**3.1 · p.3** LA (Menon et al., 2021; Li et al., 2022; Zhao et al., 2024; Xu et al., 2024; Jia et al., 2024; Miao et al., 2024) is primarily used for long-tailed recognition and class-imbalanced learning.
**3.2 · p.3** It adjusts a model’s logits to compensate for biases caused by imbalanced training data.
**3.3 · p.3** GCL (Li et al., 2022) adds a Gaussian perturbation to logits, giving larger perturbations to tail classes to enhance their gradient contribution.
**3.4 · p.3** LoTNext (Xu et al., 2024) introduces graph-based and long-tailed loss adjustments to improve spatial and temporal prediction.
**3.5 · p.3** HTC (Jia et al., 2024) addresses the long-tail issue with candidate label set disambiguation, class distribution estimation, and classifier weight estimation.
**3.6 · p.3** COCL (Miao et al., 2024) combines debiased large-margin learning and outlier-class-aware logit calibration to effectively mitigate biases.
**3.7 · p.3** We employ the logit adjustment to estimate the class-specific parameter qˡ for each category in Tsallis Entropy.
