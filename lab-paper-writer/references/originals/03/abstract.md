# 03 · SPCP · Abstract

[原稿 PDF](../papers/03-SPCP.pdf) · [全部论文](../README.md)

## Paragraph 1

**1 · p.1** Out-of-distribution (OOD) detection is a well-known challenge due to deep models often producing overconfident.
**2 · p.1** In this paper, we reveal a key insight that trained classifiers tend to rely on sparse parameter contribution patterns, meaning that only a few dominant parameters drive predictions.
**3 · p.1** This brittleness can be exploited by OOD inputs that anomalously trigger these parameters, resulting in overconfident predictions.
**4 · p.1** To address this issue, we propose a simple yet effective method called Shaping Parameter Contribution Patterns (SPCP), which enhances OOD detection robustness by encouraging the classifier to learn boundary-oriented dense contribution patterns.
**5 · p.1** Specifically, SPCP operates during training by rectifying excessively high parameter contributions based on a dynamically estimated threshold.
**6 · p.1** This mechanism promotes the classifier to rely on a broader set of parameters for decision-making, thereby reducing the risk of overconfident predictions caused by anomalously triggered parameters, while preserving in-distribution (ID) performance.
**7 · p.1** Extensive experiments under various OOD detection setups verify the effectiveness of SPCP.
