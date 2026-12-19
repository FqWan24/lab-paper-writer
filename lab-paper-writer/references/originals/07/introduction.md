# 07 · AOE · Introduction

[原稿 PDF](../papers/07-AOE.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** Machine learning models are typically predicated on the assumption that the test distribution coincides with that of the training distribution.
**1.2 · p.1** However, this assumption often fails in real-world settings, where models are exposed to out-of-distribution (OOD) samples and suffer significant performance degradation, particularly in safety-critical applications [1–4].
**1.3 · p.1** To address this challenge, OOD detection [1,5,5–7] has emerged as an effective solution.
**1.4 · p.1** It aims to accurately recognize in-distribution (ID) samples while identifying OOD samples [8–10].

## Paragraph 2

**2.1 · p.1** Pioneering works like MSP [1] and Energy [7] are designed to develop score functions that can effectively distinguish OOD samples from ID data.
**2.2 · p.1** Nevertheless, the fixed parameters of these models impose a significant constraint on their adaptability and overall performance.
**2.3 · p.1** To tackle this issue, a variety of training-time regularization methods [11–13] such as LogitNorm [12] have been introduced.
**2.4 · p.1** Training-time regularization methods aim to modify learning strategies so as to enhance the discriminative capacity of learned representations for improved OOD detection.
**2.5 · p.1** Meanwhile, with the aid of additional auxiliary data, outlier exposure (OE)-based methods [5, 14, 15], e.g. OE [14] and DOE [5], facilitate the learning of more robust and generalizable decision boundaries.
**2.6 · p.1** Among existing OOD detection methods, OE-based methods stand out as the most effective approach and consistently achieve superior performance as it leverages surrogate OOD samples during training to help the model distinguish between ID and OOD distributions.

## Paragraph 3

**3.1 · p.1** Despite the effectiveness of OE-based methods, they inevitably disregard the relations of OOD samples with respect to different ID categories, which degrades OOD detection performance.
**3.2 · p.1** We use a toy experiment to illustrate this issue.
**3.3 · p.1** As shown in Fig. 1(a), where ID categories comprise cat, dog, and truck, while the OOD category is the school bus.
**3.4 · p.1** To enlarge the margin between ID and OOD samples, OE-based methods assign uniform labels to OOD samples [14,16], which inevitably gives rise to an over-softening effect, resulting in nearly uniform distances between the model predictions of OOD samples and those of different ID samples.
**3.5 · p.1–2** In particular, OOD samples maintain a smaller distance to semantically irrelevant categories (e.g., Cat) than to the most relevant one (e.g., Truck), as shown in Fig. 1(a) (left).
**3.6 · p.2** Meanwhile, as shown in Theorem 1, disregarding such relations leads to a suboptimal separation bound, thereby degrading OOD detection performance.
**3.7 · p.2** Intuitively, OOD samples often contain semantic information with certain ID categories [17–19].
**3.8 · p.2** A desirable model behavior is therefore to maintain relatively lower distance to the most semantically similar ID category compared with others [12].
**3.9 · p.2** Theorem 2 further shows that preserving relations mitigates the over-softening effect, as shown in Fig. 1(a) (right) and improves OOD detection, which is also observed empirically in Fig. 1(b).

## Paragraph 4

**4.1 · p.2** Building on this insight, we propose Adaptive Confidence OE (AOE), a simple yet effective method that adaptively refines outlier labels via temperature scaling.
**4.2 · p.2** Specifically, AOE employs a learnable temperature to smooth the model predictions for OOD samples and uses the resulting soft targets to supervise OOD training, thereby preserving the relations between OOD samples and ID categories; meanwhile, optimizing the temperature drives these smoothed targets toward a high-entropy distribution.
**4.3 · p.2** To ensure robust convergence, AOE supports both joint optimization of model parameters and temperatures, as well as an alternating optimization strategy that decouples their respective update dynamics.
**4.4 · p.2** Extensive experiments across diverse benchmarks demonstrate that AOE consistently outperforms existing state-of-the-art methods and can be seamlessly integrated with them.

## Paragraph 5

**5.1 · p.2** The contributions of this work are summarized as follows:

## Paragraph 6

**6.1 · p.2** We provide a theoretical analysis showing that the commonly used uniform labeling strategy in OE induces an over-softening effect, which overlooks the intrinsic relationships between OOD samples and ID categories, leading to a suboptimal separation margin.
**6.2 · p.2** We further demonstrate that introducing a temperature parameter T can effectively alleviate this issue.

## Paragraph 7

**7.1 · p.2** Motivated by this analysis, we propose AOE, a simple yet effective method that recalibrates outlier labels via temperature scaling.
**7.2 · p.2** By leveraging temperature-scaled model predictions as soft targets, AOE preserves semantic relationships with ID classes while promoting high-entropy distributions, thereby improving margin separation.

## Paragraph 8

**8.1 · p.2** We conduct extensive experiments on multiple OOD detection benchmarks, demonstrating that AOE consistently improvements over corresponding OE-based methods and achieves robust gains across diverse datasets and model architectures.
