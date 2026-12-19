# 15 · NISP · Introduction

[原稿 PDF](../papers/15-NISP.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** Despite the remarkable generalization of deep learning models, they still suffer performance degradation when encountering distribution shifts during testing.
**1.2 · p.1** Test-time adaptation (TTA) has been introduced to mitigate this issues [Shu et al., 2022; Ma et al., 2023; Jia et al., 2024].
**1.3 · p.1** Nevertheless, TTA is vulnerable in open-world scenarios, where out-of-distribution (OOD) samples bias the optimization direction, thereby undermining the discriminability of known classes [Li et al., 2023b; Yang et al., 2024].
**1.4 · p.1** This motivates the open-set TTA (OSTTA) challenge, which aims to robustly adapt to in-distribution (ID) shifts while mitigating the detrimental impact of OOD samples [Gao et al., 2024; Yang and Xu, 2025; Dong et al., 2025; Zhao et al., 2025].

## Paragraph 2

**2.1 · p.1** To tackle the OSTTA challenge, existing methods typically adopt a filtering-then-adaptation paradigm, i.e., Figure 1(a): thresholding OOD scores to generate pseudo-labels, and then supervising the model via discriminative losses.
**2.2 · p.1** State-of-the-art (SOTA) approaches like AdaND [Cao et al., 2025] and Open-IRT [Peng et al., 2025] enhance this pipeline by leveraging vision-language models’ (VLMs) zero-shot generalization [Chao et al., 2025] to derive OOD scores.
**2.3 · p.1** However, their thresholding schemes rely on idealized priors (e.g., balanced bimodality) that fail under complex real-world distributions, leading to erroneous pseudo-labeling.
**2.4 · p.1** Figure 1(b) reveals that AdaND fails to maintain robust OOD filtering across diverse evaluation datasets.
**2.5 · p.1** Crucially, this filtering failure triggers a cascading error accumulation.
**2.6 · p.1** Instead of rejecting noise, the model is compelled to overfit to the mislabeled samples during updates, distorting learned decision boundaries [Wang et al., 2019; Zhang et al., 2023].
**2.7 · p.1–2** This results in the catastrophic collapse observed in Figure 1(c): performance degrades severely after an initial transient peak as noise dominates the adaptation process, highlighting the inability to sustain robustness.

## Paragraph 3

**3.1 · p.2** Motivated by these limitations, we propose a novel OSTTA framework named Noise-Immune Self-Purification (NISP) that implements self-purification of OOD samples to safeguard adaptation quality.
**3.2 · p.2** First, we propose a dual-cluster Bayesian Gaussian mixture model (BGMM) with posterior-risk thresholding to extract high-fidelity pseudo-labels.
**3.3 · p.2** As illustrated in Figure 1(b), our strategy yields superior pseudo-label accuracy and maintains exceptional robustness regardless of the dataset variations.
**3.4 · p.2** Second, we develop a noise-resilient adaptation governed by consensus-discrepancy constraints to refine coarse pseudo-labels.
**3.5 · p.2** The synergistic regularization effectively mitigates noise interference from pseudo-labels and prevents error accumulation.
**3.6 · p.2** Capitalizing on this adaptation dynamic, we derive the Jaccard Consistency Score (JCS) to enable precise test-time OOD discrimination.
**3.7 · p.2** As evidenced in Figure 1(c), NISP exhibits a sustained performance trajectory: ascending and then stabilizing, validating its efficacy in noise-robust adaptation.
**3.8 · p.2** Furthermore, theoretical analysis substantiates that the collaborative optimization of consensus and discrepancy objectives can significantly reduce the deleterious impact of pseudo-label noise, thereby enhancing the robustness of the model in open-world scenarios.

## Paragraph 4

**4.1 · p.2** The contributions of this work are summarized as follows:

## Paragraph 5

**5.1 · p.2** Technically, we propose NISP, a coarse-to-fine self-purification framework that leverages VLMs to safeguard adaptation against open-set noise.

## Paragraph 6

**6.1 · p.2** Theoretically, we prove that our optimization objective provides an upper-bound on Bayes risk under noisy supervision, ensuring rigorous denoising adaptation.

## Paragraph 7

**7.1 · p.2** Empirically, NISP attains state-of-the-art (SOTA) performance across multiple OSTTA benchmarks, validating its efficacy in open-world settings.
