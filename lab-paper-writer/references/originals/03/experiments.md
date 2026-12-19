# 03 · SPCP · Experiments

[原稿 PDF](../papers/03-SPCP.pdf) · [全部论文](../README.md)

Source pages　[p. 4](experiments-p4.webp) · [p. 5](experiments-p5.webp) · [p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp)

图表　[p. 4　表 1、表 2](experiments-p4.webp) · [p. 5　表 3、表 4](experiments-p5.webp) · [p. 6　表 5、图 4](experiments-p6.webp) · [p. 7　表 6、表 7](experiments-p7.webp)

Paragraph → page　1 → 4 / 2 → 4 / 3 → 4 / 4 → 4 / 5 → 4 / 6 → 4,5 / 7 → 5 / 8 → 6 / 9 → 6 / 10 → 6 / 11 → 6 / 12 → 6 / 13 → 6

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 2 · from 2.1

**2.1 · p.4** The setup for the small-scale experiment uses CIFAR-10/100 (Krizhevsky 2009) as the ID dataset.

## Paragraph 4 · from 4.1

**4.1 · p.4** We report the following three widely adopted metrics for comparison: (1) FPR95, the false positive rate of OOD data at a 95% true positive rate of ID data; (2) AUROC, the area under the receiver operating characteristic curve; and (3) ID ACC, the classification accuracy on the ID test set.

## Paragraph 5 · from 5.1

**5.1 · p.4** We compare SPCP with a broad range of competitive baselines: (1) post-hoc methods, including OOD scoring methods: MSP (Hendrycks and Gimpel 2017), Energy (Liu et al. 2020); and network adjustment methods: DICE (Sun and Li 2022), ReAct (Sun, Guo, and Li 2021), ASH (Djurisic et al. 2023), SCALE (Xu et al. 2024); and (2) training-time regularization methods: LogitNorm (Wei et al. 2022), CIDER (Ming et al. 2023), UMAP (Zhu et al. 2023), SNN (Ghosal, Sun, and Li 2024) and T2FNorm (Regmi et al. 2024).

## Paragraph 6 · from 6.2

**6.2 · p.5** Specifically, ResNet-18 (He et al. 2016) is employed as the backbone architecture.

## Paragraph 6 · from 6.4

**6.4 · p.5** The batch size is set to 128 for the CIFAR experiment and 256 for the ImageNet experiment.

## Paragraph 7 · from 7.1

**7.1 · p.5** In this section, we report the performance of SPCP on the CIFAR benchmarks as well as on the more realistic and challenging ImageNet benchmark.
**7.2 · p.5** Specifically, Tables 1 and 2 provide a fine-grained comparison of our SPCP with vanilla training, while Tables 3 and 4 show comparisons with other competitive methods.
**7.3 · p.5** The results reveal that: (1) SPCP boosts OOD detection in nearly all cases while preserving ID performance.

## Paragraph 7 · from 7.8

**7.8 · p.5** It is noteworthy that no single method emerges as the definitive winner on the authoritative OpenOOD benchmark (Zhang et al. 2023b).

## Paragraph 8 · from 8.1

**8.1 · p.6** Table 5 presents an ablation study on the impact of truncating contributions during training and inference.

## Paragraph 10 · from 10.1

**10.1 · p.6** Figure 4b presents an analysis of the effect of the EMA smoothing factor as defined in Eq. (9).

## Paragraph 12 · from 12.1

**12.1 · p.6** In Table 6, we evaluate the generalization of SPCP to different backbones, including the widely used and lightweight ResNet-18 (He et al. 2016), the high-capacity WideResNet-28-10 (Zagoruyko and Komodakis 2016), and the densely connected DenseNet-101 (Huang et al. 2017).
**12.2 · p.6** As shown in the table, our SPCP consistently improves FPR95 and AUROC across both near- and far-OOD scenarios on various backbones, while also preserving ID generalization.

## Paragraph 13 · from 13.1

**13.1 · p.6** To validate the compatibility of our SPCP, we integrate representative OOD detection methods spanning diverse information sources: probability space (MSP (Hendrycks and Gimpel 2017)), logits space (Energy (Liu et al. 2020)), gradient space (GradNorm (Huang, Geng, and Li 2021)), feature space (KNN (Sun et al. 2022)), penultimate activation manipulations (ASH (Djurisic et al. 2023)), and training-time regularization (LogitNorm (Wei et al. 2022)).
