# 08 · ADTE · Introduction

[原稿 PDF](../papers/08-ADTE.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** Vision-Language Models (VLMs) (Radford et al., 2021; Wu et al., 2022; Zeng et al., 2024; Wu et al., 2025d; Li et al., 2025; Jiang et al., 2025; Yu et al., 2025; Zeng et al., 2025b), pretrained on large-scale datasets (Sharma et al., 2018; Schuhmann et al., 2022), exhibit remarkable generalization abilities across various downstream tasks.
**1.2 · p.1** Despite this, they are susceptible to performance degradation when confronted with considerable discrepancies between training and testing domains.
**1.3 · p.1** To mitigate this, a technology known as Test-Time Adaptation (TTA) (Shu et al., 2022; Zhu et al., 2024; Zhou et al., 2025; Wu et al., 2025c), enables models to adapt instantaneously to diverse instance distributions during testing, in contrast to earlier prompt learning techniques (Zhou et al., 2022; Hu et al., 2023; Xing et al., 2024; Wu et al., 2024; Huang et al., 2024) that require complex training procedures.

## Paragraph 2

**2.1 · p.1** Among these representative TTA works, TPT (Shu et al., 2022) and its enhancement, DiffTPT (Feng et al., 2023), learn instance-level prompts by selecting high-confidence augmented views for each test instance.
**2.2 · p.1** Zero (Farina et al., 2024) simplifies the TTA process, demonstrating that the prediction of the marginal probability distribution remains approximately invariant under entropy minimization.
**2.3 · p.1** ML-TTA (Wu et al., 2025c), equipped with Bound Entropy Minimization (BEM), enables the adaptation of multi-label instances.
**2.4 · p.1** The central idea is to select lower entropy views as the high-confidence views, aiming to reduce uncertainty among these views, a readily demonstrable theory.

## Paragraph 3

**3.1 · p.2** However, VLMs (e.g., CLIP), as discussed in research (Allingham et al., 2023; Parashar et al., 2024; Zhu et al., 2023; 2024; Wu et al., 2025a; Ke et al., 2025), are pretrained on imbalanced web-scale datasets, inevitably possessing inherent prediction bias.
**3.2 · p.2** This bias causes the model to consistently exhibit low/high confidence in the tail/head categories, leading to lower/higher accuracy, as shown in Figure 1 (a).
**3.3 · p.2** For this reason, during the TTA process, the predicted probability for a category l, denoted as p, may significantly differ from its true unbiased probability p̂ (i.e., |p − p̂| > 0).
**3.4 · p.2** Methods based on Shannon Entropy (SE), defined as H_SE = −∑ₗ p log p, are impacted because their entropy calculations rely on these potentially biased probabilities p.
**3.5 · p.2** Moreover, from its definition, SE fails to account for varying degrees of bias in probabilities across different classes (i.e., head, middle, and tail classes).
**3.6 · p.2** Instead, SE applies a uniform computation formula (−p log p) across all probabilities, as shown in Figure 1 (b).
**3.7 · p.2** As a result, in TTA methods that rely on SE, the entropy values estimated for each augmented view are themselves biased.
**3.8 · p.2** This bias, in turn, affects the selection of high-confidence views from a set of augmented views.

## Paragraph 4

**4.1 · p.2** Our first key observation is that Tsallis Entropy (TE) (Tsallis, 1988; 1998), a generalization of SE, is well-suited for characterizing uncertainty in the presence of biased distributions.
**4.2 · p.2** By introducing an additional parameter q¹, TE can characterize likelihoods exhibiting statistical dependence and effectively mitigate the impact of bias.
**4.3 · p.2** First, we demonstrate that TE is a limiting case of SE when q → 1.
**4.4 · p.2** On the other hand, when q < 1, TE tends to select more confident views (characterized by higher Tcr_K in Definition 1), implying that the performance of SE can be regarded as a lower bound for that of TE.
**4.5 · p.2** In other words, there must exist an appropriate parameter q̂ such that models using TE outperform those using SE in the selection of high-confidence views.
**4.6 · p.2** Subsequently, we demonstrate that when q < 1, TE can effectively alleviate the impact of inherent bias for VLMs.

## Paragraph 5

**5.1 · p.2** However, there are two major difficulties in applying TE in TTA practice: (i) manually tuning the optimal value of q in standard TE is impractical for various test distributions; and (ii) the optimal parameter q̂ for each category may also differ, since each category is affected by bias differently, as discussed earlier.
**5.2 · p.2** Therefore, we generalize TE into Adaptive Debiasing Tsallis Entropy (ADTE) for TTA, customizing a class-specific qˡ for category l, as shown in Figure 1 (d).
**5.3 · p.2** These parameters are derived via min–max normalization of the estimated label biases from continuously incoming test instances.
**5.4 · p.2** Significantly, both TE and ADTE can serve as direct, advanced alternatives to SE and integrate seamlessly with the logit adjustment strategy to enhance adaptation performance.
**5.5 · p.2** Experiments show that, irrespective of the model architecture or text prompts employed, ADTE surpasses the SOTAs on ImageNet and its five variants, achieving the highest average performance across 10 cross-domain benchmarks.
