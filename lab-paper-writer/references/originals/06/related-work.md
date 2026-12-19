# 06 · LFM · Related Work

[原稿 PDF](../papers/06-LFM.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.3** Multimodal learning aims to leverage multimodal data from different sources to improve model performance.
**1.2 · p.3** Based on the fusion strategy, multimodal learning approaches can be categorized into early fusion [38, 46, 52, 50], late fusion [48, 47, 1, 27], and hybrid fusion [22, 53].
**1.3 · p.3** Early fusion methods aim to integrate multimodal features to study the interrelationship between different modalities with joint representations when features are extracted by encoders.
**1.4 · p.3** Representative early fusion methods include G-Blend [38], association-based fusion (AF) [26], and DOMFN [46].
**1.5 · p.3** On the contrary, late fusion methods leverage the prediction of each model to make final decisions.
**1.6 · p.3** Late fusion methods can be divided into two categories, i.e., soft late fusion and hard late fusion, where the former utilizes the confidence score to make decisions and the latter the category decision of each model.
**1.7 · p.3** Pioneering late fusion methods include modality-specific learning rate (MSLR) [47].
**1.8 · p.3** Hybrid fusion methods try to amalgamate the advantages of both early and late fusion methods.
**1.9 · p.3** Representative hybrid fusion methods include multimodal transfer module (MMTM) [22] and balanced multi-modal learning [42].
**1.10 · p.3** Although these methods explore the algorithms and applications in multimodal learning, all of them assume that each modality can make sufficient contributions to achieve satisfactory performance during the training procedure.

## Paragraph 2

**2.1 · p.3** In reality, an obvious situation is that multimodal data and models are diverse, which naturally leads to different contributions during the training procedure.
**2.2 · p.3** Recent works [38, 31, 13, 24] have shown that modality imbalance is a ubiquitous phenomenon and often results in unsatisfactory performance or even worse than unimodal algorithms in some cases.
**2.3 · p.3** Considering the existence of dominant modality and non-dominant modality, early pioneering approaches [38, 31, 13] focus on adjusting learning speed for different modalities with customized learning strategies to balance the optimization of dominant and non-dominant modality.
**2.4 · p.3** For instance, G-Blend [38] proposes to minimize the overfitting-to-generalization ratio (OGR) by using a gradient blending technique based on the modality’s overfitting behavior.
**2.5 · p.3** OGM [31] utilizes an on-the-fly gradient modulation strategy to control the modality’s optimization procedure.
**2.6 · p.3** To achieve the purpose of balanced multimodal learning, PMR [13] designs a prototypical modal rebalance strategy to facilitate the learning of non-dominant modality.
**2.7 · p.3** Other attempts [11, 42] try to utilize extra networks to facilitate multimodal learning.
**2.8 · p.3** Concretely, UMT [11] utilizes the teacher networks to distill the pretrained unimodal features to the multimodal network to tackle the modality imbalance problem.
**2.9 · p.3** Balanced multimodal learning [42] utilizes the gradient norm and model parameters’ norm to define conditional learning speed and uses it to guide the learning procedure.
**2.10 · p.3** These methods alleviate the modality imbalance problem to a certain extent.
