# 07 · AOE · Experiments

[原稿 PDF](../papers/07-AOE.pdf) · [全部论文](../README.md)

Source pages　[p. 5](experiments-p5.webp) · [p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp) · [p. 8](experiments-p8.webp) · [p. 9](experiments-p9.webp)

图表　[p. 5　表 2、表 3](experiments-p5.webp) · [p. 6　表 4](experiments-p6.webp) · [p. 7　表 5、图 3、图 4](experiments-p7.webp) · [p. 8　表 6、表 7、图 5](experiments-p8.webp) · [p. 9　图 6、图 7](experiments-p9.webp)

Paragraph → page　1 → 5 / 2 → 6 / 3 → 6 / 4 → 6 / 5 → 6 / 6 → 6,7 / 7 → 7 / 8 → 7,8 / 9 → 8 / 10 → 8 / 11 → 8 / 12 → 9 / 13 → 9 / 14 → 9 / 15 → 9 / 16 → 9

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.5** To ensure a fair comparison, we follow established protocols and assess our approach on the OpenOODv1.5 benchmark [40].

## Paragraph 2 · from 2.1

**2.1 · p.6** Small-scale evaluations are conducted using CIFAR-10 and CIFAR-100 [41] as in-distribution datasets.
**2.2 · p.6** The near-OOD datasets include CIFAR-100/10 and Tiny ImageNet [42], while the far-OOD datasets comprise MNIST[43], SVHN[44], Textures[45], and Places365 [46].
**2.3 · p.6** In addition, Tiny ImageNet-597 [42], with no category overlap with CIFAR-10/100 or the OOD datasets, is employed as a realistic outlier set following the OpenOOD evaluation protocol.
**2.4 · p.6** For large-scale experiments, ImageNet-200, consisting of 200 categories sampled from ImageNet-1K [47], serves as the in-distribution dataset.
**2.5 · p.6** The near-OOD evaluation utilizes SSB-hard [48] and NINCO [49], whereas the far-OOD evaluation considers iNaturalist [50], Textures [45], and OpenImage-O [51].

## Paragraph 3 · from 3.1

**3.1 · p.6** Toensure fairevaluation, wefollow the standardized OOD detection protocol provided by the OpenOOD benchmark [40].
**3.2 · p.6** ResNet-18 [52] is adopted as the primary backbone.

## Paragraph 3 · from 3.4

**3.4 · p.6** The batch size is set to 128 for CIFAR-10 and -100, and 256 for ImageNet-200.

## Paragraph 5 · from 5.1

**5.1 · p.6** We select three categories of OOD detection methods for experiments: (1) Post-hoc methods, including MSP [1] and Energy [7]; (2) Training-time regularization methods, including LogitNorm [12], T2FNorm [23], UM/UMAP [25], and PSKD [26]; (3) Outlier exposure methods, including OE [14], MixOE [27], DAL [16], DOE [5] and OCL [28].

## Paragraph 6 · from 6.1

**6.1 · p.6** We report the OOD detection performance of AOE and SOTA methods on large-scale datasets in Table 2 and small-scale datasets in Table 4.
**6.2 · p.6** For all methods, the mean performance and standard deviation are computed over multiple independent runs with different random initializations.

## Paragraph 7 · from 7.5

**7.5 · p.7** The results are shown in Fig. 3(a), where “F-0.5” and “F-1.0” denote the fixed-value strategy with different c, “Exp”, “Cos”, and “Linear” respectively denote the exponential scheduling strategy, cosine annealing strategy and linear scheduling strategy.

## Paragraph 8 · from 8.1

**8.1 · p.7** Temperature Tis treated as a learnable parameter.

## Paragraph 8 · from 8.4

**8.4 · p.8** The results reveal that the initial value of T significantly affects the final performance.
**8.5 · p.8** Interestingly, regardless of the initialization, the learned temperature consistently follows a similar trajectory, converging to a range between 1.5 and 2, and then gradually decreasing towards the end of training.

## Paragraph 9 · from 9.1

**9.1 · p.8** We evaluate the impact of a learnable temperature by comparing AOE with alternative pseudo-labeling strategies, including random hard labels, random soft labels, and fixed temperature coefficients.
**9.2 · p.8** The results indicate that AOE’s performance gains do not stem from arbitrary label smoothing, but from preserving relations during calibration.
**9.3 · p.8** As shown in Table 5, random hard and soft labels yield only marginal improvements over standard OE, while fixed-temperature calibration offers moderate gains but suffers from limited robustness.

## Paragraph 10 · from 10.1

**10.1 · p.8** Since our study is orthogonal to the choice of score functions, we investigate the impact of different scoring functions on the final OOD detection performance in this section.
**10.2 · p.8** We report the results on the CIFAR-100 benchmark with various score functions in Table 7.
**10.3 · p.8** We observe that standard OE-based methods exhibit degraded performance when combined with different scoring functions.
**10.4 · p.8** This degradation arises because these methods distort the model’s confidence landscape, resulting in misaligned score distributions at test time.

## Paragraph 11 · from 11.1

**11.1 · p.8** To examine the influence of auxiliary outlier sources, we evaluate two representative sources widely used in OE-based studies, including 300K random images sampled from 80 Million Tiny Images [60] and ImageNet-RC [61].
**11.2 · p.8** As shown in Fig. 7(a), AOE maintains a consistent performance advantage over OE under different auxiliary outlier sources.

## Paragraph 12 · from 12.1

**12.1 · p.9** We further investigate the robustness of AOE to the number of exposed auxiliary outliers.
**12.2 · p.9** Specifically, we randomly discard auxiliary OOD samples according to different mask ratios and compare AOE with OE under the same training protocol.
**12.3 · p.9** As shown in Fig. 7(b), AOE consistently outperforms OE across different numbers of auxiliary outliers.

## Paragraph 13 · from 13.1

**13.1 · p.9** As shown in Table 6, AOE consistently improves over OE across all backbones, with more pronounced gains on far-OOD.
**13.2 · p.9** The improvements are especially significant for ResNet-18, while remaining stable for stronger architectures such as WideResNet and DenseNet.

## Paragraph 14 · from 14.1

**14.1 · p.9** We further present the histograms of OOD scores for our proposed method and the OE baseline for comparison.
**14.2 · p.9** Fig. 4(a) and Fig. 4(b) use CIFAR-10 as the ID dataset and SVHN as the OOD dataset, whereas Fig. 4(c) and Fig. 4(d) use MNIST as the OOD dataset.
**14.3 · p.9** OE assigns uniform targets to OOD samples, enforcing equal class uncertainty and resulting in suppressed the model’s ability to distinguish ambiguous samples and results in overconfident responses.
**14.4 · p.9** Fig. 4 shows substantial overlap between ID and OOD scores, indicating poor separability.
**14.5 · p.9** In contrast, AOE replaces uniform supervision with adaptive pseudo-labels modulated by a learnable temperature, which introduces sample-dependent uncertainty into the training signal.

## Paragraph 15 · from 15.1

**15.1 · p.9** We examine the pseudo-label distributions of several real OOD samples with respect to ID categories to gain deeper insight into the behavior of our method.
**15.2 · p.9** The results are presented in Fig. 6.

## Paragraph 15 · from 15.5

**15.5 · p.9** In contrast, for samples such as “Apron”, the model produces a more uniform distribution over ID categories, reflecting higher uncertainty.

## Paragraph 15 · from 15.7

**15.7 · p.9** Under OE, the attention is often diffuse, reflecting the absence of meaningful guidance from uniform target supervision.

## Paragraph 16 · from 16.1

**16.1 · p.9** To further evaluate the practical efficiency of AOE, we analyze the additional overhead introduced by the proposed objective.
**16.2 · p.9** As defined in Eq. (7), AOE only introduces a learnable temperature Tto recalibrate outlier labels from the original OOD logits.
**16.3 · p.9** This design keeps the model architecture unchanged and reuses the same backbone computation as standard OE.
**16.4 · p.9** The extra training cost mainly comes from temperature scaling and distribution alignment on existing OOD logits, which is minor compared with the standard forward and backward propagation.
