# 08 · ADTE · Method

[原稿 PDF](../papers/08-ADTE.pdf) · [全部论文](../README.md)

Source pages　[p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp) · [p. 6](method-p6.webp) · [p. 7](method-p7.webp)

编号公式　[p. 3　式 1](method-p3.webp) · [p. 4　式 2、式 3、式 4、式 5](method-p4.webp) · [p. 5　式 6、式 7、式 8](method-p5.webp) · [p. 6　式 9、式 10、式 11、式 12](method-p6.webp) · [p. 7　式 13](method-p7.webp)

Paragraph → page　1 → 3 / 2 → 3 / 3 → 3 / 4 → 4 / 5 → 4 / 6 → 4 / 7 → 4 / 8 → 4,5 / 9 → 5 / 10 → 5 / 11 → 5 / 12 → 5 / 13 → 5 / 14 → 5 / 15 → 5 / 16 → 5 / 17 → 6 / 18 → 6 / 19 → 6 / 20 → 6 / 21 → 6,7

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 3 · from 3.1

**3.1 · p.3** In information theory, Shannon Entropy (SE, (Shannon, 1948)) is commonly used to quantify uncertainty.

## Paragraph 3 · from 3.6

**3.6 · p.3** However, due to the inherent prediction bias of models like CLIP, the estimated SE values for head or tail categories are themselves biased.

## Paragraph 4 · from 4.1

**4.1 · p.4** Unlike TPT (Shu et al., 2022), which uses high-confidence views to update the model’s prompts during TTA, Zero (Farina et al., 2024) simplifies the TTA process.
**4.2 · p.4** It argues that the updated model’s prediction remains invariant under entropy minimization, which allows the final prediction to be obtained by directly aggregating the high-confidence views.
**4.3 · p.4** The model then immediately adapts to the next test instance.

## Paragraph 5 · from 5.2

**5.2 · p.4** In the real world, such as with biased model predictions, this additive property does not hold.

## Paragraph 5 · from 5.7

**5.7 · p.4** We first demonstrate that TE possesses the following crucial properties, which make SE the lower bound in performance for TE.

## Paragraph 6 · from 6.3

**6.3 · p.4** We denote the Top-K Cumulative Reliability TcrK as the sum of the K highest similarity scores.

## Paragraph 7 · from 7.3

**7.3 · p.4** See the Appendix B.1 for the detailed proof.
**7.4 · p.4** Property 1 demonstrates that TE is a generalization of SE, as illustrated in Figure 2 for a case with two classes.

## Paragraph 8 · from 8.6

**8.6 · p.5** See the Appendix B.2 for the detailed experimental analysis.
**8.7 · p.5** Property 2 indicates that, in contrast to SE, TE tends to select views with higher TcrK, and the corresponding ground truth has a higher similarity level.

## Paragraph 9 · from 9.1

**9.1 · p.5** With the theoretical properties of TE established, we now investigate how its additional parameter q can mitigate the biased entropy effect observed with SE in VLMs.

## Paragraph 10 · from 10.6

**10.6 · p.5** The numerical value of F(p, q) reflects the degree to which TE corrects the bias entropy of SE.

## Paragraph 15 · from 15.1

**15.1 · p.5** See the Appendix B.3 for the detailed proof.
**15.2 · p.5** Based on Property 1 (when q →1, TE and SE become equivalent), conclusions (2) and (4) are not applicable.

## Paragraph 16 · from 16.1

**16.1 · p.5** A limitation of the standard TE formulation is that q is a manually-tuned hyperparameter.

## Paragraph 16 · from 16.3

**16.3 · p.5** As shown in Figure 3, the optimal q varies across different test distributions, making manual tuning impractical in a streaming environment.
**16.4 · p.5** To address this, we generalize TE into Adaptive Debiasing Tsallis Entropy (ADTE), which customizes a class-specific parameter ql for each category l, allowing the model to adapt to any test distribution.

## Paragraph 17 · from 17.2

**17.2 · p.6** The magnitude of this correction depends directly on the prediction bias of the category.

## Paragraph 18 · from 18.1

**18.1 · p.6** Therefore, the class-specific parameter ql can be calculated indirectly by estimating the bias for each category.
**18.2 · p.6** We adopt the bias estimation method from Frolic (Zhu et al., 2024) as follows.

## Paragraph 21 · from 21.6

**21.6 · p.7** After computing the class-specific parameter ql, we plug it into Equation 8 to calculate HADTE for each augmented view, which is then used to select high-confidence views.
**21.7 · p.7** After obtaining the probability distributions of the selected high-confidence views, we simply average (aggregate) these distributions to produce the final prediction.
