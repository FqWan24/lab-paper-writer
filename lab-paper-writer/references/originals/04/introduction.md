# 04 · ANGA · Introduction

[原稿 PDF](../papers/04-ANGA.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** Multimodal learning has emerged as a prominent research area in artificial intelligence across diverse domains [4, 41, 43, 46, 53, 55], including speech recognition [10], content retrieval [49], and recommender systems [8].
**1.2 · p.1** By integrating complementary information from multiple modalities, MML has become a key paradigm for improving model performance in these applications.
**1.3 · p.1** Nevertheless, most existing methods assume that all modalities are fully available during both training and inference.
**1.4 · p.1** In practice, incomplete data are prevalent due to sensor malfunctions, transmission errors, or privacy constraints, posing challenges to model robustness and reliability [19, 42, 54].

## Paragraph 2

**2.1 · p.1** Recently, numerous studies have been conducted to address the missing-modality problem, which can be broadly grouped into three categories: (1). modality-invariant learning methods [32, 56], (2). VLP-based methods [6, 11, 16], and (3). modality reconstruction methods [15, 40].
**2.2 · p.1** Considering the inherent uncertainty of missing modalities, a straightforward solution is to enforce semantic consistency across modalities.
**2.3 · p.1** However, such modality-invariant learning methods often overlook modality-specific cues [9], resulting in suboptimal performance.
**2.4 · p.1–2** VLP-based methods typically rely on static, input-agnostic prompts to compensate for missing information, which offer limited contextual knowledge and restrict adaptability under mixed missing-modality scenarios.
**2.5 · p.2** Benefiting from advances in retrieval-augmented [1] and cross-modal generation [30] techniques, modality reconstruction methods have attracted substantial attention and become mainstream in incomplete MML.

## Paragraph 3

**3.1 · p.2** Despite the promising results, modality reconstruction methods often overlook an important aspect: incomplete MML suffers from learning imbalance under high missing ratios.
**3.2 · p.2** In such cases, reconstructed samples tend to dominate the optimization process due to the amplified semantic noise they carry, which biases model updates and weakens the representations learned from complete samples.
**3.3 · p.2** To support our viewpoint, we conduct a toy experiment on the HateMemes dataset [13] under a 70% text-missing condition to examine the performance of complete and reconstructed samples.
**3.4 · p.2** Following a general retrieval-based reconstruction paradigm (e.g., RAGPT [15]), the missing modality is reconstructed by retrieving semantically similar instances from a memory bank using the available modality (Figure 1a).
**3.5 · p.2** The results in Figure 1c reveal a striking phenomenon with RAGPT: a large performance gap exists between complete and reconstructed samples.
**3.6 · p.2** Ideally, both groups should approach their respective upper bounds, which are obtained by training on each subset independently.
**3.7 · p.2** However, we observe a substantial deviation from this expectation.
**3.8 · p.2** The performance of complete samples falls markedly below its upper bound, whereas reconstructed samples remain relatively competitive.
**3.9 · p.2** This finding confirms the existence of learning imbalance and motivates us to design a balanced optimization framework aimed at bridging the performance gap.

## Paragraph 4

**4.1 · p.2** To address the aforementioned problem, we propose a balanced optimization framework named ANchor-guided Gradient Alignment (ANGA) for incomplete MML (Figure 1b).
**4.2 · p.2** Specifically, ANGA constructs an optimization anchor from complete samples as a stable reference for model updates and aligns the gradients of reconstructed samples toward this anchor to mitigate noise-induced bias.
**4.3 · p.2** To improve the representativeness of the optimization anchor under high missing ratios, we adopt an entropy-driven curriculum [29, 35] that progressively incorporates reliable reconstructed samples.
**4.4 · p.2** Via this gradient alignment, ANGA effectively rebalances the learning process between complete and reconstructed samples, leading to more consistent performance (Figure 1c).
**4.5 · p.2** Moreover, since optimization-level balancing alone cannot fully address semantic insufficiency, we introduce a semantic-enhanced adapter that leverages retrieved instances to generate dynamic, context-aware prompts, further enhancing model robustness.
**4.6 · p.2** To sum up, our contributions are outlined as follows:

## Paragraph 5

**5.1 · p.2** We identify and analyze the learning imbalance problem in existing modality reconstruction methods, which significantly degrades overall performance.

## Paragraph 6

**6.1 · p.2** We propose ANGA to rebalance the optimization between complete and reconstructed samples via gradient alignment, which can also be seamlessly integrated into existing incomplete MML frameworks.

## Paragraph 7

**7.1 · p.2** Extensive experiments demonstrate that ANGA consistently outperforms SOTA baselines across widely used benchmark datasets.
