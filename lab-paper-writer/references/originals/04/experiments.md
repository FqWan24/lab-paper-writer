# 04 · ANGA · Experiments

[原稿 PDF](../papers/04-ANGA.pdf) · [全部论文](../README.md)

Source pages　[p. 5](experiments-p5.webp) · [p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp) · [p. 8](experiments-p8.webp)

图表　[p. 6　表 1](experiments-p6.webp) · [p. 7　表 2、图 3](experiments-p7.webp) · [p. 8　图 4、图 5、图 6、图 7](experiments-p8.webp)

Paragraph → page　1 → 5 / 2 → 5 / 3 → 5 / 4 → 6 / 5 → 6 / 6 → 6 / 7 → 6 / 8 → 6 / 9 → 6 / 10 → 6,7 / 11 → 7 / 12 → 7 / 13 → 7 / 14 → 7,8 / 15 → 8 / 16 → 8

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.5** In this section, we present comprehensive experiments on three datasets to compare ANGA with SOTA baselines.

## Paragraph 4 · from 4.1

**4.1 · p.6** Following [11, 15, 16], we adopt AU-ROC, F1-Micro, and accuracy (ACC) as evaluation metrics.
**4.2 · p.6** AUROC measures a model’s ability to distinguish positive from negative samples.

## Paragraph 6 · from 6.1

**6.1 · p.6** Following [11, 15, 16], we adopt the pre-trained ViLT [14] as the backbone.

## Paragraph 7 · from 7.1

**7.1 · p.6** We conduct comprehensive comparisons to evaluate the effectiveness of ANGA in addressing the incomplete MML problem.

## Paragraph 8 · from 8.1

**8.1 · p.6** Firstly, both modality-invariant learning and VLP-based methods achieve competitive results but still fall short of ANGA due to their inherent limitations.
**8.2 · p.6** For instance, modality-invariant methods tend to overemphasize shared representations while overlooking modality-specific information, which ultimately weakens discriminative performance.
**8.3 · p.6** In contrast, VLP-based methods generally outperform the vanilla Transformer (i.e., ViLT [14]), verifying the benefit of prompt learning in improving model robustness.

## Paragraph 9 · from 9.1

**9.1 · p.6** Secondly, modality reconstruction methods typically recover the missing modality through generation [37, 40] or retrieval [15, 47].
**9.2 · p.6** However, these methods often introduce semantic noise, which amplifies optimization drift and results in learning imbalance under high missing rates.

## Paragraph 10 · from 10.2

**10.2 · p.7** In particular, ANGA yields significant improvements on both the HateMemes and Food101 datasets.
**10.3 · p.7** Through gradient alignment, ANGA surpasses the best baseline RAGPT [15] by 4.44%/0.85%/1.65% in AU-ROC and 1.70%/1.05%/1.53% in ACC across text-, image- , and both-missing scenarios, respectively.

## Paragraph 11 · from 11.1

**11.1 · p.7** We conduct ablation studies to verify the effectiveness of each component in ANGA under a 70% text-missing condition.

## Paragraph 11 · from 11.5

**11.5 · p.7** This process alleviates optimization drift caused by semantic noise and helps maintain balanced learning between complete and reconstructed samples.

## Paragraph 13 · from 13.1

**13.1 · p.7** To assess the robustness of ANGA under varying degrees of modality absence, we conduct experiments on the HateMemes dataset across text- and both-missing scenarios.
**13.2 · p.7** We compare ANGA with three representative SOTA baselines: IF-MMIN, MSPs, and RAGPT.
**13.3 · p.7** As shown in Figure 4a and Figure 4b, ANGA consistently outperforms all baselines across a wide range of missing rates, achieving the highest AUROC.
**13.4 · p.7** Figures 4c and 4d further illustrate the relative performance degradation with respect to the complete-modality condition.
**13.5 · p.7** Notably, ANGA exhibits the smallest degradation at every missing rate, demonstrating its strong robustness to incomplete MML.

## Paragraph 14 · from 14.1

**14.1 · p.7** We evaluate the generalizability of ANGA by training with missing ratios ranging from 10% to 50% and testing under a 90% missing rate.
**14.2 · p.7** The experiments are conducted on the HateMemes dataset, comparing ANGA with four SOTA baselines: IF-MMIN, MSPs, AcMAE, and RAGPT.

## Paragraph 15 · from 15.2

**15.2 · p.8** Figure 6a and Figure 6b show the t-SNE [23] distributions of the reconstructed and ground-truth modalities, where 500 testing samples from HateMemes are randomly selected for visualization.

## Paragraph 15 · from 15.4

**15.4 · p.8** Figure 6c and Figure 6d present the t-SNE plots of the final-layer embeddings for three movie genres (Sport, Thriller, and Musical) from the MM-IMDb testing set.

## Paragraph 16 · from 16.1

**16.1 · p.8** We analyze the number of learnable parameters on the HateMemes dataset.
