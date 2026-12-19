# 15 · NISP · Related Work

[原稿 PDF](../papers/15-NISP.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** Test-Time Adaptation (TTA) aims to address performance degradation caused by the distribution shifts.
**1.2 · p.2** Traditional TTA methods adapt models to target domains via self-supervised objectives, such as entropy minimization [Niu et al., 2022; Wu et al., 2025], or updating internal normalization statistics [Schneider et al., 2020; Yuan et al., 2023; Lim et al., 2023].
**1.3 · p.2** Recent studies have exploited the zero-shot generalization of VLMs for TTA, like TPT [Shu et al., 2022], DiffTPT [Feng et al., 2023], and TDA [Karmanov et al., 2024], which facilitate online calibration via prompt optimization or key-value caching.
**1.4 · p.2** However, these methods overlook the presence of OOD samples in open-world deployments, which gives rise to the open-set TTA (OSTTA) challenge.
**1.5 · p.2** While approaches such as SoTTA [Gong et al., 2023], UniEnt [Gao et al., 2024] and AEO [Dong et al., 2025] incorporate OOD detection into TTA, they do not leverage the VLMs for adaptation.
**1.6 · p.2** Prior work, such as AdaND [Cao et al., 2025], utilizes VLMs to generate pseudo-labels, updating only the OOD detector at test time with BCE loss.
**1.7 · p.2** Yet, without addressing the inherent noise in pseudo-labels, the model could overfit to erroneous signals during adaptation.

## Paragraph 2

**2.1 · p.2** Pretrained vision-language models (VLMs) typically consist of image and text encoders, which are jointly trained on billions of image-text pairs to align cross-modal representations.
**2.2 · p.2** For instance, ALIGN [Jia et al., 2021] leverages a trillion-scale noisy web dataset to improve alignment precision and scalability.
**2.3 · p.2** CLIP [Radford et al., 2021] establishes a standardized contrastive pretraining framework using templated text prompts and four million image-text pairs, setting a new paradigm for zero-shot transfer tasks.
**2.4 · p.2** BLIP [Li et al., 2023a] introduces cross-modal attention into the contrastive loss and combines generative and discriminative objectives, enhancing fine-grained semantic understanding and generation.
**2.5 · p.2** EVA-CLIP [Sun et al., 2023] augments the CLIP architecture with a more powerful visual backbone and richer pretraining goals, employing LAMB [You et al., 2020] optimization to reduce computational overhead while boosting downstream task performance.
**2.6 · p.2** Empowered by large-scale pretraining data and contrastive learning, VLMs exhibit exceptional zero-shot generalization capacities.
