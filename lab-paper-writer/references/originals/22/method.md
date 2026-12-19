# 22 · TaAM-CPT · Method

[原稿 PDF](../papers/22-TaAM-CPT.pdf) · [全部论文](../README.md)

Source pages　[p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp)

编号公式　[p. 3　式 1](method-p3.webp) · [p. 4　式 2、式 3、式 4、式 5、式 6](method-p4.webp) · [p. 5　式 7、式 8](method-p5.webp)

Paragraph → page　1 → 3 / 2 → 3 / 3 → 3 / 4 → 3 / 5 → 3,4 / 6 → 4 / 7 → 4 / 8 → 4 / 9 → 4 / 10 → 4,5 / 11 → 5 / 12 → 5

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.3** The overview architecture of our proposed TaAM-CPT is illustrated in Figure 2.

## Paragraph 2 · from 2.1

**2.1 · p.3** Unlike noun filters used in TAI-DPT [16] and PVP [58], we construct prompt templates to instruct LLMs to generate text sentences that contain the given labels, as shown in Figure 2.

## Paragraph 4 · from 4.2

**4.2 · p.3** This design avoids the diversity (e.g., singular and plural) caused by noun filtering, and avoids noun filtering to process the phrases describing video and audio.

## Paragraph 5 · from 5.1

**5.1 · p.3** We take video (V), audio (A), and image (I) modalities as examples to introduce TaAM-CPT and demonstrate its potential for extension toward unlimited modalities.

## Paragraph 5 · from 5.6

**5.6 · p.4** When a new modality emerges, a new modality-specific prompt pool will be created, avoiding affecting the already learned other prompt pools.
**5.7 · p.4** When a new label arises, a new class-specific prompt will also be added to each prompt pool, avoiding affecting the existing class-specific prompts.

## Paragraph 6 · from 6.3

**6.3 · p.4** However, these methods are designed for individual modalities and fail to utilize complementary information among multiple modalities.

## Paragraph 6 · from 6.5

**6.5 · p.4** Furthermore, we find CLIP and CLAP have superior representation abilities for image and audio, compared to ViCLIP for video, specifically reflected in the training loss and convergence speed of video modality.
**6.6 · p.4** Inspired by the discovery, we design an uni-directional learning strategy to use stronger modalities to guide the learning of weaker modalities.

## Paragraph 8 · from 8.1

**8.1 · p.4** To make it easier, we take image modality as an example to introduce intra-modal learning, and the same approach is applied to video and audio modalities.

## Paragraph 8 · from 8.11

**8.11 · p.4** Note that the prompt can be optimized directly without processing through any encoder or MLP.
**8.12 · p.4** Such a paradigm simplifies the design of the prompt and reduces the computational cost by half.
**8.13 · p.4** For the optimization of the prompt, we employ Ranking loss instead of InfoNCE or Cross-Entropy loss, since InfoNCE loss requires massive negative samples and high-cost softmax function to optimize well, Cross-Entropy loss only optimizes positive labels while ignoring loss from negative labels, leading to very slow convergence.

## Paragraph 8 · from 8.18

**8.18 · p.4** As a result, we can obtain the Ranking loss LV and LA and LI.

## Paragraph 8 · from 8.21

**8.21 · p.4** During training, we fix text encoders and optimize the modality-specific prompt pools by Eq. (5).
**8.22 · p.4** Note that the positive labels in Eq. (4) only contain positive image labels, while negative labels contain not only negative image labels but also labels from other modalities.
**8.23 · p.4** Other modalities’ labels serving as negative labels not only expand the number of negative pairs but also enhance the representational ability of the video modality.

## Paragraph 9 · from 9.1

**9.1 · p.4** The discrepancy in the information content of image, audio, and video modalities results in a significant modality gap between the aligned video and text modalities and subpar zero-shot classification performance.
**9.2 · p.4** Motivated by this phenomenon, we propose uni-directional contrastive learning, which guides the learning of weaker modalities using the stronger ones.
**9.3 · p.4** In this paper, we adaptively determine the weak modality during training based on the lowest validation performance.
**9.4 · p.4** Specifically, the video modality is treated as weak as its performance is always lower, and image and audio as stronger ones.

## Paragraph 9 · from 9.8

**9.8 · p.4** Note that the initialized prompt pool of each modality is identical, which means the prompt pool of the video modality contains video labels of size v, audio labels of size a, and image labels of size w.

## Paragraph 10 · from 10.1

**10.1 · p.4** We then present the uni-directional contrastive objective based on PV and PA.

## Paragraph 10 · from 10.3

**10.3 · p.4** And the ground truth for PV and PA of Nlabels is a diagonal matrix.

## Paragraph 10 · from 10.8

**10.8 · p.5** Note that the ground truth label yv2ais different from the label matrix in vanilla contrastive learning (i.e. identity matrix), where the first v+ wdiagonal elements are set to 0.
**10.9 · p.5** It indicates that the loss generated at these positions will be ignored when calculating the cross-entropy loss.

## Paragraph 10 · from 10.14

**10.14 · p.5** Consequently, we align the prompts of image labels in the video prompt pool with those in the image prompt pool, and the prompts of audio labels with those in the audio prompt pool.
**10.15 · p.5** These aligned image and audio prompts will be treated as negative labels for training video prompt pool in intra-modal learning, thereby expanding the number of negative pairs.
**10.16 · p.5** In addition, diagonal elements corresponding to video and image labels in the ground truth matrix are set to 0, which avoids affecting the learning of the prompt of video labels.
**10.17 · p.5** During training, we apply uni-directional contrastive learning to video-to-audio and video-to-image.

## Paragraph 11 · from 11.1

**11.1 · p.5** In this subsection, as illustrated in Figure 3, we discuss how intra- and inter-modal learning work well.
**11.2 · p.5** For inter-modal learning, we employ uni-directional contrastive learning, aligning “negative image/audio labels” from the “video prompt pool” with “positive/negative image labels” from the “image prompt pool” and “positive/negative audio labels” from the “audio prompt pool”.
**11.3 · p.5** We can actually treat this process as transferring knowledge from the “image/audio prompt pool” to the “video prompt pool”.
**11.4 · p.5** For intra-modal learning, take the image modality as an example.
**11.5 · p.5** Although the “negative labels” contain “negative image/video/audio labels” in the “image prompt pool”, these “negative video/audio labels” don’t require modality alignment.
**11.6 · p.5** The purpose is just to increase the number of negative samples, thereby learning more robust representations of “positive image labels”.
**11.7 · p.5** For the video modality, the “negative labels” come from aligned “negative image/audio labels” and “negative video labels” in the “video prompt pool”.

## Paragraph 12 · from 12.1

**12.1 · p.5** After learning the prompt pool of each modality, each prompt uniquely represents a specific class.
**12.2 · p.5** We take the video modality as an example to showcase the video classification.
**12.3 · p.5** Given an input video, we replace the video modality-specific text encoder in Figure 2 with the video encoder of ViCLIP to obtain the video feature.
**12.4 · p.5** Then, we directly calculate the similarity between the video feature and each prompt in the video prompt pool, and the prediction of the input video is the prompt with the highest similarity.
**12.5 · p.5** It can be seen that each prompt is calculated directly with the video features without any encoding processing, which significantly improves the inference speed of the model.
