# 17 · ITP · Experiments

[原稿 PDF](../papers/17-ITP.pdf) · [全部论文](../README.md)

Source pages　[p. 5](experiments-p5.webp) · [p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp)

图表　[p. 5　表 1](experiments-p5.webp) · [p. 6　表 2、表 3、表 4](experiments-p6.webp) · [p. 7　表 5、表 6、图 4](experiments-p7.webp)

Paragraph → page　1 → 5 / 2 → 5 / 3 → 5 / 4 → 5 / 5 → 5 / 6 → 5 / 7 → 6 / 8 → 6 / 9 → 6 / 10 → 6,7 / 11 → 7 / 12 → 7 / 13 → 7 / 14 → 7

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 2 · from 2.1

**2.1 · p.5** In line with other OOD literature (Sun and Li 2022), we evaluate our methods both on the small-scale CIFAR benchmarks and the large-scale ImageNet benchmark.
**2.2 · p.5** Moreover, we provide a further evaluation of our proposal on the OpenOOD v1.5 benchmark (Zhang et al. 2023) in the appendix.

## Paragraph 3 · from 3.1

**3.1 · p.5** We use CIFAR-10 and CIFAR-100 (Krizhevsky 2009) as ID datasets and consider six OOD datasets: SVHN (Netzer et al. 2011), Textures (Cimpoi et al. 2014), iSUN (Xu et al. 2015), LSUN-Resize (Yu et al. 2015), LSUN-Crop (Yu et al. 2015), and Places365 (Zhou et al. 2018).

## Paragraph 4 · from 4.1

**4.1 · p.5** For the large-scale ImageNet experiments, we use the ImageNet-1k as the ID dataset and consider (subsets of) iNaturalist (Horn et al. 2018), Places (Zhou et al. 2018), SUN (Xiao et al. 2010), and Textures (Cimpoi et al. 2014) with non-overlapping categories from ImageNet-1k as OOD datasets.

## Paragraph 5 · from 5.1

**5.1 · p.5** We compare ITP with the most competitive OOD detection methods: MSP (Hendrycks and Gimpel 2017), Energy (Liu et al. 2020), ODIN (Liang, Li, and Srikant 2018), ReAct (Sun, Guo, and Li 2021), DICE (Sun and Li 2022), LINe (Ahn, Park, and Kim 2023), OPNP (Chen et al. 2023), and LAPS (He et al. 2024).
**5.2 · p.5** Moreover, to align with standard sparsification practices, we also report the results of a comparison with ReAct (e.g., ITP + ReAct).
**5.3 · p.5** In particular, LINe integrates ReAct within its framework, which we refer to as “LINE (w/ ReAct)” in the table.

## Paragraph 6 · from 6.1

**6.1 · p.5** We adopt two threshold-free metrics for evaluation.
**6.2 · p.5** FPR95: the false positive rate of OOD data at 95% true positive rate of ID data.

## Paragraph 7 · from 7.1

**7.1 · p.6** In this section, we report the performance of our ITP on commonly used CIFAR benchmarks and the more realistic and challenging ImageNet benchmark.

## Paragraph 8 · from 8.1

**8.1 · p.6** For the CIFAR benchmarks, Table 1 lays out the performance of OOD detection on the CIFAR-10 and CIFAR-100, respectively.
**8.2 · p.6** As we can see, the proposed ITP outperforms all baselines considered and achieves state-of-the-art performance.
**8.3 · p.6** In CIFAR-100, ITP reduces FPR95 by 33.42% compared to the energy baseline, showing the effectiveness of our proposal with the same OOD scoring function.

## Paragraph 9 · from 9.1

**9.1 · p.6** For the large-scale ImageNet benchmark, Table 2 reports detailed performances for each OOD dataset and the average over the four datasets.
**9.2 · p.6** Our proposed method, ITP, outperforms recent approaches such as DICE, OPNP, and LAPS, achieving the best performance among the baseline methods with an FPR95 of 22.51%.
**9.3 · p.6** Moreover, the combination of ITP and ReAct outperforms recent approaches DICE + ReAct, OPNP + ReAct, and LINe.

## Paragraph 10 · from 10.1

**10.1 · p.6** To fully demonstrate the impact of different granularity pruning strategies in ITP, we conduct a comprehensive empirical analysis on CIFAR-10, CIFAR-100, and ImageNet-1k, and report the results in Table 3.
**10.2 · p.6** As shown in the table, both FTP and CRP improve performance, and ITP further markedly boosts OOD detection performance by integrating these two coarse-grained and fine-grained pruning strategies.
**10.3 · p.6** However, the improvement of FTP on ResNet-50 is less pronounced, likely due to its larger feature space (2048 dimensions) compared to DenseNet-101 (342 dimensions).

## Paragraph 10 · from 10.5

**10.5 · p.7** The significant improvement observed when FTP is applied after noise removal with CRP supports this explanation.

## Paragraph 12 · from 12.1

**12.1 · p.7** In Figure 4, we show the effect of utilizing different numbers of training samples to estimate the parameter contribution distribution.
**12.2 · p.7** Remarkably, even with just two samples per class, ITP can significantly improve OOD detection performance, resulting in a drastic 29.48% reduction in FPR95 compared to the energy baseline (without pruning).
**12.3 · p.7** Furthermore, empirical evidence suggests that using only 30 samples per class can yield performance nearly equivalent to that achieved with the full dataset.

## Paragraph 13 · from 13.1

**13.1 · p.7** Table 5 compares the preprocessing overhead of ITP with the most competitive weight sparsification methods: LINe and OPNP.
**13.2 · p.7** In contrast to ITP, both LINe (Ahn, Park, and Kim 2023) and OPNP (Chen et al. 2023) require additional backpropagation to compute gradient information and lack support for batch processing.
**13.3 · p.7** The results indicate that our proposal demonstrates a significant advantage in terms of preprocessing overhead.
**13.4 · p.7** Notably, with only 30 samples per class, we can further substantially reduce the overhead while maintaining comparable performance (see Figure 4).

## Paragraph 14 · from 14.1

**14.1 · p.7** Table 6 presents the OOD detection performance of ITP using various OOD scoring methods, including MSP (Hendrycks and Gimpel 2017), ODIN (Liang, Li, and Srikant 2018), GradNorm (Huang, Geng, and Li 2021), MLS (Hendrycks et al. 2022), and Energy (Liu et al. 2020).
**14.2 · p.7** Our ITP consistently improves FPR95 and AUROC across different OOD scores.
**14.3 · p.7** In particular, ITP can effectively complement gradient-based methods such as GradNorm.
