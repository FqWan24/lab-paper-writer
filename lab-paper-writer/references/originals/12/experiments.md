# 12 · BSS · Experiments

[原稿 PDF](../papers/12-BSS.pdf) · [全部论文](../README.md)

Source pages　[p. 5](experiments-p5.webp) · [p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp)

图表　[p. 6　表 1、表 2](experiments-p6.webp) · [p. 7　表 3、图 3、图 4](experiments-p7.webp)

Paragraph → page　1 → 5 / 2 → 5 / 3 → 5 / 4 → 5 / 5 → 5 / 6 → 5,6 / 7 → 6 / 8 → 6 / 9 → 6,7 / 10 → 7 / 11 → 7 / 12 → 7

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.5** We validate our proposed method on six widely used datasets, including CREMA-D [Cao et al., 2014], Kinetics-Sounds [Arandjelovic and Zisserman, 2017], VGGSound [Chen et al., 2020], Twitter2015 [Yu and Jiang, 2019], Sarcasm [Cai et al., 2019], and NVGesture [Molchanov et al., 2016].
**1.2 · p.5** Among them, CREMA-D, Kinetics-Sounds, and VGGSound contain both audio and video modalities.
**1.3 · p.5** CREMA-D includes 7,442 video clips across six emotional categories, with 6,698 clips for training and 744 for testing.
**1.4 · p.5** Kinetics-Sounds is categorized into 31 distinct actions, split into 15,000 for training, 1,900 for validation, and 1,900 for testing.
**1.5 · p.5** VGGSound provides 168,618 videos for training and validation, along with 13,954 videos for testing.
**1.6 · p.5** Moreover, Twitter2015 and Sarcasm datasets involve both image and text modalities.
**1.7 · p.5** Twitter2015 comprises 5,338 text-image pairs, divided into 3,179 for training, 1,122 for validation, and 1,037 for testing.
**1.8 · p.5** Sarcasm contains 24,635 text-image pairs, allocated as 19,816 for training, 2,410 for validation, and 2,409 for testing.

## Paragraph 2 · from 2.1

**2.1 · p.5** We conduct a comprehensive comparison of BSS with two types of baselines: vanilla fusion methods and multi-modal rebalance approaches.
**2.2 · p.5** The former includes Concat, Affine [Perez et al., 2018], Channel, ML-LSTM [Nie et al., 2021], Sum, Weight, and ETMC [Han et al., 2023].

## Paragraph 3 · from 3.1

**3.1 · p.5** Following [Peng et al., 2022; Hua et al., 2024], we utilize accuracy (ACC), mean average precision (MAP), and Macro F1-score (Mac-F1) as evaluation metrics.
**3.2 · p.5** ACC measures the ratio of correct predictions to total predictions.

## Paragraph 4 · from 4.1

**4.1 · p.5** Following [Fan et al., 2023], for audio-video datasets, we use ResNet18 [He et al., 2016] as the backbone to encode each modality.
**4.2 · p.5** For text-image datasets, we employ ResNet50 for images and BERT [Devlin et al., 2019] for text processing.
**4.3 · p.5** For the trimodal dataset NVGesture, we follow the setup of [Wu et al., 2022] and adopt the I3D [Carreira and Zisserman, 2017] as the unimodal backbone.
**4.4 · p.5** To ensure fairness, all methods use the same backbone during training.

## Paragraph 4 · from 4.7

**4.7 · p.5** The batch size is set to 64 for CREMA-D and Kinetics-Sounds, 16 for VGGSound, and 2 for NVGesture.

## Paragraph 5 · from 5.1

**5.1 · p.5** We conduct comprehensive comparisons to assess the superiority of our proposed method in addressing the imbalanced MML problem.
**5.2 · p.5** The classification performance across all datasets is reported in Table 1 and Table 2, where “BSS-H” and “BSS-L” denote the proposed method with the heuristic scheduler and learning-based scheduler, respectively.

## Paragraph 6 · from 6.2

**6.2 · p.5** Unimodal performance may outperform multi-modal joint training.

## Paragraph 6 · from 6.4

**6.4 · p.6** Most multi-modal rebalance approaches demonstrate significant improvements over vanilla fusion methods.

## Paragraph 6 · from 6.6

**6.6 · p.6** Compared to all baselines, including both vanilla fusion methods and multi-modal rebalance approaches, our proposed method achieves the best performance by a large margin across all metrics.
**6.7 · p.6** It can be observed that BSS-L delivers significant performance improvements on both the CREMA-D and Kinetics-Sounds datasets.

## Paragraph 7 · from 7.1

**7.1 · p.6** In addition, we present a comparison with SOTA baselines on the NVGesture dataset.

## Paragraph 8 · from 8.1

**8.1 · p.6** To further evaluate the generality of our method, we conduct experiments on the large-scale VGGSound dataset.

## Paragraph 9 · from 9.1

**9.1 · p.6** We conduct ablation studies to verify the effectiveness of using different criteria for sample evaluation, namely unimodal prediction similarity (PreSim) and training loss (Loss).

## Paragraph 9 · from 9.6

**9.6 · p.7** By integrating “PreSim” and “Loss”, BSS-L achieves the best performance.

## Paragraph 10 · from 10.4

**10.4 · p.7** This shows that proper unimodal learning has a promoting effect, but over-considering unimodal optimization may hinder multi-modal interactions.

## Paragraph 11 · from 11.1

**11.1 · p.7** We further explore the robustness of the large pre-trained model on text-image datasets.
**11.2 · p.7** We replace each modality encoder with the corresponding encoder pre-trained by CLIP [Radford et al., 2021] and fine-tune the model.
**11.3 · p.7** The results are shown in Figures 3 (c) and (d), where “CLIP+MLA” and “CLIP+Ours” represent the use of MLA and our approach, respectively.

## Paragraph 12 · from 12.1

**12.1 · p.7** We investigate whether our method can effectively distinguish between balanced and imbalanced samples in a randomly ordered sequence.
