# 12 · BSS · Abstract

[原稿 PDF](../papers/12-BSS.pdf) · [全部论文](../README.md)

## Paragraph 1

**1 · p.1** Multi-modal learning (MML) is frequently hindered by modality imbalance, leading to suboptimal performance in real-world applications.
**2 · p.1** To address this issue, existing approaches primarily focus on rebalancing MML from the perspective of optimization or architecture design.
**3 · p.1** However, almost all existing methods ignore the impact of sample sequences, i.e., an inappropriate training order tends to trigger learning bias in the model, further exacerbating modality imbalance.
**4 · p.1** In this paper, we propose Balance-aware Sequence Sampling (BSS) to enhance the robustness of MML.
**5 · p.1** Specifically, we first define a multi-perspective measurer to evaluate the balance degree of each sample in terms of correlation and information criteria.
**6 · p.1** Via this evaluation, we employ a heuristic scheduler based on curriculum learning (CL) that incrementally provides training subsets, progressing from balanced to imbalanced samples to alleviate the imbalance.
**7 · p.1** Moreover, we propose a learning-based probabilistic sampling method to dynamically update the training sequence in a more fine-grained manner, further improving MML performance.
**8 · p.1** Extensive experiments on widely used datasets demonstrate the superiority of our method compared with state-of-the-art (SOTA) baselines.
