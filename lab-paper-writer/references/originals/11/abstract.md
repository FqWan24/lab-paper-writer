# 11 · GR-LoRA · Abstract

[原稿 PDF](../papers/11-GR-LoRA.pdf) · [全部论文](../README.md)

## Paragraph 1

**1 · p.1** Pre-trained models with parameter-efficient fine-tuning have shown strong effectiveness in Class-Incremental Learning (CIL), which seeks to balance model plasticity and stability.
**2 · p.1** In this context, orthogonality constraints can significantly enhance model stability, yet their reliance on subspace inevitably compromises model plasticity over long tasks.
**3 · p.1** To address this, we propose Gradient-Recycling Low-Rank Adaptation (GR-LoRA), which reconciles stability and plasticity by recycling the gradients discarded in orthogonal projection.
**4 · p.1** Specifically, GR-LoRA recycles post-decomposition non-orthogonal gradient components into task-specific lightweight modules and selects optimal module via entropy to improve plasticity, while incorporating local and global mismatch suppression to preserve stability by synthesizing out-of-distribution representations across all tasks.
**5 · p.1** Theoretical analysis confirms that this recycling strategy preserves stability and improves plasticity.
**6 · p.1** Experimental results from multiple CIL benchmarks verify the effectiveness and general applicability of GR-LoRA.
