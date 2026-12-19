# 15 · NISP · Method

[原稿 PDF](../papers/15-NISP.pdf) · [全部论文](../README.md)

Source pages　[p. 2](method-p2.webp) · [p. 3](method-p3.webp) · [p. 4](method-p4.webp)

编号公式　[p. 2　式 1](method-p2.webp) · [p. 3　式 2、式 3、式 4、式 5、式 6、式 7](method-p3.webp) · [p. 4　式 8、式 9、式 10、式 11、式 12、式 13、式 14、式 15](method-p4.webp)

Paragraph → page　1 → 2 / 2 → 2 / 3 → 2,3 / 4 → 3 / 5 → 3 / 6 → 3 / 7 → 3 / 8 → 3,4 / 9 → 4 / 10 → 4 / 11 → 4 / 12 → 4 / 13 → 4 / 14 → 4 / 15 → 4 / 16 → 4 / 17 → 4

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.4

**1.4 · p.2** Our objective is to leverage the VLM’s zero-shot generalization to assign each xian OOD score, thereby facilitating precise ID/OOD discrimination.
**1.5 · p.2** Standard VLMs utilize a dual-encoder architecture consisting of an image encoder f(·) and a text encoder g(·).

## Paragraph 2 · from 2.4

**2.4 · p.2** Then, we propose an unsupervised strategy to partition the test data into coarse pseudo-ID/OOD subsets.

## Paragraph 3 · from 3.5

**3.5 · p.3** To ensure computational tractability, we approximate Eq. (2) using a variational truncation bound M.

## Paragraph 4 · from 4.1

**4.1 · p.3** Once the density is modeled, the next objective is to distinguish ID-dominant components from OOD-dominant ones.

## Paragraph 5 · from 5.1

**5.1 · p.3** With the components identified, we determine the optimal decision boundary by leveraging the component-wise posterior probabilities.

## Paragraph 7 · from 7.3

**7.3 · p.3** Subsequently, we introduce a lightweight adapter to perform noise-resilient adaptation, thereby refining the coarse pseudo-labels.

## Paragraph 8 · from 8.1

**8.1 · p.3** The adapter is optimized via a dual-path objective that separately handles pseudo-ID and pseudo-OOD samples.

## Paragraph 9 · from 9.1

**9.1 · p.4** In contrast, pseudo-OOD samples are expected to exhibit prediction disagreement.

## Paragraph 9 · from 9.5

**9.5 · p.4** Gradient flow is selectively activated only when head disagreement falls below the margin, allowing the model to preserve uncertainty on OOD samples.

## Paragraph 10 · from 10.1

**10.1 · p.4** Inspired by this adaptation process, we adopt a novel OOD scoring metric, termed the Jaccard Consistency Score (JCS), to enhance the separation between ID and OOD samples.

## Paragraph 12 · from 12.3

**12.3 · p.4** This metric provides a compact measure of cross-head prediction consistency.
**12.4 · p.4** Higher JCS values indicate strong agreement among heads, which is characteristic of ID samples, while lower values reflect prediction dispersion typical of OOD samples.

## Paragraph 13 · from 13.1

**13.1 · p.4** We theoretically justify the effectiveness of our method in suppressing overfitting to noisy pseudo-labels under test-time adaptation.

## Paragraph 17 · from 17.1

**17.1 · p.4** This behavior arises because the discrepancy loss is inactive for incorrectly assigned pseudo-OOD samples, yielding zero gradients [Li et al., 2025], whereas the consensus loss is activated only when predictions exhibit sufficient disagreement.
