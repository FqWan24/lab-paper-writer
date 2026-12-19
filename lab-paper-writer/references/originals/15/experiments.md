# 15 · NISP · Experiments

[原稿 PDF](../papers/15-NISP.pdf) · [全部论文](../README.md)

Source pages　[p. 4](experiments-p4.webp) · [p. 5](experiments-p5.webp) · [p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp)

图表　[p. 4　图 3](experiments-p4.webp) · [p. 5　表 1、表 2](experiments-p5.webp) · [p. 6　表 3、表 4、表 5、表 6、图 4](experiments-p6.webp) · [p. 7　图 5、图 6、图 7](experiments-p7.webp)

Paragraph → page　1 → 4 / 2 → 5 / 3 → 5 / 4 → 5,6 / 5 → 6 / 6 → 6 / 7 → 6 / 8 → 7 / 9 → 7 / 10 → 7 / 11 → 7

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.4** Following prior work [Cao et al., 2025], we utilize CIFAR-10/100 [Krizhevsky et al., 2009], CUB-200-2011 [Wah et al., 2011], Food-101 [Bossard et al., 2014], Stanford-Cars [Krause et al., 2013], ImageNet [Deng et al., 2009] and its variants (ImageNet-V2 [Recht et al., 2019], ImageNet-R [Hendrycks et al., 2021], ImageNet-Sketch [Wang et al., 2019]) as ID datasets.

## Paragraph 2 · from 2.1

**2.1 · p.5** We adopt the harmonic mean accuracy (ACCH) as the metric for OSTTA evaluation in VLMs, which is computed over the classification accuracies of ID and OOD samples.
**2.2 · p.5** For OOD detection performance, we employ FPR95 and AUC for evaluation [Cao et al., 2025; Ming et al., 2022].

## Paragraph 3 · from 3.1

**3.1 · p.5** We evaluate ZS-CLIP [Radford et al., 2021], Tent [Wang et al., 2021], SoTTA [Gong et al., 2023], TDA [Karmanov et al., 2024], TPT [Shu et al., 2022] and AdaND [Cao et al., 2025] in the benchmarks.
**3.2 · p.5** In our main experiments, we utilize CLIP [Radford et al., 2021] with a ViT-B/16 [Dosovitskiy, 2020] backbone.
**3.3 · p.5** Moreover, we report our method’s performance across multiple pretrained VLM backbones in Section 4.3.
**3.4 · p.5** The batch size is fixed at 128, ensuring each sample is processed exactly once (one-pass adaptation).
**3.5 · p.5** For the initial 10 steps, we retain predictions from the frozen VLM and derive OOD scores via the MCM detector [Ming et al., 2022].
**3.6 · p.5** The model is updated using the Adam [Kingma, 2014] optimizer with a learning rate of 0.005 and no weight decay.

## Paragraph 4 · from 4.2

**4.2 · p.5** Both standard (e.g., Tent) and VLM-specific TTA methods (e.g., TPT, TDA) struggle to consistently surpass the frozen baseline (ZS-CLIP).

## Paragraph 4 · from 4.8

**4.8 · p.6** NISP’s advantage is most pronounced in challenging, low-accuracy regimes (e.g., ImageNet-K and CUB-200-2011).
**4.9 · p.6** Conversely, on saturated benchmarks (e.g., Food-101) where AdaND already performs well, NISP maintains competitive parity.

## Paragraph 5 · from 5.1

**5.1 · p.6** Table 3 presents an ablation study on ImageNet, evaluating the individual contributions of the thresholding strategy and the noise-resilient adaptation module.
**5.2 · p.6** Excluding the thresholding strategy leads to a noticeable decline in pseudo-label quality, resulting in overall performance degradation.
**5.3 · p.6** More significantly, ablating the noise-resilient module triggers a 12.03% surge in FPR95 and a 3.43% drop in ACCH, primarily due to overfitting on noisy pseudo-labels.

## Paragraph 6 · from 6.1

**6.1 · p.6** Figure 4 visualizes a sensitivity analysis of key hyperparameters on ImageNet.

## Paragraph 6 · from 6.3

**6.3 · p.6** Furthermore, the model exhibits remarkable insensitivity to the number of adapter heads H.

## Paragraph 7 · from 7.1

**7.1 · p.6** Table 4 scrutinizes the architectural scalability of NISP across diverse VLM backbones.
**7.2 · p.6** While EVACLIP establishes a superior baseline due to advanced alignment, incorporating NISP yields universal performance gains regardless of the backbone’s capacity.
**7.3 · p.6** Notably, NISP empowers EVACLIP to achieve peak performance (93.50% Avg AUC and 84.18% Avg ACCH), significantly surpassing its unadapted counterpart.
**7.4 · p.6** This confirms that the performance gains are independent of specific architectural inductive biases.

## Paragraph 8 · from 8.1

**8.1 · p.7** Table 5 presents a comparative analysis of pseudo-label accuracy achieved by different thresholding strategies on the ImageNet.
**8.2 · p.7** MEAN adopts the per-batch average OOD score as the threshold, while AdaND selects the threshold by minimizing intra-cluster score variance.
**8.3 · p.7** In contrast, NISP achieves the highest pseudo-label accuracy across all datasets.
**8.4 · p.7** Figure 5 illustrates threshold placement under various data distributions, including settings with variance imbalance, skewness, and number imbalance.

## Paragraph 9 · from 9.1

**9.1 · p.7** To elucidate the performance degradation observed in AdaND during late-stage adaptation, we analyze the dynamics of pseudo-label optimization.
**9.2 · p.7** As depicted in Figure 6, AdaND initially benefits from clean samples, it progressively succumbs to noise memorization, overfitting incorrect pseudo-labels.
**9.3 · p.7** This leads to a distinct inverse correlation: rising accuracy on noisy samples at the expense of clean accuracy.

## Paragraph 10 · from 10.1

**10.1 · p.7** Table 6 reports computational efficiency analysis on ImageNet.

## Paragraph 10 · from 10.3

**10.3 · p.7** This is attributed to the lightweight nature of our adapter architecture (a simple two-layer MLP).

## Paragraph 11 · from 11.1

**11.1 · p.7** Experiments reveal heterogeneous performance gains across benchmarks: while reducing FPR95 by 11.90% on ImageNet, our method achieves marginal improvements on other datasets with already high pseudo-label fidelity like Food-101.

## Paragraph 11 · from 11.3

**11.3 · p.7** This stems from AdaND’s limited noisy overfitting at high pseudo-label accuracy regimes (e.g., 87.34% on Food-101/SUN), reducing our method’s relative advantage.
