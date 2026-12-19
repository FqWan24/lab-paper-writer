# 03 · SPCP · Related Work

[原稿 PDF](../papers/03-SPCP.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.7** Post-hoc Methods aim to provide suitable measures to indicate the likelihood that a given sample is OOD.
**1.2 · p.7** Early methods for detecting OOD samples work by scoring the network outputs (Liang, Li, and Srikant 2018; Liu et al. 2020; Huang, Geng, and Li 2021; Hendrycks et al. 2022).
**1.3 · p.7** For example, MSP (Hendrycks and Gimpel 2017) uses the maximum SoftMax score as an indicator.
**1.4 · p.7** Based on the OOD score, various post-hoc network adjustment methods (Xu et al. 2023; Ahn, Park, and Kim 2023; Xu and Yang 2025) are proposed to further enhance OOD score reliability.
**1.5 · p.7** For example, ReAct (Sun, Guo, and Li 2021) and SCALE (Xu et al. 2024) improve ID-OOD separability by rectifying and scaling penultimate-layer activations, respectively.
**1.6 · p.7** In this work, we reveal that shaping the parameter contribution patterns can help reduce model overconfidence and boost the performance of most existing post-hoc methods.

## Paragraph 2

**2.1 · p.7** Training-Time Regularization Methods aim to provide better discriminative representations for OOD detection by calibrating the model.
**2.2 · p.7** One category of methods leverages outlier exposure (Hendrycks, Mazeika, and Dietterich 2019; Zhang et al. 2023a; Wang et al. 2023; Jiang et al. 2024) to help the model learn more robust decision boundaries.
**2.3 · p.7** As a representative method, Hendrycks et al. (Hendrycks, Mazeika, and Dietterich 2019) propose enforcing a uniform predictive distribution for outlier data.
**2.4 · p.7** Although effective, such methods often hurt ID task performance, and access to outlier data may not always be available.
**2.5 · p.7** Another category tackles OOD detection by imposing favorable constraints during the training process (DeVries and Taylor 2018; Huang and Li 2021; Du et al. 2022; Yang and Xu 2025).
**2.6 · p.7** For instance, SNN (Ghosal, Sun, and Li 2024) mitigates the curse-of-dimensionality issue by learning the most relevant subspace.
**2.7 · p.7** LogitNorm (Wei et al. 2022) and T2FNorm (Regmi et al. 2024) offer a simple fix to cross-entropy loss by decoupling the impact of logits and feature norms, respectively.
**2.8 · p.7** However, these methods overlook the classifier’s tendency to develop a sparse contribution pattern, which can easily push the model to overconfidence when dominant parameters are spuriously triggered.
**2.9 · p.7** Our methods alleviate this issue by shaping a more robust contribution pattern for OOD detection while preserving ID performance.
