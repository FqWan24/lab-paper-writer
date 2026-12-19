# 10 · PSKD · Abstract

[原稿 PDF](../papers/10-PSKD.pdf) · [全部论文](../README.md)

## Paragraph 1

**1 · p.1** Out-of-distribution (OOD) detection aims to ensure AI system reliability by rejecting inputs outside the training distribution.
**2 · p.1** Recent work shows that memorizing atypical samples during later stages of training can hurt OOD detection, while strategies for forgetting them show promising improvements.
**3 · p.1** However, directly forgetting atypical samples sacrifices ID generalization and limits the model’s OOD detection capability.
**4 · p.1** To address this issue, we propose Progressive Self-Knowledge Distillation (PSKD) framework, which strengthens the OOD detection capability by leveraging self-provided uncertainty-embedded targets.
**5 · p.1** Specifically, PSKD adaptively selects a self-teacher model from the training history using pseudo-outliers, facilitating the learning of uncertainty knowledge via multi-level distillation applied to features and responses.
**6 · p.1** As a result, PSKD achieves better ID generalization and uncertainty estimation for OOD detection.
**7 · p.1** Moreover, PSKD is orthogonal to most existing methods and can be integrated as a plugin to collaborate with them.
**8 · p.1** Experimental results from multiple OOD scenarios verify the effectiveness and general applicability of PSKD.
