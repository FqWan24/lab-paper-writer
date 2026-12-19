# 20 · Vision–Language Retrieval · Method

[原稿 PDF](../papers/20-Vision-Language-Retrieval.pdf) · [全部论文](../README.md)

Source pages　[p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp)

编号公式　[p. 4　式 1、式 2](method-p4.webp) · [p. 5　式 3](method-p5.webp)

Paragraph → page　1 → 3 / 2 → 3 / 3 → 3,4 / 4 → 4 / 5 → 4 / 6 → 4 / 7 → 4,5 / 8 → 5 / 9 → 5 / 10 → 5 / 11 → 5 / 12 → 5 / 13 → 5

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.3** To rebalance the vision-language retrieval, we aim to transfer the optimal instances’ structure from teacher networks to cross-modal model in learning matching representations.

## Paragraph 1 · from 1.3

**1.3 · p.3** In this paper, we concentrate on the image and text modalities, considering the effectiveness and feasibility, we adopt the cross-modal network following [35] and utilize the Swin Transformer [21]/BERT [20] for image/text modalities.
**1.4 · p.3** Notably, our method can be used as a plug-and-play module, so we can transform any state-of-the-art cross-modal network and independent networks in our framework, and more analyses are provided in the experiments part.

## Paragraph 2 · from 2.1

**2.1 · p.3** We investigate the phenomenon of imbalance between image and text modalities, specifically focusing on differences in modality sufficiency.
**2.2 · p.3** Proposition 2 in [16] indicates that modality sufficiency is correlated with the performance of the optimal model: greater insufficiency leads to poorer performance in single-modal models.
**2.3 · p.3** Hence, we assess modality sufficiency based on single-modal retrieval performance.
**2.4 · p.3** Specifically, we use the ResNet101 [36] and Swin Transformer (SwinT) [21] for training the image modality, and LSTM [37] and BERT [20] for the text modality.
**2.5 · p.3** The results are shown in Table I, which shows that text consistently outperforms images in single-modal retrieval across all datasets, indicating that the sufficiency of the text modality is greater than that of the image modality.
**2.6 · p.3** Consequently, we categorize text as the strong modality and image as the weak modality.

## Paragraph 3 · from 3.2

**3.2 · p.4** Specifically, in the S2W@Image setting, BERT serves as the teacher model and SWIN as the student model, with vision-language contrastive learning applied between them.
**3.3 · p.4** The results are presented in Table II.

## Paragraph 5 · from 5.1

**5.1 · p.4** Vision encoder produces fine-grained visual concept representations based on the SOTA Swin Transformer.

## Paragraph 6 · from 6.1

**6.1 · p.4** It refers to the cross-attention transformer, i.e., the text-oriented cross-attention transformer, which aims to harness the efficacy of interaction layers to process visual and textual representations.

## Paragraph 6 · from 6.7

**6.7 · p.4** As a result, the other modal representations (i.e., query) are fused with the self-representations (i.e., keys and values) at each attention layer Att(T) in Equation 1.

## Paragraph 7 · from 7.1

**7.1 · p.4** Cross-modal matching aims to learn consistent cross-modal representations, including vision-language contrastive learning (ITC) and vision-language matching (ITM).
**7.2 · p.4** Following X-VLM [35], ITC preliminarily learns cross-modal consistency representations by treating all samples equally and performing contrastive learning across every pair of samples within the batch, thereby facilitating the initial filtering of similar sample pairs prior to vision-language fusion.
**7.3 · p.4** In detail, we randomly sample a mini-batch of J pairs and calculate the in-batch image-to-text and text-to-image similarity.

## Paragraph 8 · from 8.1

**8.1 · p.5** Consistent with the X-VLM [35], ITM leverages hard negative sampling within the batch to predict whether a given image-text pair is a match, thereby enabling the learning of more refined margins.

## Paragraph 9 · from 9.1

**9.1 · p.5** We employ single-modal teacher models to guide the cross-modal model, implementing multi-granularity distillation that incorporates structural distillation [39] on top of representational distillation.

## Paragraph 10 · from 10.1

**10.1 · p.5** We construct advantaged teacher models for two modalities, which aim to transfer structural knowledge for the cross-modal network in learning matching representations.
**10.2 · p.5** Note that traditional single-modal contrastive learning usually pre-trains models pairwisely, leading to some semantically similar instances being regarded as antagonistic pairs.
**10.3 · p.5** Therefore, inspired by [40], we employ unsupervised prototype-aware contrastive learning for preserving the single-modal structure, which can distinguish intra- and inter-cluster pairs with a distance regularization.
**10.4 · p.5** Given that labels may be available in practical scenarios, we investigate the impact of the teacher model under supervised learning.
**10.5 · p.5** Furthermore, we examine the performance of pre-trained models, DINO [41] and T5 [42].

## Paragraph 11 · from 11.1

**11.1 · p.5** At the single-modal representation level, we employ contrastive learning to narrow the expression gap between the student model and the teacher model, thereby mitigating the influence on single-modal representations during cross-modal matching.
**11.2 · p.5** Specifically, with the randomly sampled batch pairs J, we calculate the similarity between the output of the visual model and the visual teacher model, as well as the output of the language model and the language teacher model.
**11.3 · p.5** Each anchor instance’s single-modal representations, paired with the corresponding teacher model output, form positive pairs, while the instances from the batch form negative pairs.

## Paragraph 11 · from 11.8

**11.8 · p.5** And pt2t(T) is defined similarly.
**11.9 · p.5** The liic and lttc aims to align the single-modal representations of each instance with their corresponding teacher model outputs.

## Paragraph 12 · from 12.1

**12.1 · p.5** As shown in Fig. 3, we calculate the relational similarity matrices SI, ST , SIT for two modal independent networks and the cross-modal network, by computing the distances of data examples in the mini-batch.

## Paragraph 12 · from 12.4

**12.4 · p.5** For measuring the teacher-student relational consistency, we adopt the Mean Absolute Error (MAE) between two matrices, which aims to find subtler differences by considering matrices as high-dimensional objectives rather than simple aggregations.

## Paragraph 12 · from 12.7

**12.7 · p.5** This effectively alleviates the disruption of structural information during modal alignment.

## Paragraph 13 · from 13.1

**13.1 · p.5** In summary, we combine cross-modal matching loss and distillation objectives to study the common cross-modal representations, which can reduce the cross-modal gap and preserve structure simultaneously.
