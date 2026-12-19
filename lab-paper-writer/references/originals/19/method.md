# 19 · AUG · Method

[原稿 PDF](../papers/19-AUG.pdf) · [全部论文](../README.md)

Source pages　[p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp) · [p. 6](method-p6.webp)

编号公式　[p. 4　式 1、式 2、式 3、式 4、式 5、式 6](method-p4.webp) · [p. 5　式 7](method-p5.webp) · [p. 6　式 8](method-p6.webp)

Paragraph → page　1 → 3 / 2 → 3 / 3 → 3,4 / 4 → 4 / 5 → 4 / 6 → 4 / 7 → 4 / 8 → 4 / 9 → 5 / 10 → 5 / 11 → 5 / 12 → 5 / 13 → 5 / 14 → 5 / 15 → 6 / 16 → 6

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.3** For simplicity, we use two modalities, i.e., audio and video, for illustration.

## Paragraph 2 · from 2.1

**2.1 · p.3** Assume that we have N data points, each of which has audio and video modalities.

## Paragraph 3 · from 3.2

**3.2 · p.3** With the rapid growth of deep learning, representative MML approaches [33, 42, 12, 28] have adopted deep neural network (DNN) for multimodal learning.
**3.3 · p.3** Following these methods, we also utilize DNN to construct our models.

## Paragraph 4 · from 4.1

**4.1 · p.4** By training the model for each modality based on objective function (1), we can obtain multiple individual classifiers.
**4.2 · p.4** Due to the existence of strong and weak modalities [49], these classifiers exhibit different classification abilities.

## Paragraph 5 · from 5.1

**5.1 · p.4** Concretely, assuming the classification performance of the o-modality requires improvement, we first apply the gradient boosting algorithm to train n classifiers for the o-modality.
**5.2 · p.4** Since feature extraction focuses on common patterns, we set the encoders of all classifiers to be shared.

## Paragraph 5 · from 5.4

**5.4 · p.4** In practice, we adopt multiple fully-connected layers and nonlinear activation rectified linear unit (ReLU) [1] to construct our classification module.
**5.5 · p.4** This module called the configurable classifier, is relatively independent and can be adjusted based on the classification ability.

## Paragraph 6 · from 6.1

**6.1 · p.4** Inspired by gradient boosting [14], the classification ability can be facilitated through minimizing the residual error introduced by previous classifiers.

## Paragraph 6 · from 6.8

**6.8 · p.4** Since we utilize a shared encoder, the encoder will be updated when training the t-th classifier.
**6.9 · p.4** Therefore, other classifiers must be updated simultaneously to prevent performance degradation.

## Paragraph 6 · from 6.12

**6.12 · p.4** Meanwhile, we have to ensure the first t −1 classifiers are well-trained.

## Paragraph 8 · from 8.1

**8.1 · p.4** Unlike traditional gradient boosting [14], our method sustainedly minimizes classification and residual errors by optimizing (5).

## Paragraph 9 · from 9.1

**9.1 · p.5** Thus far, we have defined a configurable classifier module and designed a sustained boosting in multimodal learning to enhance the classification performance of weak modality.
**9.2 · p.5** However, recent studies [35] have shown that differences between modalities evolve dynamically due to imbalance issues in multimodal learning.
**9.3 · p.5** This implies the need to design a strategy for enhancing classification ability that adapts to dynamic changes.
**9.4 · p.5** Hence, we propose an adaptive classifier assignment strategy to adjust the number of the weak classifier.

## Paragraph 10 · from 10.1

**10.1 · p.5** Then, we utilize confident score to monitor the learning status.

## Paragraph 11 · from 11.1

**11.1 · p.5** The confident score reflects the classification ability of the models.

## Paragraph 12 · from 12.1

**12.1 · p.5** Our algorithm is summarized in Algorithm (1).

## Paragraph 13 · from 13.1

**13.1 · p.5** The sustained boosting algorithm is introduced to reduce the loss gap between different modalities.
**13.2 · p.5** In this section, we theoretically analyze its effect on minimizing this gap.

## Paragraph 16 · from 16.1

**16.1 · p.6** The results in Theorem 1 indicate that, by employing the gradient boosting algorithm, the loss gap between modalities converges at a rate of O(1/T).
