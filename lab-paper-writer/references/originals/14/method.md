# 14 · IPRM · Method

[原稿 PDF](../papers/14-IPRM.pdf) · [全部论文](../README.md)

Source pages　[p. 2](method-p2.webp) · [p. 3](method-p3.webp) · [p. 4](method-p4.webp)

编号公式　[p. 3　式 1、式 2](method-p3.webp) · [p. 4　式 3、式 4](method-p4.webp)

Paragraph → page　1 → 2 / 2 → 3 / 3 → 3 / 4 → 3 / 5 → 3 / 6 → 3 / 7 → 3 / 8 → 3 / 9 → 3 / 10 → 3 / 11 → 3 / 12 → 3 / 13 → 3 / 14 → 3 / 15 → 4 / 16 → 4 / 17 → 4 / 18 → 4 / 19 → 4 / 20 → 4

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.2** Without loss of generality, we use audio and video modalities as illustrative examples.
**1.2 · p.2** Notably, IPRM can be readily extended to scenarios involving more than two modalities.

## Paragraph 2 · from 2.1

**2.1 · p.3** Multimodal learning aims to train a model that maps data points into label space, and approximates its label as accurately as possible.
**2.2 · p.3** In deep learning-based multimodal learning, deep neural networks serve as the foundational components of the model.

## Paragraph 3 · from 3.1

**3.1 · p.3** Following [Fan et al., 2023] and [Wei and Hu, 2024], we consider to minimize both unimodal and multimodal losses.
**3.2 · p.3** Hence, we define the classifiers for unimodal and multimodal branches as ha, hv and h, respectively.

## Paragraph 7 · from 7.1

**7.1 · p.3** The architecture of IPRM is presented in Figure 1.
**7.2 · p.3** We first introduce geodesic multimodal mixup to bridge the fusion representation.
**7.3 · p.3** Then, we design a two-pass forward strategy to probe the strength of modality imbalance first and then perform rebalanced learning.

## Paragraph 8 · from 8.1

**8.1 · p.3** Instead of linear mixup, we utilize geodesic multimodal mixup strategy to construct heterogeneous representations across modalities.

## Paragraph 10 · from 10.1

**10.1 · p.3** After obtaining the fusion representation with geodesic multimodal mixup, we can further feed them into classification networks and calculate the prediction.

## Paragraph 12 · from 12.1

**12.1 · p.3** We then present the two-pass forward strategy in detail.

## Paragraph 13 · from 13.1

**13.1 · p.3** At the t-th iteration, given a batch of data points, we first utilize encoders to extract features.

## Paragraph 14 · from 14.4

**14.4 · p.3** KL divergence quantifies the distance between different distributions.
**14.5 · p.3** A smaller value indicates that the two distributions are closer.
**14.6 · p.3** Therefore, a modality with a large KL divergence is considered a weak modality, and its weight should be reduced during the hybrid enhancement process.
**14.7 · p.3** Conversely, a modality with a small KL divergence is a strong modality, and its weight should be increased.

## Paragraph 19 · from 19.1

**19.1 · p.4** After completing the learning in t-th iteration, we update the initial weights for the next iteration to adjust the intervention intensity between modalities accordingly.

## Paragraph 20 · from 20.1

**20.1 · p.4** Finally, we briefly summarize our algorithm.
**20.2 · p.4** We train the model using the entire training dataset T in a mini-batch style.
**20.3 · p.4** At t-th iteration, we first utilize encoders to extract features.
