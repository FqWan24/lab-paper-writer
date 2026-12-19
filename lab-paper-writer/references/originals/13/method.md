# 13 · IGM · Method

[原稿 PDF](../papers/13-IGM.pdf) · [全部论文](../README.md)

Source pages　[p. 2](method-p2.webp) · [p. 3](method-p3.webp) · [p. 4](method-p4.webp)

编号公式　[p. 3　式 1、式 2](method-p3.webp) · [p. 4　式 3、式 4、式 5、式 6、式 7、式 8、式 9](method-p4.webp)

Paragraph → page　1 → 2 / 2 → 2,3 / 3 → 3 / 4 → 3 / 5 → 3 / 6 → 3 / 7 → 3 / 8 → 4 / 9 → 4 / 10 → 4 / 11 → 4 / 12 → 4 / 13 → 4 / 14 → 4 / 15 → 4

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.2** In this paper, we focus on late fusion MML approach which usually adopt a two stream architecture following the setting of [Ye et al., 2018; Liu et al., 2024].
**1.2 · p.2** We present our proposed multimodal representation learning method IGM in detail.
**1.3 · p.2** The whole IGM approach is shown in Figure 2.

## Paragraph 2 · from 2.1

**2.1 · p.2** Assume that we have n data entities for training, each of which contains m modalities.

## Paragraph 3 · from 3.1

**3.1 · p.3** For deep multimodal learning methods [Wang et al., 2020; Peng et al., 2022; Li et al., 2023], different deep neural networks are used as the model to predict categories for each modality.

## Paragraph 3 · from 3.12

**3.12 · p.3** Here, f(·) denotes the late fusion strategy.
**3.13 · p.3** In practice, there exist various late fusion strategies like averaging or weighting.

## Paragraph 4 · from 4.1

**4.1 · p.3** Unlike to most of late fusion approaches, MLA tries to establish the connections between the learning processes in different modalities.
**4.2 · p.3** Specifically, MLA designs an alternating learning paradigm to capture the interaction through orthogonal projection.

## Paragraph 5 · from 5.1

**5.1 · p.3** Flatness and sharpness [Chaudhari et al., 2017; Keskar et al., 2017] are two pivotal properties of loss.
**5.2 · p.3** The change of loss value is relatively smooth in the flat directions.

## Paragraph 6 · from 6.1

**6.1 · p.3** Then, inspired by Adam-NSCL [Wang et al., 2021], we design a singular value decomposition (SVD) based approach to find the flat directions.
**6.2 · p.3** We use the training procedure of k-th and l-th modality to illustrate the flat projection-based gradient modification strategy.
**6.3 · p.3** We utilize the full-connected layer before the classification layer to illustrate the flat direction modification strategy.

## Paragraph 9 · from 9.2

**9.2 · p.4** In other words, the larger the singular value, the smaller the update modification should be in the direction of the singular vector.

## Paragraph 9 · from 9.9

**9.9 · p.4** From Equation (5), we can find that the information of k-th modality is injected into l-th modality.
**9.10 · p.4** Equipped with the flat projection-based gradient modification strategy, we can transfer the original modality information more effectively with less impact.
**9.11 · p.4** From Equation (4), the calculation of gradient modification matrix is independent of the l-th modality.

## Paragraph 10 · from 10.1

**10.1 · p.4** Up to now, we design a novel gradient projection strategy to address the poor plasticity issue.
**10.2 · p.4** Unfortunately, the loss of DNN is usually highly non-convex, i.e., the loss landscape is usually sharp.

## Paragraph 13 · from 13.1

**13.1 · p.4** Since the gradient modification strategy is iterative, the SAM loss also needs to be applied to learning all modalities.

## Paragraph 14 · from 14.1

**14.1 · p.4** The learning algorithm of IGM is summarized in Algorithm 1.

## Paragraph 15 · from 15.1

**15.1 · p.4** Note that the aforementioned discussion is based on the assumption that the architecture of models of different modalities is the same.
