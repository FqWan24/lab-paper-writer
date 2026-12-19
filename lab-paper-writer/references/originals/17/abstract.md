# 17 · ITP · Abstract

[原稿 PDF](../papers/17-ITP.pdf) · [全部论文](../README.md)

## Paragraph 1

**1 · p.1** Out-of-distribution (OOD) detection is crucial for ensuring the reliable deployment of deep models in real-world scenarios.
**2 · p.1** Recently, from the perspective of over-parameterization, a series of methods leveraging weight sparsification techniques have shown promising performance.
**3 · p.1** These methods typically focus on selecting important parameters for in-distribution (ID) data to reduce the negative impact of redundant parameters on OOD detection.
**4 · p.1** However, we empirically find that these selected parameters may behave overconfidently toward OOD data and hurt OOD detection.
**5 · p.1** To address this issue, we propose a simple yet effective post-hoc method called Instance-aware Test Pruning (ITP), which performs OOD detection by considering both coarse-grained and fine-grained levels of parameter pruning.
**6 · p.1** Specifically, ITP first estimates the class-specific parameter contribution distribution by exploring the ID data.
**7 · p.1** By using the contribution distribution, ITP conducts coarse-grained pruning to eliminate redundant parameters.
**8 · p.1** More importantly, ITP further adopts a fine-grained test pruning process based on the right-tailed Z-score test, which can adaptively remove instance-level overconfident parameters.
**9 · p.1** Finally, ITP derives OOD scores from the pruned model to achieve more reliable predictions.
**10 · p.1** Extensive experiments on widely adopted benchmarks verify the effectiveness of ITP, demonstrating its competitive performance.
