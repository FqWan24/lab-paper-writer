# 17 · ITP · Related Work

[原稿 PDF](../papers/17-ITP.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** OOD detection aims to enable models to identify and reject predictions for OOD inputs, thereby ensuring the reliability of AI systems.
**1.2 · p.2** We highlight three major lines of work.

## Paragraph 2

**2.1 · p.2** OOD Scoring Methods are designed to provide appropriate criteria for indicating the likelihood that an input sample is OOD.
**2.2 · p.2** Distance-based (Lee et al. 2018; Huang et al. 2021; Sun et al. 2022) methods identify OOD data as being farther from the training set compared to ID data.
**2.3 · p.2** Gradient-based methods (Huang, Geng, and Li 2021; Behpour et al. 2023) detect OOD inputs by utilizing information extracted from the gradient space.
**2.4 · p.2** Output-based methods rely on model output logits to identify OOD data.
**2.5 · p.2** MSP (Hendrycks and Gimpel 2017) directly uses the maximum SoftMax score to classify a test sample as either ID or OOD.
**2.6 · p.2** ODIN (Liang, Li, and Srikant 2018) improves the MSP score by perturbing the input and applying temperature scaling to the logits.
**2.7 · p.2** Energy score (Liu et al. 2020) uses the logsumexp of the output logits, which is consistent with input density and less susceptible to overconfidence problems.
**2.8 · p.2** However, output-based methods are often disrupted by redundant or overconfident parameters, which can negatively impact OOD detection.

## Paragraph 3

**3.1 · p.2** Sparsification-Based Methods perform OOD detection by pruning the weights of the model.
**3.2 · p.2** DICE (Sun and Li 2022) proposes selectively using the most salient weights to derive the output for OOD detection.
**3.3 · p.2** LINe (Ahn, Park, and Kim 2023) adopts the Shapley value (Shapley et al. 1953) for more precise pruning of redundant parameters and neurons, and it further considers the number of activated features by clipping activations.
**3.4 · p.2** OPNP (Chen et al. 2023) prunes the parameters and neurons with exceptionally large or nearly zero sensitivities to mitigate over-fitting.
**3.5 · p.2** These methods typically focus on selecting parameters that are important for ID prediction before testing for OOD detection.
**3.6 · p.2** However, at test time, these selected parameters may exhibit overconfidence, which can impact the performance of OOD detection.

## Paragraph 4

**4.1 · p.2** Activation-Based Methods attempt to rectify activations to widen the gap between ID and OOD data.
**4.2 · p.2** ReAct (Sun, Guo, and Li 2021) truncates activations above a pre-computed threshold to treat all activated features equally, thereby incorporating the number of activated features into consideration for OOD detection.
**4.3 · p.2** VRA (Xu et al. 2023) zeros out anomalously low activations and truncates anomalously high activations.
**4.4 · p.2** BATS (Zhu et al. 2022) proposes rectifying activations towards their typical set, while LAPS (He et al. 2024) improves BATS by considering channel-aware typical sets.
**4.5 · p.2** These methods only examine anomalies at the activation level, whereas managing overconfidence anomalies at a more granular parameter level is important for more effective OOD detection.
