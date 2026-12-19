# 16 · IntS² · Method

[原稿 PDF](../papers/16-IntS2.pdf) · [全部论文](../README.md)

Source pages　[p. 2](method-p2.webp) · [p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp)

编号公式　[p. 3　式 1、式 2、式 3、式 4](method-p3.webp) · [p. 4　式 5、式 6、式 7、式 8、式 9、式 10、式 11、式 12](method-p4.webp) · [p. 5　式 13、式 14](method-p5.webp)

Paragraph → page　1 → 2 / 2 → 2,3 / 3 → 3 / 4 → 3 / 5 → 3 / 6 → 3,4 / 7 → 4 / 8 → 4 / 9 → 4 / 10 → 4 / 11 → 4 / 12 → 4 / 13 → 4 / 14 → 4 / 15 → 4 / 16 → 4,5 / 17 → 5

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.2** We consider the exemplar-free CIL setting built upon a pre-trained CLIP backbone.

## Paragraph 2 · from 2.1

**2.1 · p.2** CLIP (Fang et al. 2022) performs classification by matching an input image against the textual prototypes of all observed classes.

## Paragraph 3 · from 3.1

**3.1 · p.3** As illustrated in Figure 2, we propose IntS2.
**3.2 · p.3** The method comprises offline estimation and online integration.

## Paragraph 6 · from 6.1

**6.1 · p.3** Shared knowledge and task-specific knowledge are distinguished by how covariance statistics are maintained across tasks.

## Paragraph 7 · from 7.2

**7.2 · p.4** Since task-wise covariance statistics is poorly conditioned under limited samples, direct whitening amplify estimation noise.

## Paragraph 11 · from 11.1

**11.1 · p.4** During inference, IntS2 exploits shared knowledge to provide global class scores and estimate task relevance, which subsequently guides the adaptive integration of task-specific evidence.

## Paragraph 14 · from 14.4

**14.4 · p.4** Here, ak(x) aggregates the shared responses associated with task k, while pk(x) denotes its normalized relevance.
