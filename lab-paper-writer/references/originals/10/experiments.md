# 10 · PSKD · Experiments

[原稿 PDF](../papers/10-PSKD.pdf) · [全部论文](../README.md)

Source pages　[p. 5](experiments-p5.webp) · [p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp) · [p. 8](experiments-p8.webp) · [p. 9](experiments-p9.webp)

图表　[p. 5　图 3、图 4](experiments-p5.webp) · [p. 6　表 1](experiments-p6.webp) · [p. 7　表 2、图 5](experiments-p7.webp) · [p. 8　表 3、表 4、表 5](experiments-p8.webp) · [p. 9　表 6](experiments-p9.webp)

Paragraph → page　1 → 5 / 2 → 5 / 3 → 5 / 4 → 5 / 5 → 5 / 6 → 6 / 7 → 6 / 8 → 6 / 9 → 7 / 10 → 7,8 / 11 → 8 / 12 → 8 / 13 → 8 / 14 → 8 / 15 → 8,9

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 3 · from 3.1

**3.1 · p.5** For small-scale experimental setups, CIFAR-10/100 (Krizhevsky, 2009) is adopted as the ID dataset.
**3.2 · p.5** The near-OOD group contains CIFAR-100/10 and Tiny-ImageNet (Le & Yang, 2015), while the far-OOD group consists of MNIST (Deng, 2012), SVHN (Netzer et al., 2011), Textures (Cimpoi et al., 2014), and Places365 (Zhou et al., 2018).

## Paragraph 4 · from 4.1

**4.1 · p.5** Large-scale experiments are conducted on ImageNet-200, a 200-class subset of ImageNet-1K (Deng et al., 2009), as the ID dataset.
**4.2 · p.5** Evaluations cover near-OOD scenarios, including SSB-hard (Vaze et al., 2022) and NINCO (Bitterwolf et al., 2023), as well as far-OOD scenarios, including iNaturalist (Horn et al., 2018), Textures (Cimpoi et al., 2014), and OpenImage-O (Wang et al., 2022).

## Paragraph 6 · from 6.1

**6.1 · p.6** We compare our proposed method with a suite of competitive baselines, including: (1) OOD scoring methods with vanilla training (using cross-entropy loss): MSP (Hendrycks & Gimpel, 2017), ODIN (Liang et al., 2018), and Energy (Liu et al., 2020); (2) training-time regularization methods without realistic outliers: LogitNorm (Wei et al., 2022), T2Fnorm (Regmi et al., 2024), and SNN (Ghosal et al., 2024); and (3) training-time regularization methods with realistic outliers: OE (Hendrycks et al., 2019), MixOE (Zhang et al., 2023a), and DOE (Wang et al., 2023).

## Paragraph 7 · from 7.1

**7.1 · p.6** In line with OpenOOD (Zhang et al., 2023b), we adopt ResNet-18 (He et al., 2016) as the backbone architecture.

## Paragraph 7 · from 7.3

**7.3 · p.6** The batch size is set to 128 for CIFAR-10/100 and 256 for ImageNet-200.
**7.4 · p.6** For validation, 1000 samples from the official test set are used, while the remainder are for testing.
**7.5 · p.6** The model’s self-selection mechanism is applied after the validation step at the end of each epoch.
**7.6 · p.6** Hyperparameter selection is performed via a grid search using the ID and OOD validation samples from OpenOOD, and the parameters achieving the best AUROC are used for the final test.

## Paragraph 8 · from 8.1

**8.1 · p.6** In this section, we present a comprehensive evaluation of our proposed PSKD method on both small-scale CIFAR benchmarks, detailed in Table 1, and the more realistic and challenging ImageNet benchmark, summarized in Table 2.

## Paragraph 9 · from 9.2

**9.2 · p.7** Appendix B.3 provides the details of various adjustment strategies.
**9.3 · p.7** The results indicate that Const and Exp strategies over-rely on the OOD teacher early in training, preventing the model from effectively learning ID knowledge, thereby constraining the development of OOD discrimination capabilities.
**9.4 · p.7** In contrast, Linear and Cos strategies better promote ID learning and OOD detection, with Cos showing the most pronounced improvements.

## Paragraph 11 · from 11.1

**11.1 · p.8** Figure 5(d) examines the impact of temperature scaling T on the uncertainty-embedded target learning in distillation.

## Paragraph 11 · from 11.3

**11.3 · p.8** In contrast, excessively high temperatures can overly smooth the teacher signals, resulting in a loss of information.
**11.4 · p.8** This undermines the intended purpose and degrades overall performance.

## Paragraph 12 · from 12.1

**12.1 · p.8** In Table 3, we examine the effect of teacher model update intervals on training stability and final performance.
**12.2 · p.8** The results demonstrate that PSKD maintains stable training dynamics across a range of update settings.
**12.3 · p.8** Notably, appropriately increasing the update frequency can enhance OOD detection performance by providing the model with more frequent guidance.
**12.4 · p.8** This enables the model to better explore and refine its intrinsic OOD detection capacity.

## Paragraph 13 · from 13.1

**13.1 · p.8** To validate the effectiveness of progressive teacher selection, we design another version of the teacher selection strategy: the stationary strategy (PSKD-S), wherein models are sequentially compared in pairs based on the value of A(·) with Equation (6) throughout the training process to identify the one with the best OOD performance.

## Paragraph 14 · from 14.1

**14.1 · p.8** Table 5 examines the generalization performance of PSKD under different OOD scores selected during self-selection and testing time.
**14.2 · p.8** The analysis covers various OOD scoring functions, including logit-based methods like the baseline MSP (Hendrycks & Gimpel, 2017), Energy (Liu et al., 2020), and the feature-based KNN (Sun et al., 2022).
**14.3 · p.8** The results reveal that: (1) Aligning self-selection and test OOD scores (diagonal entries) generally enhances performance.
**14.4 · p.8** Notably, within the same level, superior self-selection OOD scores better guide teacher self-selection.

## Paragraph 15 · from 15.1

**15.1 · p.8** Table 6 explores the effect of different sources of pseudo-outliers for the teacher model self-selection.
**15.2 · p.8** Several cost-effective strategies are considered, including image rotation (Rot) to enhance diversity, image distortion (Dist) through resizing followed by restoration, and the addition of Gaussian noise (Gauss) at varying intensities.
**15.3 · p.8** Specific details are provided in Appendix B.4.
