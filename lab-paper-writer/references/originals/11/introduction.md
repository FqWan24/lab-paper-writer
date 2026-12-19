# 11 · GR-LoRA · Introduction

[原稿 PDF](../papers/11-GR-LoRA.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** Class-Incremental Learning (CIL) aims to enable models to progressively acquire knowledge from sequential data streams in real-world scenarios (De Lange et al., 2021; Parisi et al., 2019; Zhou et al., 2022).
**1.2 · p.1** The primary challenge in CIL is stability-plasticity dilemma (Mermillod et al., 2013; CHEN et al., 2023), where stability characterizes the preservation of prior knowledge, and plasticity reflects the capacity to adapt to new concepts.
**1.3 · p.1** Large-scale pre-trained models (PTMs) (Steiner et al., 2022; Radford et al., 2021), together with parameter-efficient fine-tuning (PEFT) methods (Houlsby et al., 2019; Han et al., 2024) facilitate this dilemma by leveraging strong representations while updating only a minimal set of model parameters.

## Paragraph 2

**2.1 · p.1** However, existing PTM-based CIL methods still grapple with distinct limitations.
**2.2 · p.1** In the initial exploration, selection-based methods (Wang et al., 2022b; Smith et al., 2023; Wang et al., 2022a) dynamically select task-specific modules from a shared pool using input similarity, which can lead to erroneous selection due to overconfident matching (Pan, 2019).
**2.3 · p.1** To circumvent unreliable selection, prototype-rectification methods (Zhou et al., 2024; Wu et al., 2025) adopt an expandable parameter learning strategy on the same model, update historical prototypes using current-task samples and rely on the rectified prototypes at inference time, which inevitably accumulates errors over long tasks.
**2.4 · p.1** To avoid accumulated errors of prototype rectification, orthogonality-based methods (Liang & Li, 2024; Liu & Chang, 2025) project current-task gradients onto subspaces orthogonal to past tasks to prevent interference, but explicitly discarding the non-orthogonal components, as illustrated in Figure 1 (left).
**2.5 · p.1–2** Consequently, as tasks accumulate, this constraint progressively contracts the feasible optimization space (Liang & Li, 2024).
**2.6 · p.2** As established in Theorem 3.1, this contraction results in reduced plasticity due to the elimination of non-orthogonal gradient components during within-task optimization.
**2.7 · p.2** This observation motivates an investigation into whether the non-orthogonal gradient components can be explicitly repurposed to balance stability and plasticity.

## Paragraph 3

**3.1 · p.2** Motivated by this, we propose Gradient Recycling Low-Rank Adaptation (GR-LoRA), which redirects the non-orthogonal gradient components into task-specific module, as illustrated in Figure 1(right).
**3.2 · p.2** Specifically, adhering to orthogonality principles, GR-LoRA decomposes task gradients into orthogonal and non-orthogonal components, encodes the latter into task-specific LoRA (Hu et al., 2022) modules and selects optimal module via entropy to improve plasticity without compromising stability.
**3.3 · p.2** Theorem 3.2 demonstrates that preserving these components in auxiliary parameter suffices to recover the original optimization trajectory.
**3.4 · p.2** To further improve the reliability of this selection for preserving stability, we incorporate two suppression strategies, consisting of Local Mismatch Suppression (LMS) and Global Mismatch Suppression (GMS).
**3.5 · p.2** LMS suppresses spurious activations by routing current-task samples through mismatched LoRA modules, forcing alignment with current categories.
**3.6 · p.2** Subsequently, GMS leverages prototypes to synthesize out-of-distribution representations via inter-class similarity compensation.
**3.7 · p.2** These synthetic features approximate the global distribution, enabling the classification head to effectively suppress mismatched signals across the entire tasks.
**3.8 · p.2** Extensive experiments across diverse benchmark datasets demonstrate that GR-LoRA outperforms existing state-of-the-art (SOTA) approaches.
