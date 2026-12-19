# 03 · SPCP · Method

[原稿 PDF](../papers/03-SPCP.pdf) · [全部论文](../README.md)

Source pages　[p. 2](method-p2.webp) · [p. 3](method-p3.webp) · [p. 4](method-p4.webp)

编号公式　[p. 2　式 1、式 2、式 3、式 4、式 5、式 6](method-p2.webp) · [p. 3　式 7、式 8、式 9、式 10、式 11](method-p3.webp)

Paragraph → page　1 → 2 / 2 → 2 / 3 → 2 / 4 → 2 / 5 → 3 / 6 → 3 / 7 → 3 / 8 → 3 / 9 → 3,4

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.2** In this paper, we focus on the setting of K-way image classification.

## Paragraph 2 · from 2.1

**2.1 · p.2** The goal of OOD detection is to determine whether a given input x originates from an irrelevant distribution whose label set does not intersect with Y (Yang et al. 2021).

## Paragraph 2 · from 2.8

**2.8 · p.2** The underlying assumption is that OOD inputs are expected to receive lower scores than ID cases, as they lie outside the training label space.

## Paragraph 3 · from 3.3

**3.3 · p.2** Consistent with prior work (Sun and Li 2022; Chen et al. 2023; Xu and Yang 2025), we primarily focus on the contribution of the parameters that are directly responsible for making predictions, i.e., the classifier weight matrix W.

## Paragraph 4 · from 4.1

**4.1 · p.2** As illustrated in Figure 1, the classifier layer typically relies on sparse contribution patterns when making predictions.
**4.2 · p.2** That is, the model’s decisions are driven by a small subset of parameters that exert disproportionately high influence.
**4.3 · p.2** This brittleness can be exploited by OOD inputs that anomalously trigger these parameters (Nguyen, Yosinski, and Clune 2015; Sun, Guo, and Li 2021), resulting in overconfident predictions.

## Paragraph 6 · from 6.2

**6.2 · p.3** Let C(x) denote the contribution matrix w.r.t. the classifier weights W for a given sample x.

## Paragraph 7 · from 7.1

**7.1 · p.3** SPCP adopts the Energy Score (Liu et al. 2020) as the default OOD scoring function, as it is provably aligned with the input density and generally performs well.

## Paragraph 8 · from 8.1

**8.1 · p.3** SPCP effectively prevents predictions from being dominated by a small subset of classifier’s parameters.

## Paragraph 8 · from 8.3

**8.3 · p.3** Such sparsity causes a small subset of parameters to dominate the prediction disproportionately.

## Paragraph 8 · from 8.5

**8.5 · p.3** This restriction limits their excessive influence on predictions during training and encourages the adoption of relatively denser contribution patterns.

## Paragraph 9 · from 9.1

**9.1 · p.3** SPCP mitigates overconfidence by shaping boundary-oriented dense contribution patterns.
**9.2 · p.3** Due to deep models that may activate neurons even for unfamiliar inputs (Nguyen, Yosinski, and Clune 2015; Sun, Guo, and Li 2021), the behavior of dominant parameters may pose significant risks under sparse contribution patterns.
**9.3 · p.3** Specifically, anomalous triggering of dominant parameters can drive the prediction toward incorrect ID categories with high confidence, resulting in overconfident predictions.
**9.4 · p.3** To address this issue, our proposed SPCP guides the model to learn boundary-oriented dense contribution patterns, thereby enhancing the model’s resilience to anomalous parameter contributions induced by OOD inputs.
