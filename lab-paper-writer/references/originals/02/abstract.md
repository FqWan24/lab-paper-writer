# 02 · BEM · Abstract

[原稿 PDF](../papers/02-BEM.pdf) · [全部论文](../README.md)

## Paragraph 1

**1 · p.1** Mainstream test-time adaptation (TTA) techniques endeavor to mitigate distribution shifts via entropy minimization for multi-class classification, inherently increasing the probability of the most confident class.
**2 · p.1** However, when encountering multi-label instances, the primary challenge stems from the varying number of labels per image, and prioritizing only the highest probability class inevitably undermines the adaptation of other positive labels.
**3 · p.1** To address this issue, we investigate TTA within multi-label scenario (ML–TTA), developing Bound Entropy Minimization (BEM) objective to simultaneously increase the confidence of multiple top predicted labels.
**4 · p.1** Specifically, to determine the number of labels for each augmented view, we retrieve a paired caption with yielded textual labels for that view.
**5 · p.1** These labels are allocated to both the view and caption, called weak label set and strong label set with the same size k.
**6 · p.1** Following this, the proposed BEM considers the highest top-k predicted labels from view and caption as a single entity, respectively, learning both view and caption prompts concurrently.
**7 · p.1** By binding top-k predicted labels, BEM overcomes the limitation of vanilla entropy minimization, which exclusively optimizes the most confident class.
**8 · p.1** Across the MSCOCO, VOC, and NUSWIDE multi-label datasets, our ML–TTA framework equipped with BEM exhibits superior performance compared to the latest SOTA methods, across various model architectures, prompt initialization, and varying label scenarios.
