# 05 · PAF · Experiments

[原稿 PDF](../papers/05-PAF.pdf) · [全部论文](../README.md)

Source pages　[p. 5](experiments-p5.webp) · [p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp) · [p. 8](experiments-p8.webp)

图表　[p. 6　表 1、表 2](experiments-p6.webp) · [p. 7　表 3、表 4、表 5](experiments-p7.webp) · [p. 8　表 6、图 3、图 4](experiments-p8.webp)

Paragraph → page　1 → 5,6 / 2 → 6 / 3 → 6 / 4 → 7 / 5 → 7 / 6 → 7 / 7 → 7 / 8 → 7,8 / 9 → 8 / 10 → 8 / 11 → 8 / 12 → 8 / 13 → 8 / 14 → 8

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.5** We evaluated our approach in the following two complementary settings: internal OOD scenario and external OOD scenario.
**1.2 · p.5** For internal OOD scenario, following Ma et al. [25], we draw OOD samples from the same dataset but from categories not seen during training.
**1.3 · p.5** We fix the number of labeled and unlabeled images and vary the mismatch ratios, defined as the proportion of OOD samples in the unlabeled data.
**1.4 · p.5** For example, a mismatch ratio of 0.3 means 30% of the unlabeled data are OOD samples.

## Paragraph 1 · from 1.6

**1.6 · p.6** For external OOD scenario, following the setup in T2T [15], we select all classes of CIFAR-10 as ID classes and externally introduce two real-world OOD datasets (TinyImageNet and LSUN [43]) and two synthetic OOD datasets (Gaussian Noise and Uniform Noise) [15].

## Paragraph 2 · from 2.2

**2.2 · p.6** For CIFAR-10, CIFAR-100, and TinyImageNet, WideResNet28-2 [46] is used as the backbone network.
**2.3 · p.6** We optimize the network using SGD with an initial learning rate of 0.03 and a momentum of 0.9.
**2.4 · p.6** We set the batch size of labeled and unlabeled samples as 64 and 128 respectively.
**2.5 · p.6** For our method, the first stage costs 50,000 iterations, and the second stage costs 200,000 iterations.

## Paragraph 4 · from 4.1

**4.1 · p.7** We evaluate our approach under the internal OOD scenario, and the results are summarized in Table 1.
**4.2 · p.7** Our method consistently outperforms state-of-the-art approaches across all datasets, underscoring the effectiveness of the perturbation-aware filtering strategy.
**4.3 · p.7** Table 2 further shows that PAF achieves the best AUC on all four datasets, with larger improvements on CIFAR-100 and TinyImageNet, suggesting that PAF provides a more reliable OOD filtering signal when the separation task is harder.
**4.4 · p.7** The results on CIFAR-10 combined with external OOD datasets are summarized in Table 3.

## Paragraph 5 · from 5.1

**5.1 · p.7** Additionally, we integrate PAF into CFSG-CLIP [22], a recent CLIP-driven framework for fine-grained OSSL.
**5.2 · p.7** As shown in Table 4, incorporating our approach into CFSG-CLIP consistently improves seen-class accuracy on CUB-200-2011 [34].

## Paragraph 7 · from 7.1

**7.1 · p.7** As shown in Table 5, removing the PAF strategy significantly decreases the model’s seen-class accuracy.
**7.2 · p.7** To further demonstrate the advantage of our filtering strategy, we compare it with confidence-based filtering [48], which instead relies on the stability of maximum confidence scores under input perturbations.
**7.3 · p.7** PAF achieves consistently higher accuracy and AUC than confidence-based filtering mechanism, as shown in Table 5.
**7.4 · p.7** We additionally evaluate the ID sample retention rate and the OOD sample filtering rate of the two filtering mechanisms.
**7.5 · p.7** Figure 3(a) shows that our method consistently retains a higher percentage of ID samples than confidence-based filtering.

## Paragraph 8 · from 8.1

**8.1 · p.7** Removal of the separate projection head leads to a significant performance drop (nearly 16%).
**8.2 · p.7** In our experiments, we observed that the representation consistency loss Lcon and self-supervised loss Lrot produce conflicting gradients: the former aligns representations of the same image under perturbations, while the latter separates them into distinct orientation subspaces.

## Paragraph 9 · from 9.1

**9.1 · p.8** We further assess the contribution of the representation consistency loss.
**9.2 · p.8** Removing Lcon leads to a noticeable accuracy degradation (around 3% lower than the full method).

## Paragraph 10 · from 10.1

**10.1 · p.8** As shown in Table 5, removing Lrot causes a clear degradation in both seen-class accuracy and AUC.

## Paragraph 11 · from 11.1

**11.1 · p.8** We analyze the sensitivity of our method to two critical factors: (i) the number of perturbation trials Ka for estimating representation instability, and (ii) the thresholding method that determines which unlabeled samples are retained as pseudo-ID.

## Paragraph 13 · from 13.4

**13.4 · p.8** In contrast, fixed or percentile thresholds exhibit more abrupt performance degradation, as illustrated in Figure 4(c), since they fail to adapt to the evolving score distribution during training.

## Paragraph 14 · from 14.1

**14.1 · p.8** Table 6 reports the training time and peak GPU memory measured under identical settings.
