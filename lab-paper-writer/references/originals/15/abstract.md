# 15 · NISP · Abstract

[原稿 PDF](../papers/15-NISP.pdf) · [全部论文](../README.md)

## Paragraph 1

**1 · p.1** Unlike test-time adaptation (TTA), open-set TTA (OSTTA) aims to robustly adapt to in-distribution (ID) domain shifts while suppressing the detrimental impact of out-of-distribution (OOD) samples encountered at test time.
**2 · p.1** To this end, we propose a novel OSTTA approach named Noise-Immune Self-Purification (NISP).
**3 · p.1** By exploiting the zero-shot priors of pre-trained vision-language models (VLMs), NISP advances from coarse pseudo-labeling to fine-grained, noise-resilient adaptation.
**4 · p.1** Technically, we first introduce a dual-cluster Bayesian Gaussian mixture model to fit VLMs-derived scores, achieving coarse pseudo-ID/OOD separation via posterior-risk thresholding.
**5 · p.1** Subsequently, NISP constructs a noise-immune fine-grained adaptation where the adapter enforces consensus-discrepancy constraints to refine coarse pseudo-labels and suppress noise propagation.
**6 · p.1** We then devise the Jaccard Consistency Score for OOD discrimination.
**7 · p.1** Overall the coarse-to-fine pipeline enables rigorous self-purification and robust online adaptation.
**8 · p.1** Theoretically we show that consensus-discrepancy losses mitigate the deleterious effects of noise.
**9 · p.1** Empirically, NISP achieves state-of-the-art results across multiple OSTTA benchmarks, validating its efficacy.
