# 18 · MDCEE · Method

[原稿 PDF](../papers/18-MDCEE.pdf) · [全部论文](../README.md)

Source pages　[p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp) · [p. 6](method-p6.webp)

编号公式　[p. 4　式 1、式 2、式 3、式 4、式 5](method-p4.webp) · [p. 5　式 6、式 7、式 8、式 9、式 10、式 11、式 12、式 13、式 14](method-p5.webp)

Paragraph → page　1 → 3 / 2 → 3 / 3 → 3 / 4 → 4 / 5 → 4 / 6 → 4 / 7 → 4 / 8 → 4 / 9 → 4 / 10 → 4 / 11 → 4 / 12 → 4,5 / 13 → 5 / 14 → 5 / 15 → 5 / 16 → 5 / 17 → 5 / 18 → 5 / 19 → 5 / 20 → 5

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 3 · from 3.1

**3.1 · p.3** In recent years, the rapid progress of large-scale pretrained VLMs has substantially advanced OSSL.
**3.2 · p.3** Most existing OSSL methods [17] leverage the vision and text encoders of pretrained VLMs to obtain modality-specific embeddings.

## Paragraph 7 · from 7.2

**7.2 · p.4** We use patch-text similarity as a class-relevance prior.

## Paragraph 10 · from 10.1

**10.1 · p.4** We next investigate how fine-grained visual cues can be integrated into the text modality to enhance ID-OOD discrimination.
**10.2 · p.4** For coarse-grained textual cues, we incorporate fine-grained visual features from the same class to enrich semantic specificity, while simultaneously contrasting them with visually dissimilar features from other classes to promote class separability in the joint embedding space.

## Paragraph 12 · from 12.1

**12.1 · p.4** Simultaneously, we inject fine-grained visual cues from different classes into the base textual cue.

## Paragraph 12 · from 12.4

**12.4 · p.5** Here we use the notation “←” to indicate that an element is randomly chosen from a given set.

## Paragraph 13 · from 13.1

**13.1 · p.5** By injecting fine-grained visual cues from both similar and dissimilar classes into the textual side, we enable a more robust contrastive learning mechanism.

## Paragraph 14 · from 14.1

**14.1 · p.5** For unlabeled data, we adopt the standard consistency regularization paradigm with confidence-based filtering to exclude OOD samples from pseudo-labeling.

## Paragraph 17 · from 17.1

**17.1 · p.5** By enforcing contrastive alignment, this mechanism encourages the model to focus on distinctive class-specific cues rather than coarse semantics shared across similar classes.

## Paragraph 18 · from 18.1

**18.1 · p.5** The alignment module serves to bridge the modality gap between patch-level visual tokens and textual embeddings, facilitating accurate memory bank updates.

## Paragraph 19 · from 19.1

**19.1 · p.5** At the same time, based on the memory bank, we optimize the parameters of the fusion module.
