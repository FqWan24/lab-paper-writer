# 16 · IntS² · Abstract

[原稿 PDF](../papers/16-IntS2.pdf) · [全部论文](../README.md)

## Paragraph 1

**1 · p.1** Vision-language models such as CLIP provide strong representations that can be exploited without fine-tuning, making them particularly appealing for Class-Incremental Learning (CIL), which requires balancing model stability and plasticity.
**2 · p.1** Recent methods with explicit cross-modal modeling accumulate modality statistics across tasks to enhance model stability.
**3 · p.1** However, they suffer from an increasing imbalance between shared and task-specific knowledge over long tasks, i.e., the joint space progressively favors recurring shared knowledge while diluting task-specific knowledge, thereby compromising model plasticity.
**4 · p.1** To address this issue, we propose Integrating task-Specific and Shared cross-modal knowledge (IntS²), which reconciles stability and plasticity by exploiting heterogeneous cross-modal knowledge.
**5 · p.1** Specifically, IntS² estimates both forms of knowledge from covariance statistics of embeddings extracted from a pre-trained model.
**6 · p.1** Through regularized canonical correlation analysis, accumulated statistics capture shared knowledge across tasks, while task-wise statistics preserve task-specific knowledge.
**7 · p.1** At inference, shared knowledge provides global class scores and estimates task relevance, which guides the adaptive integration of task-specific evidence.
**8 · p.1** Experimental results from multiple CIL benchmarks verify the effectiveness of IntS².
