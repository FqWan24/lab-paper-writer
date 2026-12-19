# 04 · ANGA · Related Work

[原稿 PDF](../papers/04-ANGA.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** Incomplete MML aims to achieve robust prediction when certain modalities are missing [12, 17, 32, 42].
**1.2 · p.2** Such situations frequently occur in real-world applications, where sensor failures or privacy constraints can cause incomplete multimodal inputs [2, 28, 36].
**1.3 · p.2** Existing studies have explored several directions to mitigate the resulting performance degradation.
**1.4 · p.2** One line of work focuses on modality-invariant learning [18, 56], which extracts inter-modal correlations and maps multimodal features into a shared semantic space, thereby enhancing model robustness under missing-modality conditions.
**1.5 · p.2** A second direction leverages large-scale pre-training and applies prompt tuning to transfer cross-modal knowledge from VLP models to incomplete multimodal tasks [11, 16, 45].
**1.6 · p.2** A third line of research emphasizes modality reconstruction, which restores missing information to improve the quality of joint representations, often through generative [37, 40] or retrieval-based [15, 47] strategies.
**1.7 · p.2** However, semantic noise in reconstructed samples may cause optimization drift, leading to learning imbalance.
**1.8 · p.2** To address this issue, we propose an anchor-guided gradient alignment strategy to stabilize optimization between complete and reconstructed samples.

## Paragraph 2

**2.1 · p.2** Learning imbalance is a broader concept that encompasses both implicit and explicit forms of imbalance in MML.
**2.2 · p.2** The implicit form appears in complete MML scenarios, where modalities with faster convergence tend to dominate the optimization process [33, 52], resulting in modality imbalance [5, 7, 26, 39, 54].
**2.3 · p.2** The explicit form occurs in incomplete MML scenarios, where the reconstruction of missing modalities introduces semantic noise that amplifies optimization drift and leads to learning imbalance, which is the main focus of this work.
**2.4 · p.2** Although prior studies have attempted to mitigate imbalance from various perspectives, such as learning objectives [38, 48], architecture design [3], and optimization strategies [26, 50], these efforts have primarily aimed to balance modality contributions in complete settings.
**2.5 · p.2** To the best of our knowledge, this is the first attempt to investigate learning imbalance under missing-modality conditions from an optimization perspective.
