# 16 · IntS² · Related Work

[原稿 PDF](../papers/16-IntS2.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** Vision-language models such as CLIP exhibit strong zero-shot performance and transferable representations (Zhu and Zhang 2025), making them attractive foundations for CIL.
**1.2 · p.2** Continual-CLIP demonstrates that CLIP can retain competitive performance even without fine-tuning (Thengane et al. 2022), motivating subsequent studies to better adapt pre-trained representations to sequentially arriving tasks.
**1.3 · p.2** Existing methods can be broadly grouped into three categories according to how pre-trained representations are adapted.
**1.4 · p.2** Visual adaptation methods refine image representations through trainable components.
**1.5 · p.2** DualPrompt (Wang et al. 2022a) introduces complementary prompt structures that are either shared across tasks or specialized for individual tasks, while CODA-Prompt (Smith et al. 2023) replaces discrete prompt selection with attention-based prompt composition.
**1.6 · p.2** PROOF (Zhou et al. 2025b) learns task-specific projections over features extracted from pre-trained model to improve adaptation to incoming tasks, whereas BOFA (Li et al. 2026) constrains new-task adaptation through orthogonal low-rank updates and constructs hybrid prototypes by integrating visual and textual information.
**1.7 · p.2** Text-oriented methods instead enhance textual representations with richer semantic information.
**1.8 · p.2** ENGINE (Zhou et al. 2025a) injects external textual knowledge to provide more informative semantic guidance for recognition.
**1.9 · p.2** Cross-modal modeling methods explicitly promote consistency between modality representations (Yang et al. 2024; Liu et al. 2026a).
**1.10 · p.2** MG-CLIP (Huang et al. 2025) introduces contrastive alignment objectives to reduce the discrepancy between modalities, whereas CCA-CL (Zhang et al. 2026) accumulates visual-textual covariance statistics across tasks and derives a joint projection through Canonical Correlation Analysis (Andrew et al. 2013), thereby reducing the modality gap (Liang et al. 2022) without modifying the pre-trained backbone.
**1.11 · p.2** However, accumulating cross-modal knowledge across tasks within a single joint space can overemphasize shared knowledge while weakening task-specific knowledge induced by individual task distributions.
**1.12 · p.2** In contrast, IntS² preserves both forms of knowledge and adaptively integrates their complementary evidence during inference.
