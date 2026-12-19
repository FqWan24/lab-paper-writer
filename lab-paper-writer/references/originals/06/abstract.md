# 06 · LFM · Abstract

[原稿 PDF](../papers/06-LFM.pdf) · [全部论文](../README.md)

## Paragraph 1

**1 · p.1** Multimodal learning falls into the trap of the optimization dilemma due to the modality imbalance phenomenon, leading to unsatisfactory performance in real applications.
**2 · p.1** A core reason for modality imbalance is that the models of each modality converge at different rates.
**3 · p.1** Many attempts naturally focus on adjusting learning procedures adaptively.
**4 · p.1** Essentially, the reason why models converge at different rates is because the difficulty of fitting category labels is inconsistent for each modality during learning.
**5 · p.1** From the perspective of fitting labels, we find that appropriate positive intervention label fitting can correct this difference in learning ability.
**6 · p.1** By exploiting the ability of contrastive learning to intervene in the learning of category label fitting, we propose a novel multimodal learning approach that dynamically integrates unsupervised contrastive learning and supervised multimodal learning to address the modality imbalance problem.
**7 · p.1** We find that a simple yet heuristic integration strategy can significantly alleviate the modality imbalance phenomenon.
**8 · p.1** Moreover, we design a learning-based integration strategy to integrate two losses dynamically, further improving the performance.
**9 · p.1** Experiments on widely used datasets demonstrate the superiority of our method compared with state-of-the-art (SOTA) multimodal learning approaches.
