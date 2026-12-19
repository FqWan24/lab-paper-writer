# 05 · PAF · Method

[原稿 PDF](../papers/05-PAF.pdf) · [全部论文](../README.md)

Source pages　[p. 2](method-p2.webp) · [p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp)

编号公式　[p. 3　式 1、式 2、式 3](method-p3.webp) · [p. 4　式 4、式 5、式 6、式 7](method-p4.webp)

Paragraph → page　1 → 2,3 / 2 → 3 / 3 → 3 / 4 → 3 / 5 → 3 / 6 → 3 / 7 → 3 / 8 → 3 / 9 → 3 / 10 → 3,4 / 11 → 4 / 12 → 4 / 13 → 4 / 14 → 4,5 / 15 → 5 / 16 → 5 / 17 → 5 / 18 → 5 / 19 → 5 / 20 → 5 / 21 → 5 / 22 → 5 / 23 → 5

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.3

**1.3 · p.3** Unlike conventional SSL, unlabeled data inherently contain both ID samples and OOD samples.

## Paragraph 2 · from 2.1

**2.1 · p.3** Our approach addresses the OSSL challenge via a two-stage framework that exploits the inherent sensitivity gap between ID and OOD samples under perturbations.
**2.2 · p.3** In the first stage, we strengthen the representation stability of ID samples under perturbations by employing a representation consistency regularization.
**2.3 · p.3** Considering the limitation of labeled data, we simultaneously introduce an auxiliary self-supervised task, to enrich the semantic representation capability of the WideResNet backbone [46].
**2.4 · p.3** In the second stage, we integrate Perturbation-Aware Filtering (PAF) to dynamically partition the unlabeled dataset into ID and OOD subsets based on the representation instability under diverse perturbations.
**2.5 · p.3** For unlabeled data with stable representations, we further employ an instability-weighted pseudo-labeling mechanism, which leverages perturbation stability to regulate the contribution of pseudo-ID samples during training.
**2.6 · p.3** To prevent task interference across learning objectives, we assign dedicated projection modules and classification heads (hereafter referred to as projection heads for simplicity) to the self-supervised and consistency branches, ensuring independent gradient flows.

## Paragraph 3 · from 3.1

**3.1 · p.3** Given an unlabeled sample xu, we apply semantic-preserving perturbation operator A (e.g., weak augmentations such as flipping and mild color jitter) to generate Ka perturbed views, while ensuring the image semantics remain intact.

## Paragraph 3 · from 3.3

**3.3 · p.3** We then compute the corresponding penultimate-layer representations for these perturbed views.

## Paragraph 5 · from 5.1

**5.1 · p.3** Since our PAF strategy distinguishes ID and OOD samples by measuring the instability of the representation under perturbations, it is crucial to learn perturbation-invariant representations.
**5.2 · p.3** To achieve this, we explicitly impose a semantic consistency constraint on the representations extracted by our backbone.

## Paragraph 8 · from 8.1

**8.1 · p.3** By explicitly minimizing this embedding discrepancy, we encourage the learned representations to remain stable under semantic-preserving perturbations.

## Paragraph 9 · from 9.1

**9.1 · p.3** Our PAF approach fundamentally relies on a robust representation extraction backbone capable of distinguishing subtle semantic shifts.
**9.2 · p.3** However, due to limited labeled data in the early stage of training, it is challenging for the backbone to learn sufficiently discriminative representations.
**9.3 · p.3** To overcome this limitation, we introduce an auxiliary self-supervised rotation prediction task [9], which encourages the backbone to learn richer semantic structures.

## Paragraph 12 · from 12.7

**12.7 · p.4** This design tightly couples pseudo-label learning with our representation consistency criterion: samples that are both confident and stable drive the decision boundary, while less stable ones are automatically down-weighted or discarded.

## Paragraph 13 · from 13.1

**13.1 · p.4** In summary, our training process consists of two stages (shown in Algorithm (1)).

## Paragraph 13 · from 13.5

**13.5 · p.4** In the second stage, we incorporate our PAF strategy to separate ID and OOD samples.
**13.6 · p.4** We periodically filter out reliable ID samples and jointly train them with the labeled data.

## Paragraph 14 · from 14.1

**14.1 · p.4** In this section, we present the theoretical basis of our PAF strategy.

## Paragraph 18 · from 18.1

**18.1 · p.5** The proof of Lemma 1 is provided in Supplementary Sec. B.

## Paragraph 20 · from 20.1

**20.1 · p.5** Theorem 1 implies that perturbation-induced prediction variance decays exponentially as the decision margin m(x) increases.
**20.2 · p.5** ID samples with large m(x) are intrinsically stable, whereas OOD or boundary-close samples with small margins remain highly sensitive to perturbations.
**20.3 · p.5** This provides a principled explanation for why OOD samples exhibit higher fluctuation than ID samples under semantic-preserving perturbations.

## Paragraph 22 · from 22.2

**22.2 · p.5** Here we denote x′ as a semantics-preserving perturbed view of x.

## Paragraph 23 · from 23.1

**23.1 · p.5** Hence a small representation change guarantees a small confidence change, but the converse need not hold.
