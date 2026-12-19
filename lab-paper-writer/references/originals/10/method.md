# 10 · PSKD · Method

[原稿 PDF](../papers/10-PSKD.pdf) · [全部论文](../README.md)

Source pages　[p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp)

编号公式　[p. 3　式 1、式 2、式 3、式 4、式 5](method-p3.webp) · [p. 4　式 6、式 7、式 8、式 9](method-p4.webp)

Paragraph → page　1 → 3 / 2 → 3 / 3 → 3 / 4 → 3 / 5 → 3 / 6 → 4 / 7 → 4 / 8 → 4 / 9 → 4 / 10 → 4 / 11 → 5 / 12 → 5 / 13 → 5

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.3** In this paper, we focus on the setting of K-way image classification.

## Paragraph 2 · from 2.1

**2.1 · p.3** OOD Detection aims to discern OOD data arising from an irrelevant distribution whose label set has no intersection with Yin (Yang et al., 2021).

## Paragraph 2 · from 2.7

**2.7 · p.3** Since OOD labels lie outside the training label space, the model tends to produce lower expected scores compared to ID cases.

## Paragraph 3 · from 3.1

**3.1 · p.3** As illustrated in Figure 1, the model’s optimal OOD detection performance is achieved at an intermediate stage of training before full convergence, rather than at the final well-trained state.
**3.2 · p.3** In other words, a trade-off exists between pursuing better performance of the main task (ID prediction) and the OOD detection task.
**3.3 · p.3** Zhu et al. (2023) attribute this inconsistency to the model’s tendency to memorize atypical samples, which improves ID generalization but simultaneously makes the model more confident about OOD data, thereby hindering OOD detection.
**3.4 · p.3** Accordingly, Zhu et al. (2023) propose UM and its variant UMAP, which directly forget atypical samples to revert the model to an earlier state.

## Paragraph 4 · from 4.1

**4.1 · p.3** Typically, the training set in supervised learning consists of pairs of an input image and its corresponding one-hot target.
**4.2 · p.3** However, in the context of uncertainty estimation for OOD detection, assigning all training samples an absolutely confident one-hot target can be a potential hindrance.
**4.3 · p.3** This could hinder the model’s ability to effectively learn to differentiate between samples with varying levels of uncertainty, potentially leading to overconfidence in its uncertainty estimates when encountering OOD data.
**4.4 · p.3** Therefore, providing sample-level uncertainty knowledge as the learning objective for OOD detectors is crucial.
**4.5 · p.3** Intuitively, atypical samples should be assigned higher uncertainty soft targets for learning compared to typical samples.

## Paragraph 5 · from 5.1

**5.1 · p.3** To this end, we propose a self-learning paradigm PSKD that leverages uncertainty-embedded targets, self-provided by the teacher model selected from the current training history, as a substitute to facilitate the model’s learning of uncertainty knowledge.
**5.2 · p.3** Figure 2 illustrates the framework of our proposal.
**5.3 · p.3** Conceptually, PSKD jointly optimizes for both: (1) accurate ID classification, and (2) reliable uncertainty estimation.

## Paragraph 5 · from 5.7

**5.7 · p.3** To prevent large bias in the teacher model’s responses during early training, we dynamically adjust the weights of ID learning and self-distillation for effective initial learning.

## Paragraph 6 · from 6.1

**6.1 · p.4** To acquire the OOD teacher model, the first crucial step is to define explicit criteria for assessing and comparing the OOD detection performance of different models.
**6.2 · p.4** In this work, we adopt the AUROC (Area Under the Receiver Operating Characteristic curve), a widely recognized metric in OOD detection, as it provides a comprehensive evaluation across various decision thresholds.

## Paragraph 6 · from 6.6

**6.6 · p.4** The validation dataset Dval can naturally serve as a reference for DID.
**6.7 · p.4** As for DOOD, we adopt a generic outlier generation strategy by perturbing or corrupting images from Dval to create the OOD data, as obtaining realistic outliers is often costly or impractical.

## Paragraph 7 · from 7.1

**7.1 · p.4** In the context of the evaluation criteria, a strong OOD detector is expected to assign higher scores to ID cases than OOD cases, resulting in a higher A(·).

## Paragraph 8 · from 8.1

**8.1 · p.4** To efficiently learn OOD knowledge from the teacher model, we focus on knowledge at the response and penultimate feature levels, which are most relevant and impactful for OOD detection (Zhu et al., 2022).
**8.2 · p.4** At the response level, PSKD leverages self-provided uncertainty-embedded targets derived from the teacher’s predictions, enabling the model to learn uncertainty knowledge that reflects the teacher’s reliable behavior in uncertain scenarios.

## Paragraph 9 · from 9.1

**9.1 · p.4** On the other hand, feature-level supervision comes from the deepest classifier’s hint, defined as the teacher model’s feature representation guiding the student’s learning (Hinton et al., 2015).

## Paragraph 12 · from 12.2

**12.2 · p.5** As shown in Figure 3, in the later stages of vanilla training, the model’s OOD detection capability weakens due to its memorization of atypical samples.
**12.3 · p.5** In this regard, PSKD restores the model’s intrinsic OOD detection capability through self-distillation and further enhances it by effectively learning uncertainty from atypical samples.

## Paragraph 13 · from 13.1

**13.1 · p.5** PSKD alleviates the overconfidence of OOD data by learning with uncertainty-embedded targets.
**13.2 · p.5** Traditional supervision is provided via one-hot vectors, which fails in uncertainty learning by assigning absolute confidence to samples with varying levels of uncertainty.
**13.3 · p.5** This can make the model prone to overconfidence when confronted with OOD samples.
**13.4 · p.5** To address this problem, our proposed leverages the potential within the model’s own learning process to generate soft targets that inherently capture sample-level uncertainty.
**13.5 · p.5** Specifically, PSKD alleviates overfitting to atypical samples by learning from the uncertainty-embedded targets provided by the self-selected teacher model, thereby effectively enhancing the model’s ability to perceive uncertainty.
