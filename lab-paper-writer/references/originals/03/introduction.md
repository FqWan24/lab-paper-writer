# 03 · SPCP · Introduction

[原稿 PDF](../papers/03-SPCP.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** Deep neural networks have been widely applied in various fields (Radford et al. 2018; Dosovitskiy et al. 2021; Wan and Yang 2025) and have achieved remarkable success (Liu et al. 2021; Achiam et al. 2023; Yang et al. 2024).
**1.2 · p.1** However, when deployed in real-world scenarios, deep models may fail by confidently yet erroneously classifying OOD data as one of the predefined training classes (Nguyen, Yosinski, and Clune 2015; Bendale and Boult 2016; Yang et al. 2021).
**1.3 · p.1** The presence of such unreliable behavior can introduce considerable risks, particularly in safety-critical domains like autonomous driving (Geiger, Lenz, and Urtasun 2012) and medical diagnosis (Litjens et al. 2017).
**1.4 · p.1** Therefore, equipping models with the capability to reliably identify and reject predictions for OOD inputs, a task known as OOD detection, is essential to ensure the trustworthiness of AI systems.

## Paragraph 2

**2.1 · p.1** To date, extensive efforts have been dedicated to advancing reliable methods for OOD detection (Zhang et al. 2023b).
**2.2 · p.1** One line of research focuses on designing suitable OOD scoring functions (Hendrycks and Gimpel 2017; Liu et al. 2020; Hendrycks et al. 2022) for a given well-trained model to estimate OOD uncertainty, or to further improve them through post-hoc network adjustments (Zhang et al. 2020; Zhu et al. 2022; Xu et al. 2024; Xu and Yang 2025).
**2.3 · p.1** A complementary line of work aims to strengthen the model’s OOD detection capabilities with training-time regularization.
**2.4 · p.1** Among these, some methods utilize outlier exposure (Hendrycks, Mazeika, and Dietterich 2019; Zhang et al. 2023a; Wang et al. 2023) to guide the model in learning more robust decision boundaries.
**2.5 · p.1** However, such outlier data may not always be readily available in practice.
**2.6 · p.1** Alternatively, other methods tackle OOD detection by imposing favorable constraints during the training process (Wei et al. 2022; Regmi et al. 2024; Zhu et al. 2023; Zhang et al. 2024; Ghosal, Sun, and Li 2024), which do not require any additional data and offer a promising path toward improved performance, being the primary focus of this paper.

## Paragraph 3

**3.1 · p.1** In this paper, we present a novel perspective on the causes of model overconfidence by examining how classifier parameters contribute to predictions.
**3.2 · p.1–2** As illustrated in Figure 1, we reveal the empirical observation that a well-trained model’s classifier tends to exhibit sparse contribution patterns in its predictions (see more examples in Appendix A), a finding also supported by (Frankle and Carbin 2019; Sun and Li 2022).
**3.3 · p.2** The sparsity of parameter contribution patterns indicates that a small subset of parameters dominates the classifier’s predictions.
**3.4 · p.2** This pattern makes OOD detection brittle because some of these dominant parameters can be anomalously triggered by OOD inputs (Nguyen, Yosinski, and Clune 2015; Sun, Guo, and Li 2021).
**3.5 · p.2** Such parameters are exploited by OOD inputs, leading to overconfident predictions favoring ID categories (as shown in the right panel of Figure 1).
**3.6 · p.2** Therefore, suppressing the dominance of parameters with excessive predictive power is crucial for robust OOD detection.

## Paragraph 4

**4.1 · p.2** The above analysis naturally motivates the proposal of Shaping Parameter Contribution Patterns (SPCP), a simple yet effective method for OOD detection.
**4.2 · p.2** The core idea behind SPCP is to induce contribution bounds for the classifier’s parameters to enhance the robustness of OOD detection.
**4.3 · p.2** To achieve this, SPCP truncates parameter contributions that exceed a dynamically estimated threshold during the training process.
**4.4 · p.2** This strategy enforces bounded constraints on the dominant parameter contributions, compelling the classifier to rely on a broader subset of parameters during decision-making.
**4.5 · p.2** As a result, SPCP reduces the risk of overconfident predictions potentially caused by anomalously triggered parameters, making the OOD scores derived from the calibrated model more reliable and improving the ID-OOD separation.
**4.6 · p.2** Extensive experiments on the authoritative OpenOOD benchmark (Zhang et al. 2023b) verify the effectiveness of SPCP, demonstrating that our SPCP can enhance the model’s OOD detection capability across various OOD scenarios, while also preserving ID task performance.
