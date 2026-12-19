# 08 · ADTE · Abstract

[原稿 PDF](../papers/08-ADTE.pdf) · [全部论文](../README.md)

## Paragraph 1

**1 · p.1** Mainstream Test-Time Adaptation (TTA) methods for adapting vision-language models, e.g., CLIP, typically rely on Shannon Entropy (SE) at test time to measure prediction uncertainty and inconsistency.
**2 · p.1** However, since CLIP has a built-in bias from pretraining on highly imbalanced web-crawled data, SE inevitably results in producing biased estimates of uncertainty entropy.
**3 · p.1** To address this issue, we notably find and demonstrate that Tsallis Entropy (TE), a generalized form of SE, is naturally suited for characterizing biased distributions by introducing a non-extensive parameter q, with the performance of SE serving as a lower bound for TE.
**4 · p.1** Building upon this, we generalize TE into Adaptive Debiasing Tsallis Entropy (ADTE) for TTA, customizing a class-specific parameter qˡ derived by normalizing the estimated label bias from continuously incoming test instances, for each category.
**5 · p.1** This adaptive approach allows ADTE to accurately select high-confidence views and seamlessly integrate with label adjustment strategy to enhance adaptation, without introducing distribution-specific hyperparameter tuning.
**6 · p.1** Besides, our investigation reveals that both TE and ADTE can serve as direct, advanced alternatives to SE in TTA, without any other modifications.
**7 · p.1** Experimental results show that ADTE outperforms state-of-the-art methods on ImageNet and its five variants, and achieves the highest average performance on 10 cross-domain benchmarks, regardless of the model architecture or text prompts used.
