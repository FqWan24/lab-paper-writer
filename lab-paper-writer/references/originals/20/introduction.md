# 20 · Vision–Language Retrieval · Introduction

[原稿 PDF](../papers/20-Vision-Language-Retrieval.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** IN re-examining current vision-language retrieval tasks [1, 2, 3], approaches typically focus on searching images for given texts or retrieving texts from image queries [4].
**1.2 · p.1** Unlike single-modal retrieval, the primary challenge in vision-language retrieval lies in the semantic divergence of heterogeneous data, necessitating effective constraints to ensure the consistency between two modal representations [5].

## Paragraph 2

**2.1 · p.1** To solve this problem, state-of-the-art (SOTA) approaches [6, 7] usually adopt various modal interaction modules to govern the matching of aligned modal representations for each instance, i.e., pulling cross-modal representations closer while distancing them from other instances.
**2.2 · p.1** Initial methods are dual-encoder approaches [1, 6, 8, 9], in which the two modalities interact at the output level.
**2.3 · p.1** These methods typically build independent embedding networks for each modality, and then design coarse-grained (e.g., global-level [8]) or fine-grained (e.g., region-level [6, 10, 11] and graph-level [12]) similarity functions to measure the matching degree of cross-modal output representations.
**2.4 · p.1** With the development of transformer-based architectures, vision-language transformers are proposed [13], in which the two modalities interact from the input level.
**2.5 · p.1** These methods adopt the deep transformer as a modal interaction module to collectively model the concatenation of two modal inputs, which can allow cross-modal instances to represent each other effectively.

## Paragraph 3

**3.1 · p.1** Cross-modal matching representation learning [15] can be regarded as a variant of unsupervised single-modal contrastive learning, with the aligned modal instances serving as the positive anchors.
**3.2 · p.1** However, experiments suggest that the effectiveness of aligned modal instances is inferior to the data augmentation technique in single-modal contrastive learning.
**3.3 · p.1–2** This discrepancy arises from the noise interference and modality insufficiency in real applications [16, 17], leading to notorious modality imbalance phenomenon [18, 19].
**3.4 · p.2** Here, the modality with greater sufficiency is defined as strong modality [19], while the less sufficient one is termed weak modality.
**3.5 · p.2** In real-world applications, we can employ the performance of the optimal single-modal model to assess the “strength” of a modality [16].
**3.6 · p.2** We use an experiment for illustration in Fig. 1.
**3.7 · p.2** From Fig. 1, we observe that the text-to-text (T2T) retrieval performance of the text model BERT [20] consistently outperformed the image-to-image (I2I) retrieval performance of the vision model Swin Transformer (SwinT) [21], designating text as the “strong” modality and image as the “weak” modality.
**3.8 · p.2** Furthermore, a simultaneous decrease in the expressive capabilities of both the weak and strong modalities, as shown in Fig. 1(a), and a slight improvement in the performance of the weak modality, accompanied by a severe decline in the performance of the strong modality, as shown in Fig. 1(b).
**3.9 · p.2** This suggests that enforcing cross-modal consistency learning disrupts the optimal instance structure within single-modal spaces, thereby diminishing the accuracy of similarity-based retrieval.
**3.10 · p.2** This issue is further evident in the t-SNE [22] visualization in Fig. 2, where the structural information in the text of BLIP* and ViT2Bert is partially compromised compared with the best text retrieval model BERT.

## Paragraph 4

**4.1 · p.2** To address the modal imbalance problem, coined as the information gap between the two modalities, we propose a shift from exact instance-level modal matching to the structure preservation of the learned representations in cross-modal representation learning.
**4.2 · p.2** In particular, we design a multi-granularity distillation module to rebalance cross-modal matching, which improves instance-level matching through representation-level and structure-aware distillation to construct better latent structures.
**4.3 · p.2** The newly introduced geometric consistency can promote geometric symmetry in the latent common space.
**4.4 · p.2** Specifically, for inter- and intra-modal structure preservation, we introduce two modal-independent teacher networks, which can jointly distill the cross-modal model using the designed relational matching.
**4.5 · p.2** Moreover, to obtain the optimal instances’ relationships from teacher models, we adaptively learn the fusion coefficient of two teachers.
**4.6 · p.2** In summary, the main contributions of this paper are as follows:

## Paragraph 5

**5.1 · p.2** We analyze the impact of the exact matching on cross-modal retrieval tasks.
**5.2 · p.2** We show that reducing the modal gap at the instance-level does not always ensure better latent structure particularly when dealing with imbalanced modalities.
**5.3 · p.2** Instead, a large information gap between the modalities can hurt the performance.

## Paragraph 6

**6.1 · p.2** We advocate preserving both semantic and structural consistency, and propose the multi-granularity distillation on top of the cross-modal consistency loss, enhancing multi-granularity matching in latent common space.

## Paragraph 7

**7.1 · p.2** Through extensive experiments, our approach shows improved performance across cross-modal, single-modal, and mixed retrieval.
**7.2 · p.2** This validates the effectiveness of incorporating relational knowledge in the learning of comprehensive matching representations.
