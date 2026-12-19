# 05 · PAF · Introduction

[原稿 PDF](../papers/05-PAF.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** Semi-supervised learning (SSL) leverages both labeled and unlabeled data to alleviate the labeling cost while achieving comparable performance to fully supervised methods [6, 31, 50].
**1.2 · p.1** Traditional SSL techniques typically assume that the labeled and unlabeled datasets share identical class distributions [31].
**1.3 · p.1** However, such assumptions rarely hold in practice, as real-world unlabeled datasets frequently contain samples belonging to previously unseen classes [23], termed out-of-distribution (OOD) samples [40].
**1.4 · p.1** The presence of OOD data within unlabeled datasets severely hinders the reliability of pseudo-label generation and subsequently disrupts the model’s decision boundary [49].
**1.5 · p.1** Consequently, accurately distinguishing in-distribution (ID) data from OOD data becomes a critical and challenging task in open-set semi-supervised learning (OSSL) [10].

## Paragraph 2

**2.1 · p.1** Despite the progress of OSSL, effectively identifying OOD samples from unlabeled data remains a significant challenge.
**2.2 · p.1** Recent approaches have proposed various strategies to tackle this problem.
**2.3 · p.1** Some methods combine consistency regularization with one-vs-all decision boundaries to separate OOD and ID samples [29].
**2.4 · p.1** Others augment the label space with an explicit “unknown” class, allowing OOD inputs to be absorbed by the extra category [17, 25].
**2.5 · p.1** Meanwhile, uncertainty-based approaches further leverage evidential or Bayesian modeling to detect OOD data by assigning low-confidence samples to the unknown set [16, 45].
**2.6 · p.1** These methods have demonstrated efficacy under constrained settings, yet they suffer from an inherent limitation: they fail to exploit the distinct sensitivities of ID and OOD samples when the input is perturbed.

## Paragraph 3

**3.1 · p.1** Recent literature [48] introduces a phenomenon of confidence mutation, showing that the maximum softmax probability of the OOD samples significantly fluctuates under semantic-preserving perturbations, while the ID samples remain relatively stable.
**3.2 · p.1–2** However, directly measuring confidence level changes alone may not fully capture subtle representation variations, as confidence is essentially a shallow reflection of deeper representation instability.
**3.3 · p.2** A small representation change guarantees a small confidence change, but the reverse is not guaranteed.
**3.4 · p.2** To gain deeper insights into this problem, we conduct a preliminary experiment by examining the behavior of model predictions and internal representations under different input perturbations.
**3.5 · p.2** As shown in Figure 1, confidence mutation yields weaker ID/OOD separability, as reflected in a lower separation score.
**3.6 · p.2** In contrast, representation instability produces a clearer separation between ID and OOD samples, achieving a much higher separation score.
**3.7 · p.2** These results indicate that representation instability serves as a stronger and more discriminative signal for OOD detection.

## Paragraph 4

**4.1 · p.2** Inspired by this empirical observation, we propose a novel and dynamic filtering strategy, termed Perturbation-Aware Filtering (PAF), which exploits representation-level instability under diverse perturbations to reliably separate ID from OOD samples.
**4.2 · p.2** Furthermore, we theoretically analyze the underlying cause of the distinct sensitivities in ID and OOD samples, and demonstrate that representation-level instability provides a stronger filtering signal than confidence mutation.

## Paragraph 5

**5.1 · p.2** Our training pipeline comprises two stages.
**5.2 · p.2** In the first stage, we explicitly strengthen the semantic stability of labeled data representations against common perturbations by enforcing representation consistency across multiple augmented views.
**5.3 · p.2** This consistency regularization encourages the model to preserve essential semantic information under input perturbations, a critical property leveraged by our subsequent PAF strategy.
**5.4 · p.2** In the second stage, we deploy the PAF mechanism to dynamically filter OOD samples from the unlabeled data based on measured representation instability.
**5.5 · p.2** Only samples exhibiting low perturbation-induced variations are retained to be jointly trained with labeled data.
**5.6 · p.2** Extensive experimental evaluations across standard OSSL benchmarks demonstrate the effectiveness of our proposed method.
**5.7 · p.2** In summary, our main contributions are as follows:

## Paragraph 6

**6.1 · p.2** We propose a novel Perturbation-Aware Filtering (PAF) approach, which dynamically identifies OOD samples by measuring representation instability under semantic-preserving perturbations.

## Paragraph 7

**7.1 · p.2** We design a two-stage training framework to tailor PAF to the OSSL scenario, which effectively incorporates limited labeled data and abundant unlabeled data, enhancing the efficacy of PAF.

## Paragraph 8

**8.1 · p.2** We provide a theoretical justification of the sensitivity gap between ID and OOD samples under perturbations, characterizing its relationship with the decision margin from a Lipschitz-margin perspective.

## Paragraph 9

**9.1 · p.2** Comprehensive empirical results demonstrate that our approach achieves superior performance over existing state-of-the-art methods on widely-used OSSL benchmarks.
