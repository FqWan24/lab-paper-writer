# 04 · ANGA · Abstract

[原稿 PDF](../papers/04-ANGA.pdf) · [全部论文](../README.md)

## Paragraph 1

**1 · p.1** Vision-language pre-training (VLP) has achieved remarkable performance across diverse multimodal learning (MML) tasks.
**2 · p.1** Recently, many efforts have focused on reconstructing missing modalities to improve the adaptability of VLP models in incomplete MML scenarios.
**3 · p.1** However, these approaches overlook the learning imbalance under severe missing-modality conditions, i.e., the optimization process is dominated by reconstructed samples, thereby weakening complete-sample representations.
**4 · p.1** In this paper, we propose a novel ANchor-guided Gradient Alignment (ANGA) framework to address this issue.
**5 · p.1** Specifically, we first retrieve similar instances to reconstruct the missing modalities, thereby alleviating information deficiency.
**6 · p.1** We then introduce an entropy-driven curriculum that progressively incorporates reliable reconstructed samples together with complete ones to form an optimization anchor, which guides gradient alignment to mitigate learning imbalance.
**7 · p.1** Furthermore, we design a semantic-enhanced adapter that leverages the retrieved instances to generate dynamic prompts, further enhancing the robustness of the VLP model.
**8 · p.1** Extensive experiments on widely used datasets demonstrate the superiority of ANGA over state-of-the-art (SOTA) baselines across various missing-modality scenarios.
