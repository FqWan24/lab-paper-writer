# 09 · TCMax · Method

[原稿 PDF](../papers/09-TCMax.pdf) · [全部论文](../README.md)

Source pages　[p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp) · [p. 6](method-p6.webp) · [p. 7](method-p7.webp)

编号公式　[p. 3　式 1、式 2](method-p3.webp) · [p. 4　式 3、式 4、式 5](method-p4.webp) · [p. 5　式 6、式 7、式 8、式 9、式 10、式 11](method-p5.webp) · [p. 6　式 12、式 13、式 14、式 15](method-p6.webp) · [p. 7　式 16](method-p7.webp)

Paragraph → page　1 → 3 / 2 → 3 / 3 → 3 / 4 → 3,4 / 5 → 4 / 6 → 4 / 7 → 4,5 / 8 → 5 / 9 → 5 / 10 → 5 / 11 → 5 / 12 → 5 / 13 → 5 / 14 → 5,6 / 15 → 6 / 16 → 6 / 17 → 6 / 18 → 6 / 19 → 6 / 20 → 6 / 21 → 6 / 22 → 7

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 4 · from 4.1

**4.1 · p.3** The mutual information between any two variables is bounded by the entropy of either variable.

## Paragraph 4 · from 4.3

**4.3 · p.3** When the encoder of one modality learns faster than the other, assuming z(a) contains sufficient information to predict the label accurately on the train set, then I(y; z(a)) in Equation 2 becomes close to H(y).

## Paragraph 5 · from 5.1

**5.1 · p.4** In unimodal learning, each modality-specific model is trained independently and later combined into an ensemble model.
**5.2 · p.4** Specifically, the logits of the unimodal ensemble model during prediction are equal to the sum of all modality-specific models.
**5.3 · p.4** For mathematical consistency, we treat the unimodal ensemble model as a single entity during training.

## Paragraph 5 · from 5.8

**5.8 · p.4** During training, the unimodal ensemble model maximizes the mutual information I(y; z(m)) separately for each modality m.

## Paragraph 6 · from 6.1

**6.1 · p.4** As mentioned before, we assume the audio modality encoder converges faster, i.e., z(a) captures sufficient information earlier than z(v).
**6.2 · p.4** Since I(y; z(v)) is independent of z(a), it ensures that during the learning process of the visual modality, sufficient mutual information between features and labels can be learned.

## Paragraph 7 · from 7.2

**7.2 · p.4** To this end, we aim to fully utilize the prior information embedded in PX (1),...,X (M),Y.

## Paragraph 7 · from 7.4

**7.4 · p.4** In contrast, total correlation (TC) (Watanabe, 1960) is non-negative by definition, making it more suitable for measuring multivariate dependencies.

## Paragraph 7 · from 7.8

**7.8 · p.5** To leverage the strengths of both joint and unimodal learning, we propose maximizing the TC across all modalities and the label.

## Paragraph 8 · from 8.1

**8.1 · p.5** This decomposition reveals that TC simultaneously captures: (1) joint modality-label dependencies (joint learning), (2) modality-modality alignment, and (3) unimodal label dependencies (unimodal learning).
**8.2 · p.5** This ensures that the model leverages more prior information during training, thereby making the model more robust.

## Paragraph 9 · from 9.1

**9.1 · p.5** To maximize TC, we propose maximizing its lower bound.
**9.2 · p.5** This requires a reliable estimator for the TC lower bound.
**9.3 · p.5** We start from the lower-bound estimator for mutual information.

## Paragraph 11 · from 11.1

**11.1 · p.5** Fortunately, MINE can be directly extended to Total Correlation Neural Estimation (TCNE).

## Paragraph 16 · from 16.3

**16.3 · p.6** So far, we have not addressed the mathematical interpretation of the TCMax-trained model’s output.

## Paragraph 20 · from 20.4

**20.4 · p.6** Equation 13 indicates that the model trained using the TCMax loss does not require additional operations or modifications to the model structure during prediction.

## Paragraph 21 · from 21.5

**21.5 · p.6** Although the parameter count of the prediction head is generally much smaller compared to the encoders, for a large number of modalities M and a large batch size, this can still introduce significant additional computational overhead.
