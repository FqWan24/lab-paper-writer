# 18 · MDCEE · Experiments

[原稿 PDF](../papers/18-MDCEE.pdf) · [全部论文](../README.md)

Source pages　[p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp) · [p. 8](experiments-p8.webp) · [p. 9](experiments-p9.webp) · [p. 10](experiments-p10.webp)

图表　[p. 7　表 1、表 2](experiments-p7.webp) · [p. 8　表 3、表 4、图 3](experiments-p8.webp) · [p. 9　表 5、图 4](experiments-p9.webp) · [p. 10　图 5](experiments-p10.webp)

Paragraph → page　1 → 6 / 2 → 6 / 3 → 6 / 4 → 6,7 / 5 → 7 / 6 → 7,8 / 7 → 8 / 8 → 8 / 9 → 8 / 10 → 8 / 11 → 8 / 12 → 8 / 13 → 8 / 14 → 9 / 15 → 9 / 16 → 9 / 17 → 9 / 18 → 9,10 / 19 → 10

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.6** We evaluate the proposed approach on five widely-used fine-grained benchmark datasets: CUB-200-2011 [28], Stanford Dogs [13], Stanford Cars [14], FGVC-Aircraft [22] and Semi-Aves [27].
**1.2 · p.6** We follow the data split strategy from literature [17].
**1.3 · p.6** Specifically, we designate the odd classes as in-distribution classes and the even classes as out-of-distribution classes to minimize domain mismatch between ID and OOD categories.
**1.4 · p.6** For each ID class, we randomly select 5 or 20 samples from the training set as labeled data, using the remaining training samples as unlabeled data.

## Paragraph 2 · from 2.1

**2.1 · p.6** Following previous works [19, 17], we report two key metrics: (1) classification accuracy on ID classes, which measures the model’s ability to correctly classify known categories; (2) open-set classification balanced accuracy, which evaluates ID recognition and OOD detection in a unified metric.
**2.2 · p.6** Specifically, we treat all unseen classes as a single extra category (i.e., the (C+1)-th class), and report the macro-averaged recall over all C+1 classes.
**2.3 · p.6** Additionally, we evaluate OOD detection performance using the Area Under the Receiver Operating Characteristic curve (AUROC) and the false positive rate at a true positive rate of 95% (FPR95) [20].

## Paragraph 3 · from 3.1

**3.1 · p.6** To illustrate the effectiveness of our method on fine-grained OSSL, we compare it with representative vision-language baselines and recent CLIP-driven OSSL approaches.
**3.2 · p.6** Specifically, we adopt CLIP [24] as the primary baseline and report its zero-shot performance without fine-tuning.
**3.3 · p.6** In addition to the CLIP baseline, we consider representative prompt-learning baselines such as CoOp [41], PLOT [3], MaPLe [12] and TextRefiner [32].
**3.4 · p.6** We also include LoCoOp [23], a prompt-learning method originally proposed for few-shot OOD detection.
**3.5 · p.6** Additionally, we evaluate parameter-efficient CLIP adaptation methods, including CLIP-Adapter [4] and CLIP-LoRA [39].

## Paragraph 4 · from 4.1

**4.1 · p.6** We adopt a pretrained ViT-B/16 CLIP model as the backbone.

## Paragraph 4 · from 4.3

**4.3 · p.7** For the base prompt, we set the learnable textual prompt length to 16, following the setting in CoOp [41].
**4.4 · p.7** All models are trained for 51,200 iterations with a batch size of 32 and a learning rate of 0.002.

## Paragraph 5 · from 5.1

**5.1 · p.7** Table 1 reports the ID classification accuracy of CLIP-based methods on four fine-grained benchmarks with varying labeled set sizes.
**5.2 · p.7** Our approach consistently achieves the best results across all datasets and label regimes.
**5.3 · p.7** Notably, on CUB-200-2011 with only 5 labeled samples per class, we achieve 88.09% accuracy, surpassing the strongest prior approach CFSG-CLIP (84.73%) by 3.36%.
**5.4 · p.7** We observe similarly consistent gains on other datasets, e.g., our approach improves over CFSG-CLIP by 1.03% on Stanford Dogs (5 samples: 86.51% vs. 85.48%) and achieves the best performance on FGVC Aircraft under both 5 samples (61.91%) and 20 samples (73.90%) settings.
**5.5 · p.7** These results validate the effectiveness of our memory-driven contrastive embedding enhancement approach.

## Paragraph 6 · from 6.1

**6.1 · p.7** Table 2 summarizes the open-set classification balanced accuracy on four fine-grained benchmarks under the same OSSL setting.
**6.2 · p.7** Our approach achieves the best balanced accuracy across all datasets and label regimes, demonstrating superior open-set recognition capability under limited supervision.
**6.3 · p.7** On FGVC Aircraft with 20 labeled samples per class, our approach reaches 73.30% balanced accuracy, outperforming CFSG-CLIP (72.13%) by 1.17%.
**6.4 · p.7** The gains persist in the 5 samples setting, where our approach achieves 60.70% balanced accuracy compared to 59.92% for CFSG-CLIP.

## Paragraph 7 · from 7.1

**7.1 · p.8** We further evaluate our method on Semi-Aves under two unlabeled-data settings: ID samples only (Uin) and a mixture of ID and OOD samples (Uin +Uout).

## Paragraph 8 · from 8.1

**8.1 · p.8** To directly assess OOD detection performance, we report two standard OOD detection metrics, AUROC and FPR95, in Table 4.
**8.2 · p.8** We compare our method against CFSG-CLIP, the strongest baseline for fine-grained OSSL.
**8.3 · p.8** Dogs, Cars, CUB, and Aircraft denote Stanford Dogs, Stanford Cars, CUB-200-2011, and FGVC-Aircraft, respectively.

## Paragraph 14 · from 14.1

**14.1 · p.9** We progressively incorporate our proposed loss functions to validate their effectiveness.
**14.2 · p.9** As shown in Rows 1-3 of Table 5, each component consistently improves the final performance.
**14.3 · p.9** Incorporating the consistency regularization loss LCON increases ID accuracy from 87.80% to 91.27% and balanced accuracy from 86.85% to 90.30%.

## Paragraph 15 · from 15.1

**15.1 · p.9** Rows 4-6 of Table 5 examine the role of the alignment module g(·) in bridging the modality gap between patch-level visual tokens and textual embeddings.
**15.2 · p.9** Without the alignment module, the model achieves 86.64% ID accuracy and 84.97% balanced accuracy using only LCE.

## Paragraph 16 · from 16.1

**16.1 · p.9** Rows 7-9 of Table 5 evaluate the contribution of memory update strategy.
**16.2 · p.9** When the memory bank is updated only with labeled samples, the model achieves 91.69% ID accuracy and 90.62% balanced accuracy.

## Paragraph 18 · from 18.1

**18.1 · p.9** As shown in Figure 4 (a), using base textual embeddings results in substantial overlap between ID and OOD distributions, indicating that generic text templates lack sufficient discriminative information to separate the two.

## Paragraph 19 · from 19.1

**19.1 · p.10** We further compare different poisoning strategies and visual memory bank designs in Figure 5.
**19.2 · p.10** Figure 5(a) compares random and nearest-negative sampling for constructing poisoned textual embeddings.
**19.3 · p.10** Random sampling achieves higher negative-class coverage and sampling entropy, exposing the model to more diverse visual cues and providing richer contrastive signals during training.
**19.4 · p.10** The higher ID and balanced accuracy further support the effectiveness of diverse negative sampling.
**19.5 · p.10** Figure 5(b) compares global image features, random patches, and top-K patches for memory construction.
**19.6 · p.10** Top-K patches perform best across all three metrics, supporting the use of patch-text similarity as a class-relevance prior for memory construction.
**19.7 · p.10** Figure 5(c) evaluates the effect of the number of memory slots per class.
