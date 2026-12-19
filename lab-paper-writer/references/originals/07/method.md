# 07 · AOE · Method

[原稿 PDF](../papers/07-AOE.pdf) · [全部论文](../README.md)

Source pages　[p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp)

编号公式　[p. 3　式 1、式 2、式 3、式 4、式 5、式 6](method-p3.webp) · [p. 4　式 7、式 8、式 9、式 10、式 11](method-p4.webp) · [p. 5　式 12](method-p5.webp)

Paragraph → page　1 → 3 / 2 → 3 / 3 → 3 / 4 → 3 / 5 → 3 / 6 → 3 / 7 → 3 / 8 → 3 / 9 → 3 / 10 → 3 / 11 → 3 / 12 → 4 / 13 → 4 / 14 → 4 / 15 → 4 / 16 → 4 / 17 → 4 / 18 → 4 / 19 → 5

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.3** In this section, we first introduce the preliminaries of OOD detection.
**1.2 · p.3** We then provide a theoretical analysis showing that uniform outlier labels cause the over-softening effect and lead to a suboptimal separation margin.
**1.3 · p.3** Motivated by this, we propose Adaptive Confidence OE to recalibrate outlier labels via temperature scaling, followed by the optimization strategy and its extension to different OE-based methods.

## Paragraph 3 · from 3.1

**3.1 · p.3** OE-based methods improve OOD detection by introducing auxiliary outliers into the standard ID training.
**3.2 · p.3** During training, these outliers are explicitly supervised with uniform labels to maximize entropy, thereby regularizing the decision boundary in regions beyond the support of the ID distribution [14].

## Paragraph 5 · from 5.1

**5.1 · p.3** Separation between the DID and the DOOD is quantified by the discrepancy between their induced confidence distributions.

## Paragraph 6 · from 6.1

**6.1 · p.3** Based on Definition 1, effective OOD detection requires maintaining a sufficiently large separation margin between the confidence score distributions of ID and OOD samples [5,28].
**6.2 · p.3** However, the uniform supervision in Eq. (2) induces an inherent over-softening effect on model predictions for OOD samples.

## Paragraph 10 · from 10.1

**10.1 · p.3** Theorem 1 reveals an explicit trade-off in the separation margin.
**10.2 · p.3** Specifically, a moderate reduction of the prediction differences of OOD samples enlarges the separation margin via the first-order effect, whereas excessive contraction introduces a negative quadratic correction that diminishes the separation.

## Paragraph 11 · from 11.2

**11.2 · p.3** Let ztdenote the logits after training with scaled supervision.

## Paragraph 13 · from 13.1

**13.1 · p.4** Corollary 1 indicates that OE-based methods, corresponding to the extreme case T→∞, induces the strongest contraction.
**13.2 · p.4** In contrast, a properly chosen finite temperature can smooth OOD predictions while preserving stronger relations.
**13.3 · p.4** This observation motivates an adaptive mechanism for selecting the temperature to recalibrate outlier labels.
**13.4 · p.4** Detailed proofs are provided in Appendix.

## Paragraph 14 · from 14.1

**14.1 · p.4** Based on the above analysis, there exists an optimal temperature T∗ that balances the trade-off between smoothing OOD predictions and preserving the prediction differences across ID categories.
**14.2 · p.4** However, this optimal temperature cannot be computed explicitly during training.
**14.3 · p.4** To this end, we treat the temperature coefficient as a learnable parameter within the OOD detection model.
**14.4 · p.4** Fig. 2 illustrates the training framework of our proposal.

## Paragraph 15 · from 15.1

**15.1 · p.4** Temperature T is optimized to regulate the model’s prediction on OOD samples, encouraging the temperature-scaled predictions to align with a uniform distribution while aligning the model outputs with these softened targets so as to preserve the relation of OOD samples with respect to ID categories.

## Paragraph 18 · from 18.4

**18.4 · p.4** In practice, Eq. (9) is solved by alternating minimization [38, 39].

## Paragraph 18 · from 18.11

**18.11 · p.4** In the parameter update step, T(t+1) is treated as a constant, yielding a first-order approximation to the optimization objective.

## Paragraph 19 · from 19.1

**19.1 · p.5** AOE seamlessly adapts to diverse OE strategies.
**19.2 · p.5** For methods focused on generating synthetic OOD samples [16], we directly adopt the objective defined in Eq. (7).
**19.3 · p.5** Conversely, when leveraging auxiliary outlier classes [28], we align the predictive distribution over ID categories with a softened target distribution obtained via temperature scaling.
