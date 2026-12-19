# 20 · Vision–Language Retrieval · Related Work

[原稿 PDF](../papers/20-Vision-Language-Retrieval.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** To learn matching representations of heterogeneous modalities, a large number of vision-language retrieval models are proposed [23, 24, 25, 26].
**1.2 · p.2** Traditional approaches [1, 6, 8, 9, 27] always utilize dual architecture, where the image and text modalities are separately embedded into a common space and then maximize the cross-modal representation similarity.
**1.3 · p.2** For example, [8] built two independent modal encoders (i.e., VGG19 for image and GRU for text), and incorporated hard negatives in the triplet loss function; [6] further utilized the Faster R-CNN for image modality, and discovered the full latent alignments using both image regions and words in a sentence as context; CLIP [28] employed a large-scale contrastive pre-training approach to effectively align vision and language modalities; [29] applied contrastive learning to cross-modal hashing using a momentum-based optimizer and a cross-modal ranking learning loss.
**1.4 · p.2–3** These approaches can efficiently benefit from numerous simple modal interactions such as dot products or shallow attention layers [10].
**1.5 · p.3** In contrast, inspired by the significant advances in language understanding led by Transformers [20], SOTA retrieval models turn to employ large vision-language transformers for modal interaction [1, 30].
**1.6 · p.3** For example, [30] developed a large-scale cross-modal encoder with five diverse representative pre-training tasks; [1] processed both visual and textual inputs that interact through co-attention transformer layers; [31] introduced a contrastive loss to align the image and text representations before fusing through cross-modal attention.
**1.7 · p.3** In these approaches, vision and language inputs are fed into a unified or separate cross-modal attention branch to compute the similarity between them, thereby obtaining more similar cross-modal representations.
**1.8 · p.3** However, we experimentally observe that the learned matching representations from cross-modal retrieval approaches will be affected when existing imbalanced modalities.

## Paragraph 2

**2.1 · p.3** The important assumption behind cross-modal methods is the modal balance, i.e., it typically assumes that each modality can well represent other modalities [17].
**2.2 · p.3** However, in real-world scenarios, factors such as data noise multi-modal data [16], heterogeneity of multi-modal data and missing multi-modal data can lead to modality imbalance.
**2.3 · p.3** For instance, the noise can impact the model’s ability to learn effective information, resulting in the sufficiency of different modalities is various, leading to the existence of strong and weak modalities [18, 19].
**2.4 · p.3** In traditional cross-modal matching constraints, strong and weak modalities will interact with each other, and it is difficult to control the strong modal structure from being affected by the weak modality when exiting a large cross-modal divergence.
**2.5 · p.3** This problem leads to multi-modal joint training being hard and has been researched in multi-modal fusion for classification tasks, [32, 33, 34] observed that the best single-modal network often outperforms the multi-modal networks.
**2.6 · p.3** Therefore, [32] proposed to estimate the single modal generalization and overfitting speeds to calibrate the learning through loss re-weighing; [33] promoted reliability and robustness by integrating evidence that explained the prediction of each modality; [34] chose to slow down the learning rate of the mighty modality by online modulation to lessen the inhibitory effect on the other modality.
**2.7 · p.3** Nevertheless, these methods only focus on multi-modal fusion tasks by learning complementary information, which is different from the cross-modal retrieval for learning matching representations.
