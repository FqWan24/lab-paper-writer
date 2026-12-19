# 02 · BEM · Method

[原稿 PDF](../papers/02-BEM.pdf) · [全部论文](../README.md)

Source pages　[p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp) · [p. 6](method-p6.webp) · [p. 7](method-p7.webp)

编号公式　[p. 4　式 1、式 2、式 3](method-p4.webp) · [p. 5　式 4、式 5](method-p5.webp) · [p. 6　式 6、式 7](method-p6.webp) · [p. 7　式 8](method-p7.webp)

Paragraph → page　1 → 3 / 2 → 3 / 3 → 4 / 4 → 4 / 5 → 4 / 6 → 4 / 7 → 4 / 8 → 4 / 9 → 4 / 10 → 5 / 11 → 5 / 12 → 6 / 13 → 6 / 14 → 6,7

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.3** In Sec. 3.1, we review the entropy minimization widely used in TTA.
**1.2 · p.3** In Sec. 3.2, we highlight the issue that vanilla entropy minimization predominantly increases the probability of top-1 predicted label and propose a new proposition Bound Entropy Minimization (BEM).
**1.3 · p.3** In Sec. 3.3, we present a Multi-Label Test-Time Adaptation (ML–TTA) framework, incorporating BEM, which binds the highest top predicted labels of both augmented views and paired captions as an individual single label.

## Paragraph 2 · from 2.1

**2.1 · p.3** The purpose of Test-Time Adaptation is to utilize each test instance once for immediate adaptation before inference, without any prior assumptions about the test data distribution.

## Paragraph 3 · from 3.2

**3.2 · p.4** TTA aims to minimize the marginal entropy of these augmented views, encouraging the model to perform consistent and confident predictions.

## Paragraph 3 · from 3.8

**3.8 · p.4** Once inference is done, the model’s prompt and optimizer are reset promptly for adaptation to the next test instance.

## Paragraph 4 · from 4.1

**4.1 · p.4** It can be observed that the TPT method selects a subset of confident augmented views with lower entropy (i.e., high confidence) from Xtest, continually minimizing the average entropy of these confident views to maintain consistent model predictions across these views.

## Paragraph 6 · from 6.1

**6.1 · p.4** A detailed proof is provided in the Appendix.

## Paragraph 6 · from 6.3

**6.3 · p.4** Therefore, Proposition 1 indicates that the nature of entropy loss is to increase the probability of the most confident class while diminishing the cumulative probability of the rest classes.

## Paragraph 7 · from 7.2

**7.2 · p.4** In this case, regardless of whether the top-1 predicted label is the element of the positive label set Lp, the entropy loss will inevitably decrease the prediction probabilities of the other positive labels within Lp while increasing the probability of the most confident class.
**7.3 · p.4** This may lead to the model overemphasizing the top-1 predicted label and inadequately adapting to the other positive labels.

## Paragraph 9 · from 9.1

**9.1 · p.4** A detailed proof is provided in Appendix.

## Paragraph 9 · from 9.3

**9.3 · p.4** Therefore, from Proposition 2, to be robust against distribution shifts with multiple labels, it is crucial to determine the number of positive labels for adapting multi-label test instances.

## Paragraph 10 · from 10.1

**10.1 · p.5** Benefiting from the aligned space of CLIP, any image can be assigned a most similar caption from an offline text description base based on similarity retrieval.

## Paragraph 10 · from 10.3

**10.3 · p.5** For each augmented view, we retrieve the most similar caption from an offline text description database to serve as its paired caption.

## Paragraph 10 · from 10.7

**10.7 · p.5** To streamline the retrieval process, we directly utilize the method proposed in PVP (Xiangyu et al., 2024), which employs LLama-2-7B (Touvron et al., 2023) to construct the text description base, each text is a description of a natural scene containing several categories.

## Paragraph 11 · from 11.1

**11.1 · p.5** The goal of TTA is to calibrate the model for a single unlabeled test instance.
**11.2 · p.5** Clearly, a single instance is insufficient for tuning the entire CLIP model to learn domain-specific knowledge.
**11.3 · p.5** Consequently, as shown in Figure 2, akin to prompt tuning paradigm, we design two identical prompts, referred to as view prompt and caption prompt, denoted by V and C, respectively.

## Paragraph 11 · from 11.5

**11.5 · p.5** Benefiting from the aligned space of CLIP, the representations of images and texts share similar semantic information, therefore, the paired caption can be considered as a ”pseudo image” with accurate textual labels, encouraging the model to learn visual-related knowledge and complementary information from views and captions jointly.
**11.6 · p.5** For L categories, we initialize the view and caption prompts with template “a photo of a [CLS]j”, in which [CLS]j represents the j-th label name, e.g., dog or cat, results in vj and cj.

## Paragraph 12 · from 12.1

**12.1 · p.6** Obviously, the positive label set for xtest i is not feasible to obtain directly.

## Paragraph 12 · from 12.4

**12.4 · p.6** Consequently, we treat the size of strong label set as the top-k bound highest logits of captions, akin to views.

## Paragraph 12 · from 12.8

**12.8 · p.6** The algorithm process of label binding is presented in algorithm 1.

## Paragraph 13 · from 13.1

**13.1 · p.6** To reduce the noise brought by random augmentation and the noise in the caption caused by noisy views, we employ confidence selection to filter out noisy views and captions with higher entropy (i.e., lower confidence).
**13.2 · p.6** Such noisy views may, due to random cropping augmentation, exclude the target label area, leaving only irrelevant background information.
**13.3 · p.6** Similarly, the retrieved paired captions for these noisy views will lack any pertinent textual labels.

## Paragraph 14 · from 14.1

**14.1 · p.6** ML–TTA calculates the predicted bound entropy of confident augmented views and paired captions, optimizing both view prompt and caption prompt with a single step of gradient descent, and simultaneously increasing the probability of highest top predicted labels.

## Paragraph 14 · from 14.4

**14.4 · p.7** After optimizing the prompts, ML–TTA immediately infers the test instance xtest and resets the parameters of the prompts (V and C) and the state of optimizer to adapt to the next test instance.
