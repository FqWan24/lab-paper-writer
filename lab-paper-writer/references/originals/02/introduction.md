# 02 · BEM · Introduction

[原稿 PDF](../papers/02-BEM.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** The advent of vision-language models (VLMs) (Radford et al., 2021; Li et al., 2021; 2023; Zeng et al., 2024) has facilitated remarkable generalization capabilities by pretraining on massive datasets.
**1.2 · p.1** Nonetheless, VLMs such as CLIP (Radford et al., 2021), still require sophisticated prompt learning techniques when confronted with considerable discrepancies between training and testing domains, to prevent performance degradation due to distribution shifts occurring during testing time.

## Paragraph 2

**2.1 · p.1** Fortunately, recent advancements (Shu et al., 2022; Feng et al., 2023; Ma et al., 2023; Liu et al., 2024b; Zhang et al., 2024b; Zhao et al., 2024a; Karmanov et al., 2024; Yoon et al., 2024; Gao et al., 2024) allow for immediate adaptation to any distribution of test instance during testing time, which is known as Test-Time Adaptation (TTA).
**2.2 · p.1** As pioneering works, TPT (Shu et al., 2022) and its enhancement, DiffTPT (Feng et al., 2023), select a set of confident augmented views, learning instance-level prompt for each test instance.
**2.3 · p.1** DART (Liu et al., 2024b) and DMN (Zhang et al., 2024b), to fully utilize the encountered knowledge from past samples, design dual-modal knowledge retention prompts and dynamic dual-memory networks, respectively, to adaptively incorporate historical knowledge.
**2.4 · p.1** The central premise of these methods is entropy minimization, which aims to minimize inconsistency and uncertainty over the model predictions, and further increase the prediction probability of the highest confidence class, a theory that is readily demonstrable.

## Paragraph 3

**3.1 · p.1** Although entropy loss is advantageous for TTA as an uncertainty metric, a natural question arises:
**3.2 · p.1** Can it be reliably applied to instances with multiple positive labels?
**3.3 · p.1** As illustrated in Figure 1 (a), for the positive label set {keyboard, phone, remote, mouse, book}, compared to CLIP, all methods consistently boost the probability of the most confident class, keyboard.
**3.4 · p.1–2** Nonetheless, TPT (Shu et al., 2022) and RLCF (Zhao et al., 2024a) adversely impair the remaining positive labels.
**3.5 · p.2** This indicates that existing TTA methods primarily focus on increasing the confidence of top-1 label, leading to insufficient adaptation for other positive labels.
**3.6 · p.2** Given this, we expect to treat the highest top-k positive labels as a single label, aiming to simultaneously increase the predicted confidence of multiple top-k labels.
**3.7 · p.2** However, positive label sets are not known in advance in real applications.

## Paragraph 4

**4.1 · p.2** Based on the preceding discussion, we investigate the TTA within multi-label scenario (ML–TTA) and propose a novel theoretical optimization objective named Bound Entropy Minimization (BEM), which posits that when the highest top-k predicted labels (k being the size of positive label set) share identical probabilities, the entropy loss will uniformly increase the probabilities of all top-k classes.
**4.2 · p.2** Consider a multi-label test image with a set of augmented views, to determine the number of positive labels for each view, we retrieve a paired caption with derived textual labels for each view, which then serves as weak label set of size k for the corresponding view.
**4.3 · p.2** Furthermore, owing to the aligned visual-language space of CLIP (Radford et al., 2021), texts can be treated as pseudo-images with known positive labels, a premise corroborated by recent academic research (Guo et al., 2023; Zhao et al., 2024b; Li et al., 2024a; Xiangyu et al., 2024).
**4.4 · p.2** Drawing inspiration from these findings, we conceptualize each paired caption as a pseudo-view possessing a known label set, termed strong label set, of the same size k, since the textual labels are directly derived from captions.

## Paragraph 5

**5.1 · p.2** Upon determining the weak label set for each view and the strong label set for each paired caption, the proposed BEM objective binds the highest top-k predicted labels as a single label for both view and caption.
**5.2 · p.2** By optimizing the view prompt and caption prompt, the model is encouraged to concurrently increase the confidence of the top-k classes.
**5.3 · p.2** Additionally, since some augmented views and paired captions may fail to capture the target label area, leading to misleading predictions, we adopt confidence selection utilized in TPT (Shu et al., 2022) to filter out “noisy” views and captions with high entropy (i.e., low confidence).
**5.4 · p.2** Consequently, in this paper, starting from TPT, the developed ML–TTA framework equipped with BEM endows the CLIP’s adaptability of multi-label instances during testing.
**5.5 · p.2** Our contributions are summarized as follows:

## Paragraph 6

**6.1 · p.2** We examine the Multi-Label Test-Time Adaptation (ML–TTA) and propose Bound Entropy Minimization (BEM), which simultaneously increase the probabilities of all highest top labels.

## Paragraph 7

**7.1 · p.2** BEM binds weak label set of view and strong label set of the caption as a single label, respectively, learning instance-level view and caption prompts for adapting multi-label test instances.

## Paragraph 8

**8.1 · p.2** On the MSCOCO, VOC, and NUSWIDE datasets, ML–TTA outperforms the original CLIP model as well as other state-of-the-art TTA methods designed for multi-class classification, across various model architectures, prompt initialization, and varying label scenarios.
