# 09 · TCMax · Experiments

[原稿 PDF](../papers/09-TCMax.pdf) · [全部论文](../README.md)

Source pages　[p. 7](experiments-p7.webp) · [p. 8](experiments-p8.webp) · [p. 9](experiments-p9.webp)

图表　[p. 8　表 1、表 2、图 3](experiments-p8.webp) · [p. 9　表 3、表 4、图 4](experiments-p9.webp)

Paragraph → page　1 → 7 / 2 → 7 / 3 → 7 / 4 → 7,8 / 5 → 8 / 6 → 8 / 7 → 9 / 8 → 9 / 9 → 9

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.7** CREMA-D (Cao et al., 2014) encompasses 7, 442 audio-visual clips from 91 actors expressing six emotions, with emotion labels determined by 2, 443 crowd-sourced raters.
**1.2 · p.7** Kinetics-Sounds (KS) (Arandjelovic & Zisserman, 2017), a subset of Kinetics (Kay et al., 2017) dataset, includes 19, 000 10s videos across 31 human action labels, annotated manually through Mechanical Turk.
**1.3 · p.7** AVE (Tian et al., 2018) focuses on localizing audio-visual events in 4, 143 10s videos across 28 labels, sourced from YouTube with frame-level labeling for both audio and visual components.
**1.4 · p.7** VGGSound (Chen et al., 2020a) is a large dataset of 309 labels, with 10s videos that exhibit clear audio-visual correlations.
**1.5 · p.7** It contains 152, 638 training videos and 13, 294 testing videos.
**1.6 · p.7** UCF101 (Soomro, 2012) comprises 13, 320 videos from 101 action labels.
**1.7 · p.7** The clips, ranging from 3s to 10s, are split into a training set with 9, 537 clips and a testing set with 3, 783 clips, utilizing the official train-test split.

## Paragraph 2 · from 2.1

**2.1 · p.7** For all audio-visual datasets, we follow the same setting as in the previous study (Peng et al., 2022), selecting ResNet-18 (He et al., 2016) as the encoder for both audio and visual modalities, and training it from scratch.

## Paragraph 2 · from 2.3

**2.3 · p.7** For the visual modality, we extract images from videos at 1 fps and use one image as input for the CREMA-D dataset, and four images as input for the AVE, Kinetics-Sounds, and VGGSound datasets.
**2.4 · p.7** For the UCF101 dataset, we extract frames and optical flow data from the videos at 1 fps, using 3 RGB frames and 3 optical flow frames for each sample.
**2.5 · p.7** We use ResNet-18 as the backbone for both RGB and optical flow modalities and train ResNet-18 from scratch as their backbone.
**2.6 · p.7** We utilize SGD (Robbins & Monro, 1951) with 0.9 momentum and 1e−4 weight decay as the optimizer for all experiments.
**2.7 · p.7** We set (learning rate, mini-batch size, epochs) to (1e−3, 64, 200) for CREMA-D and KS, (1e−3, 32, 200) for AVE, (1e−3, 64, 100) for VGGSound, and (1e−3, 32, 400) for UCF101.

## Paragraph 4 · from 4.1

**4.1 · p.7** Table 1 presents testing accuracy of using a single modality and combining modalities (i.e., Multi).
**4.2 · p.7** First, joint learning shows severe modality imbalance, with one modality significantly underperforming, and generally yields worse results than alternatives.

## Paragraph 4 · from 4.4

**4.4 · p.8** Third, unimodal-based methods prevent overfitting and sometimes outperform pure unimodal learning, while achieving the highest single-modal accuracy.

## Paragraph 5 · from 5.1

**5.1 · p.8** To investigate the correlation of prediction outcomes across modalities, we calculate the average Jensen–Shannon divergence (JS-divergence) between the prediction results of two separate modalities in Table 2.
**5.2 · p.8** This metric quantifies the degree of correlation in predictions between the two modalities, with a lower JS-divergence signifying a stronger correlation.

## Paragraph 6 · from 6.1

**6.1 · p.8** We first explore the effect of sampling different numbers of negative pairs, as mentioned in Equation 15.
**6.2 · p.8** Figure 3a shows that, for the CREMA-D dataset, the accuracy of TCMax rises with an increase in the number of negative pair samplings, achieving optimal performance at 1024.

## Paragraph 7 · from 7.1

**7.1 · p.9** Here, we visualize how TCMax effectively mitigates the risk of overfitting.
**7.2 · p.9** As depicted in Figure 4, on both the CREMA-D and UCF101 datasets, TCMax loss remains consistently higher than that for joint and unimodal learning, which prevents the model parameters from updating at all.

## Paragraph 8 · from 8.1

**8.1 · p.9** In Table 3, we compute the average entropy predictions by single modality and the ratio between strong and weak modalities.
**8.2 · p.9** This reflects the model’s ability to balance predictions across different modalities.
**8.3 · p.9** Typically, a lower ratio indicates a more equitable contribution from both modalities.

## Paragraph 9 · from 9.1

**9.1 · p.9** As shown in Table 4, we adopt CLIP (Radford et al., 2021) as the frozen feature encoder for both image and text modalities on the MVSA dataset.
**9.2 · p.9** During training, only the multimodal classifier is optimized while keeping the encoder parameters fixed.
