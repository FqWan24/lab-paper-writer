# 12 · BSS · Method

[原稿 PDF](../papers/12-BSS.pdf) · [全部论文](../README.md)

Source pages　[p. 2](method-p2.webp) · [p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp)

编号公式　[p. 3　式 1、式 2、式 3、式 4、式 5](method-p3.webp) · [p. 4　式 6、式 7、式 8、式 9、式 10、式 11](method-p4.webp) · [p. 5　式 12](method-p5.webp)

Paragraph → page　1 → 2 / 2 → 3 / 3 → 3 / 4 → 3 / 5 → 3 / 6 → 3 / 7 → 3 / 8 → 4 / 9 → 4 / 10 → 4 / 11 → 4 / 12 → 4 / 13 → 4 / 14 → 4 / 15 → 4 / 16 → 4 / 17 → 4 / 18 → 4 / 19 → 4,5

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.2** In this section, we present our proposed method in detail.

## Paragraph 2 · from 2.1

**2.1 · p.3** Without loss of generality, we consider a multi-modal sample with u and v modalities.

## Paragraph 3 · from 3.1

**3.1 · p.3** For the MML prediction task, we typically employ deep neural networks to learn feature embeddings of each modality from the original space.

## Paragraph 3 · from 3.6

**3.6 · p.3** After extracting feature embeddings for all modalities, we adopt a fusion function g(·) to fuse them, followed by a classifier (e.g., a fully connected layer) to map the feature embedding to Rc.

## Paragraph 4 · from 4.1

**4.1 · p.3** Considering that MML can benefit from the supervision of unimodal predictions [Zou et al., 2023], we jointly optimize both multi-modal and unimodal objectives.

## Paragraph 6 · from 6.1

**6.1 · p.3** Different modalities exhibit inherent cross-modal correlation, as they describe the same concept via diverse representations, capturing complementary information.
**6.2 · p.3** Although cross-modal correlation can be measured from various aspects, we focus on the most commonly used and critical criterion, i.e., prediction similarity.
**6.3 · p.3** The reason is that prediction similarity directly measures output consistency.

## Paragraph 7 · from 7.1

**7.1 · p.3** While prediction similarity reflects the balance between modalities, it does not verify whether the predictions of each modality are correct.
**7.2 · p.3** In other words, high prediction similarity may still occur even when all modalities produce incorrect predictions.

## Paragraph 8 · from 8.4

**8.4 · p.4** This normalization ensures that both terms lie on a comparable scale.

## Paragraph 10 · from 10.1

**10.1 · p.4** Similar to human education, if teachers impart knowledge all at once, students may become overwhelmed and fail to learn effectively.
**10.2 · p.4** On the other hand, if teachers focus too much on basic knowledge, students may lose motivation.

## Paragraph 11 · from 11.1

**11.1 · p.4** Inspired by curriculum learning [Wang et al., 2022; Soviany et al., 2022], we rank the training samples from balanced to imbalanced according to the defined balance score, and then employ a pace function [Hacohen and Weinshall, 2019] to determine the number of samples included in the training set at each epoch.
**11.2 · p.4** In practice, various pacing functions exist, such as the baby step [Bengio et al., 2009], linear function [Wang et al., 2022], and root function [Platanios et al., 2019].
**11.3 · p.4** However, the impact of existing pacing functions on modality imbalance is not the focus of our work.

## Paragraph 12 · from 12.1

**12.1 · p.4** From Equation 7, the pace function serves as a threshold that progressively expands the sampling space during training.

## Paragraph 12 · from 12.5

**12.5 · p.4** Thus, the heuristic scheduler allows the model to focus on balanced samples during the early training stages and gradually broaden the learning scope by incorporating those imbalanced ones.

## Paragraph 13 · from 13.1

**13.1 · p.4** Despite the simplicity and efficiency of the heuristic scheduler in practice, it has one main limitation: the fixed training sequence is coarse-grained, which may neglect feedback from the current model and potentially lead to inaccurate sample evaluation.
**13.2 · p.4** Therefore, we further propose a learning-based scheduler that flexibly addresses the above limitation.

## Paragraph 14 · from 14.1

**14.1 · p.4** Specifically, we refer to the balance score s(xi) in Equation 6 and update it in a certain epoch interval, using E for short.

## Paragraph 16 · from 16.1

**16.1 · p.4** Finally, in the t-th epoch, each data point xi is sampled with probability p(xi) to construct the current batch data Xbatch, without replacement.

## Paragraph 18 · from 18.1

**18.1 · p.4** Our proposed method aims to address the modality imbalance problem through sequence sampling in a balanced-to-imbalanced learning manner.

## Paragraph 19 · from 19.1

**19.1 · p.4** After training, the learned model can be applied for prediction during the inference stage.
