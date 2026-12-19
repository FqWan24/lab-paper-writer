# 18 · MDCEE · Related Work

[原稿 PDF](../papers/18-MDCEE.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** Open-set semi-supervised learning (OSSL) targets a more realistic scenario, where unlabeled datasets inevitably contain OOD samples belonging to unknown categories absent from the labeled set [34, 33, 8, 7].
**1.2 · p.2** Early methods for OSSL, such as DS3L [6], proposes a bi-level optimization framework that selectively utilizes unlabeled data by learning instance-wise weights.
**1.3 · p.2** However, these early approaches suffer from notable limitations, particularly in handling uncertainty.
**1.4 · p.2** In order to address these shortcomings, recent advancements have introduced increasingly sophisticated techniques.
**1.5 · p.2** IOMatch [19] employs a multi-binary classifier with a closed-set classifier to produce unified open-set targets, treating all outliers explicitly as one class.
**1.6 · p.2** The literature [38] proposes Adaptive Negative Evidential Deep Learning (ANEDL), utilizing evidential deep learning to quantify different types of uncertainties in predictions and adaptively optimize negative sampling strategies to differentiate inliers from outliers.
**1.7 · p.2** CaliMatch [1] proposes an adaptive calibration framework that jointly calibrates the classifier and the OOD detector via adaptive label smoothing and temperature scaling.
**1.8 · p.2–3** Recently, CFSG-CLIP [17] introduces VLMs to OSSL.
**1.9 · p.3** Despite these advancements, existing VLM-based OSSL methods [17] primarily rely on the inherent cross-modal alignment of pre-trained VLMs, where textual embeddings capture only coarse-grained semantic information.
**1.10 · p.3** This coarse-grained representation is insufficient for distinguishing ID from near-OOD samples in fine-grained scenarios, where subtle visual differences are critical for accurate classification and OOD detection.

## Paragraph 2

**2.1 · p.3** Pre-trained vision-language models (VLMs) learn aligned image-text representations from large-scale image-text pairs, enabling open-vocabulary recognition by similarity matching in a shared embedding space.
**2.2 · p.3** Representative dual-encoder contrastive pre-training paradigms include CLIP [24] and its scalable variants such as ALIGN [9], while more fine-grained alignment has also been explored by strengthening cross-modal modeling and capturing token-level correspondence [16, 37].
**2.3 · p.3** Built upon these backbones, downstream research mainly follows several recurring directions.
**2.4 · p.3** One line focuses on efficient adaptation through minimal parameter updates or lightweight modules while preserving open-vocabulary capability [11, 40, 31, 5].
**2.5 · p.3** Another line extends VLMs from image-level to region-level recognition, learning region-aware representations to detect and ground novel categories beyond the training vocabulary [29, 18].
**2.6 · p.3** Despite these advances, existing CLIP-based methods primarily target standard supervised or few-shot scenarios and overlook the unique challenges of OSSL, where unlabeled data contains unknown categories and fine-grained ID-OOD discrimination is critical.
