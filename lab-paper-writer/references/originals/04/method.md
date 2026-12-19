# 04 · ANGA · Method

[原稿 PDF](../papers/04-ANGA.pdf) · [全部论文](../README.md)

Source pages　[p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp)

编号公式　[p. 3　式 1、式 2](method-p3.webp) · [p. 4　式 3、式 4、式 5、式 6、式 7、式 8](method-p4.webp) · [p. 5　式 9、式 10、式 11、式 12、式 13、式 14、式 15、式 16](method-p5.webp)

Paragraph → page　1 → 3 / 2 → 3 / 3 → 3 / 4 → 3 / 5 → 4 / 6 → 4 / 7 → 4 / 8 → 4 / 9 → 4 / 10 → 4 / 11 → 4 / 12 → 4 / 13 → 4 / 14 → 4,5 / 15 → 5 / 16 → 5 / 17 → 5 / 18 → 5 / 19 → 5 / 20 → 5 / 21 → 5

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 2 · from 2.1

**2.1 · p.3** Without loss of generality, we consider a multimodal sample consisting of two modalities, t and v (e.g., text and image).

## Paragraph 3 · from 3.1

**3.1 · p.3** Vision-language pre-training (VLP) aligns visual and textual representations within a shared embedding space.

## Paragraph 4 · from 4.3

**4.3 · p.3** Specifically, E1 is formed by concatenating Ti and Vi.

## Paragraph 5 · from 5.1

**5.1 · p.4** To handle incomplete multimodal inputs, prior works [6, 15] commonly adopt a Multimodal Instance Retriever (MIR) that reconstructs missing modalities (Figure 2a).

## Paragraph 8 · from 8.1

**8.1 · p.4** Motivated by the observation that incomplete MML suffers from learning imbalance under high missing-modality ratios, we propose ANGA, which addresses this issue through two key components: anchor-guided gradient alignment, which balances optimization between complete and reconstructed samples, and a semantic-enhanced adapter, which performs contextual enrichment to improve model robustness.

## Paragraph 9 · from 9.1

**9.1 · p.4** Under high missing ratios, noisy reconstructed samples tend to dominate the optimization process, leading to learning imbalance.

## Paragraph 9 · from 9.5

**9.5 · p.4** C and M represent the complete and reconstructed subsets within B.

## Paragraph 10 · from 10.1

**10.1 · p.4** To improve the anchor’s representativeness without sacrificing stability, we incorporate a portion of reconstructed samples that are deemed reliable.

## Paragraph 11 · from 11.1

**11.1 · p.4** Incorporating reliable reconstructed samples can enrich the anchor, but merging them all at once may cause instability as the model’s confidence is still evolving.

## Paragraph 17 · from 17.1

**17.1 · p.5** To minimally adjust the gradient direction, we retain the parallel component while proportionally shrinking the orthogonal one.

## Paragraph 20 · from 20.1

**20.1 · p.5** To explicitly enrich contextual knowledge and enhance the robustness of ANGA under missing-modality scenarios, we propose a Semantic-Enhanced Adapter (SEA).
**20.2 · p.5** For each target instance, including both complete and reconstructed samples, SEA generates dynamic, context-aware prompts from the retrieval pool Ni.
