# 07 · AOE · Related Work

[原稿 PDF](../papers/07-AOE.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** OOD detection plays a vital role in open-world machine learning by accurately classifying ID samples while identifying OOD samples [1, 20].
**1.2 · p.2** Early post-hoc OOD detection methods [21,22] primarily focus on designing discriminative scoring functions to separate OOD samples at inference time.
**1.3 · p.2** In contrast, training-time regularization methods [12, 23–26] aim to improve OOD detection by designing training strategies that encourage the learning of more discriminative representations.

## Paragraph 2

**2.1 · p.2** Unlike the aforementioned methods, OE-based methods [14] incorporate realistic outliers into OOD detection models to enhance the robustness of decision boundaries.
**2.2 · p.2** OE encourages OOD samples to exhibit a more uniform response during training, thereby reducing model overconfidence [14].
**2.3 · p.2** Building on this idea, MixOE [27] leverages MixUp between ID and OOD samples to synthesize more diverse OOD samples.
**2.4 · p.2** DOE [5] further enhances robustness by generating hard OOD samples through model-driven transformations, enabling more reliable detection.
**2.5 · p.2** DAL [16] synthesizes OOD samples by searching for the worst case within a Wasserstein ball around the OOD distribution, thereby reducing distribution discrepancy.
**2.6 · p.2** OCL [28] explicitly assigns OOD samples to an additional (𝐾+1)-th outlier class.
**2.7 · p.2** By introducing outliers during training, these methods significantly improve OOD detection performance.
**2.8 · p.2** However, these methods typically supervise OOD samples with uniform labels, which inevitably leads to the over-softening effect.

## Paragraph 3

**3.1 · p.2** Since the temperature coefficient controls the sharpness of the softmax output distribution, temperature scaling [29–31] has attracted significant attention.
**3.2 · p.2** As a post-processing calibration technique, temperature scaling is first popularized for model calibration [29].
**3.3 · p.2** Temperature scaling [29] proposes an effective method to rescale the logits using a shared temperature parameter.
**3.4 · p.2** T-CIL [32] optimizes the temperature by minimizing the calibration loss on adversarially perturbed samples, where perturbations are guided by feature-space distances.
**3.5 · p.2** Additionally, temperature scaling has been widely applied in knowledge distillation [30] and contrastive learning [33].
**3.6 · p.2** Inspired by these practices, we incorporate temperature scaling to recalibrate outlier labels.
