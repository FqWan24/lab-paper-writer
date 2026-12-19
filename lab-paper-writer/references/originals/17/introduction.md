# 17 · ITP · Introduction

[原稿 PDF](../papers/17-ITP.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** Deep neural networks (DNNs) have recently achieved remarkable success, driving significant progress in various fields, particularly in computer vision (Dosovitskiy et al. 2021; Yang et al. 2021, 2023a) and natural language processing (Radford et al. 2018; Achiam et al. 2023).
**1.2 · p.1** However, when deployed in open-world environments, DNNs may fail by producing confident yet erroneous predictions for OOD data.
**1.3 · p.1** Such unreliable behavior could lead to disastrous consequences, particularly in safety-critical fields like autonomous driving (Geiger, Lenz, and Urtasun 2012) and medical diagnosis (Litjens et al. 2017).
**1.4 · p.1** Therefore, detecting and rejecting predictions on OOD inputs is crucial for ensuring the reliability of AI systems.
**1.5 · p.1** This task, referred to as OOD detection, has gained widespread attention.

## Paragraph 2

**2.1 · p.1** Many techniques have been developed for OOD detection to enhance the discrimination between ID and OOD data.
**2.2 · p.1** The training-based methods (Malinin and Gales 2018; Monteiro et al. 2023; Ghosal, Sun, and Li 2024) necessitate model training or fine-tuning, whereas post-hoc methods (Bendale and Boult 2016; Sun et al. 2022; Wang et al. 2022; Yang et al. 2023b, 2024) can be applied directly to pre-trained models off-the-shelf, eliminating the need for retraining process.
**2.3 · p.1** This paper primarily focuses on post-hoc methods, which are easy to use, low-cost, and generally applicable.
**2.4 · p.1** Early post-hoc methods, such as MSP (Hendrycks and Gimpel 2017), Energy (Liu et al. 2020), and GradNorm (Huang, Geng, and Li 2021), focus on devising a suitable OOD scoring function based on model outputs or gradients to indicate the likelihood that a sample originates from the OOD distribution.
**2.5 · p.1** However, these methods overlook the fact that DNNs are typically over-parameterized to fit complex data distributions.
**2.6 · p.1** This design makes the model more susceptible to noise from redundant parameters (Sun and Li 2022), leading to the brittleness of OOD detection.

## Paragraph 3

**3.1 · p.1–2** To address this issue, a series of post-hoc methods that use network adjustments to improve OOD scoring has emerged.
**3.2 · p.2** Sparsification-based methods, represented by DICE (Sun and Li 2022) and LINe (Ahn, Park, and Kim 2023), provide effective solutions for model over-parameterization.
**3.3 · p.2** Their key idea is to selectively use the weight parameters that are important for ID data to derive OOD scores, thereby reducing the noise interference caused by redundant parameters in OOD detection.
**3.4 · p.2** However, as illustrated in Figure 1, our empirical findings reveal that these selected important parameters are not always beneficial for OOD detection.
**3.5 · p.2** When processing OOD data, these parameters may contribute abnormally high to ID predictions, behaving overconfidently.
**3.6 · p.2** Such overconfidence increases the risk of the model predicting OOD data as ID categories with high confidence.
**3.7 · p.2** As a result, the derived OOD scores become unreliable, leading to confusion between ID and OOD data and hindering OOD detection.
**3.8 · p.2** Therefore, addressing parameter-level overconfidence is crucial for better separating ID and OOD data.

## Paragraph 4

**4.1 · p.2** Targeting this important problem, we propose Instance-aware Test Pruning (ITP), a simple yet effective method for OOD detection that considers parameter pruning from both coarse-grained and fine-grained perspectives.
**4.2 · p.2** Concretely, ITP first estimates the class-specific parameter contribution distribution by exploring the ID data.
**4.3 · p.2** Then, by leveraging the contribution distribution, ITP considers the following two key points to improve OOD detection performance:
**4.4 · p.2** (1) ITP conducts coarse-grained pruning to remove noise interference caused by redundant parameters based on DICE (Sun and Li 2022).
**4.5 · p.2** (2) ITP adopts a fine-grained test pruning process based on the right-tailed Z-score test, which adaptively removes instance-level overconfident parameters to reduce the risk of the model making confident yet erroneous predictions.
**4.6 · p.2** We further provide insightful justification of the working mechanism of ITP from the perspective of the OOD score distribution.
**4.7 · p.2** As a result of ITP, we show that the OOD scores derived from the model are more reliable and become more separable between ID and OOD data.
**4.8 · p.2** Moreover, by examining parameter behavior in the weight space, ITP operates orthogonally to activation-based OOD detection methods (e.g., ReAct (Sun, Guo, and Li 2021)), facilitating their integration to push ITP’s performance further.
