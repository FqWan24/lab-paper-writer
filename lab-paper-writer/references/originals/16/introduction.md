# 16 · IntS² · Introduction

[原稿 PDF](../papers/16-IntS2.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** Class-Incremental Learning (CIL) aims to enable models to progressively acquire knowledge from sequential data streams in real-world scenarios (Wan and Yang 2025; Wang et al. 2025).
**1.2 · p.1** A central challenge in CIL is the stability-plasticity dilemma, where stability characterizes the preservation of previously acquired knowledge, whereas plasticity reflects the capacity to adapt to newly introduced concepts (Mermillod, Bugaiska, and Bonin 2013; Chen et al. 2023b; Lin, Wan, and Yang 2026; Li et al. 2025).
**1.3 · p.1** Vision-language models (VLMs), such as CLIP (Radford et al. 2021; Yang et al. 2025), have recently emerged as powerful foundations for CIL, since their strong generalization ability and rich semantic priors can substantially reduce the need for task-specific adaptation and thereby improve stability under incremental updates (Zhou et al. 2024b).

## Paragraph 2

**2.1 · p.1** Substantial efforts have been devoted to improving the performance of CLIP-based CIL methods, which can be broadly categorized according to how pre-trained representations are adapted.
**2.2 · p.1** Visual adaptation methods introduce lightweight parameters to refine image representations for newly introduced tasks (Zhou et al. 2024a, 2025b; Wang et al. 2022b,a).
**2.3 · p.1–2** Complementarily, text-oriented methods enrich class prototypes with external semantics, providing more informative textual guidance for classification (Zhou et al. 2025a; Jung et al. 2023).
**2.4 · p.2** More recently, studies have shown that modality representations undergo asymmetric drift during incremental learning (Zhang et al. 2026), progressively enlarging the modality gap (Liang et al. 2022).
**2.5 · p.2** This enlarged gap weakens cross-modal matching (Yang et al. 2026) and consequently impairs model stability.
**2.6 · p.2** To mitigate this problem, existing methods either regularize cross-modal relations (Huang et al. 2025) or accumulate cross-modal statistics across tasks to project modality representations into a joint space (Zhang et al. 2026), as illustrated in the upper-left part of Figure 1.

## Paragraph 3

**3.1 · p.2** Despite their effectiveness in preserving model stability, methods that accumulate modality statistics within a joint space often overlook an important issue: the growing imbalance between shared and task-specific cross-modal knowledge over long task sequences.
**3.2 · p.2** Cross-modal knowledge accumulated across tasks is inherently heterogeneous (Wei et al. 2026), comprising reusable shared cross-modal knowledge and task-specific cross-modal knowledge induced by individual task distributions (Yin et al. 2025).
**3.3 · p.2** When they are incrementally compressed into a joint space, recurring shared knowledge is progressively reinforced, whereas task-specific knowledge is gradually attenuated.
**3.4 · p.2** To support this viewpoint, we analyze the retention of task-specific cross-modal knowledge, measured by the task-relevant cross-modal correlation energy preserved in the accumulated joint space (Liu et al. 2026b).
**3.5 · p.2** As shown in the lower part of Figure 1, its retention consistently declines as more tasks are accumulated.
**3.6 · p.2** Ideally, the accumulated joint space should preserve both shared and task-specific cross-modal knowledge.
**3.7 · p.2** However, the observed decline indicates that shared knowledge increasingly dominates the joint space, while task-specific knowledge is progressively lost.
**3.8 · p.2** This imbalance improves model stability but limits the plasticity required for adapting to new tasks.

## Paragraph 4

**4.1 · p.2** Motivated by this observation, we propose Integrating task-Specific and Shared cross-modal knowledge (IntS²), which separately models and adaptively integrates heterogeneous cross-modal knowledge to reconcile model stability and plasticity, as illustrated in the upper-right part of Figure 1.
**4.2 · p.2** Specifically, IntS² applies a shared random Fourier feature mapping to embeddings extracted from a pre-trained model and characterizes cross-modal knowledge through covariance statistics.
**4.3 · p.2** Regularized canonical correlation analysis captures shared cross-modal knowledge from statistics accumulated across observed tasks, while task-wise statistics preserve task-specific cross-modal knowledge associated with individual task distributions.
**4.4 · p.2** During inference, shared cross-modal knowledge provides global class scores and estimates task relevance, which guides the adaptive integration of task-specific evidence.
**4.5 · p.2** By preventing task-specific cross-modal knowledge from being diluted during cross-task accumulation, IntS² preserves model plasticity without compromising model stability.
**4.6 · p.2** Extensive experiments across diverse CIL benchmarks demonstrate that IntS² consistently outperforms representative methods.
