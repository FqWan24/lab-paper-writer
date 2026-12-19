# 17 · ITP · Method

[原稿 PDF](../papers/17-ITP.pdf) · [全部论文](../README.md)

Source pages　[p. 2](method-p2.webp) · [p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp)

编号公式　[p. 2　式 1](method-p2.webp) · [p. 3　式 2、式 3、式 4、式 5](method-p3.webp) · [p. 4　式 6、式 7、式 8、式 9、式 10、式 11、式 12](method-p4.webp) · [p. 5　式 13、式 14、式 15](method-p5.webp)

Paragraph → page　1 → 2 / 2 → 2 / 3 → 2,3 / 4 → 3 / 5 → 3 / 6 → 3,4 / 7 → 4 / 8 → 4 / 9 → 4 / 10 → 4 / 11 → 5 / 12 → 5 / 13 → 5

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.2** In this paper, we follow previous work (Yang et al. 2022) and focus on the setting of K-way image classification.

## Paragraph 2 · from 2.1

**2.1 · p.2** Let f be a model pre-trained from D.

## Paragraph 3 · from 3.1

**3.1 · p.2** The goal of OOD detection is to determine whether a test input x is from Pin (ID) or not (OOD).

## Paragraph 3 · from 3.5

**3.5 · p.3** By convention, samples with higher OOD scores are heuristically classified as ID and vice versa.

## Paragraph 4 · from 4.1

**4.1 · p.3** Figure 2 illustrates the overall procedure of our proposal.

## Paragraph 5 · from 5.3

**5.3 · p.3** Previous studies (Zhu et al. 2022) highlight that the features extracted by early layers show similarities between ID and OOD data.
**5.4 · p.3** In contrast, the later layers, particularly the penultimate layer, can extract more separable features.
**5.5 · p.3** In this paper, we primarily focus on the last layer’s model parameters, which significantly impact OOD detection by processing separable features and directly influencing particular class outputs.

## Paragraph 6 · from 6.2

**6.2 · p.3** According to the Equation 5, the parameter Wij is specifically associated with class j.
**6.3 · p.3** To minimize potential bias from including data from other classes, we estimate the contribution distribution of parameter Wij using only the training data for class j.
**6.4 · p.3** Let Dj denote the set of data points belonging to class j.

## Paragraph 7 · from 7.1

**7.1 · p.4** In this section, we introduce two parameter pruning strategies with different levels of granularity used in ITP for post-hoc enhancement in OOD detection: coarse-grained redundancy pruning (Figure 2(2)) and fine-grained test pruning (Figure 2(3)).

## Paragraph 8 · from 8.1

**8.1 · p.4** Coarse-Grained Redundancy Pruning (CRP) remove redundant parameters in the over-parameterized weight space of the model.
**8.2 · p.4** CRP operates at a coarse-grained level by applying a uniform pruning pattern across all test samples.
**8.3 · p.4** Specifically, CRP measures each parameter’s redundancy based on its average contribution to ID prediction.
**8.4 · p.4** Parameters that fall within the lowest p% of average contributions are deemed redundant and pruned.

## Paragraph 9 · from 9.1

**9.1 · p.4** Fine-Grained Test Pruning (FTP) prunes overconfident parameters with anomalously high contributions to ID prediction.
**9.2 · p.4** FTP operates at a fine-grained level by customizing parameter pruning patterns for each test sample at test time.
**9.3 · p.4** Specifically, FTP determines whether the parameter is overconfident by performing a right-tail test based on the Z-score.

## Paragraph 9 · from 9.14

**9.14 · p.4** Through FTP, we can adaptively prevent the abnormal increase in ID confidence caused by anomalously high contributions from overconfident parameters.

## Paragraph 10 · from 10.1

**10.1 · p.4** Both CRP and FTP pruning strategies are designed to remove parameters that negatively impact OOD detection.
**10.2 · p.4** CRP utilizes a fixed, coarse-grained pruning pattern across all test samples to reduce interference from noisy signals.
**10.3 · p.4** FTP applies a customized, fine-grained pruning pattern to overconfident parameters for each test sample, mitigating the risk of overconfident predictions.
**10.4 · p.4** ITP achieves both ways to improve OOD detection.

## Paragraph 12 · from 12.1

**12.1 · p.5** CRP enhances the disparity between the left tail of the OOD score distributions for ID and OOD data.

## Paragraph 12 · from 12.4

**12.4 · p.5** CRP eliminates parameters with the least average contribution to the ID distribution.

## Paragraph 12 · from 12.8

**12.8 · p.5** This improves the differentiation between the left tail of the energy score distributions for ID and OOD data, due to the positive correlation between energy scores and logits.

## Paragraph 13 · from 13.1

**13.1 · p.5** FTP alleviates the overconfidence of OOD data at the right tail of the OOD score distribution.

## Paragraph 13 · from 13.4

**13.4 · p.5** Since parameter contributions directly determine the energy score, the left skewness of the energy score distribution will also increase accordingly.
**13.5 · p.5** This helps reduce the risk of parameters being overly confident when handling OOD data.
