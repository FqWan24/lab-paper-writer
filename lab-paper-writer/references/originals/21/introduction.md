# 21 · TAI++ · Introduction

[原稿 PDF](../papers/21-TAI-plus-plus.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** Multi-label image classification [Wei et al., 2016; Sun et al., 2022; Zhou et al., 2022b; Guo et al., 2023; Mao et al., 2023] has attracted much more attention in many areas including machine learning, computer vision, etc.
**1.2 · p.1** In recent years, vision-language pre-training models [Radford et al., 2021; Jia et al., 2021; Xu et al., 2023; Bowman et al., 2023; Li et al., 2023; Fu et al., 2024] have exhibited remarkable generalization capabilities by aligning visual and language modalities to shared embedding space.
**1.3 · p.1** Through utilizing the aligned vision-language embeddings from pre-trained vision-language models, prompt tuning [Zhou et al., 2022a; Gu et al., 2022; Wang et al., 2023b; Sun et al., 2023] has emerged as a novel paradigm and significantly enhanced performance in multi-label image classification [Zhou et al., 2022b; Sun et al., 2022; Guo et al., 2023].

## Paragraph 2

**2.1 · p.1** As a pioneering work, CoOp [Zhou et al., 2022b], which is illustrated in Figure 1 (a) and Figure 1 (d), ingeniously designed learnable text prompt combined with textual class labels, aligned with images in a supervised manner via frozen encoders.
**2.2 · p.1** CoCoOp [Zhou et al., 2022a] explored a conditional context of image strategy for unseen classes.
**2.3 · p.1** To further leverage aligned space of origin CLIP [Radford et al., 2021], DualCoOp [Sun et al., 2022] encoded dual (positive and negative) prompts with partial-labeled images.
**2.4 · p.1** DualCoOp++[Hu et al., 2023] separately encoded evidential, positive, and negative prompts to further improve the performance.
**2.5 · p.1** All of these methods necessitate labeled visual data for model training.
**2.6 · p.1** However, constructing adequate labeled visual data is costly.
**2.7 · p.1** And insufficient training data might hinder the learning of robust image recognition networks.
**2.8 · p.1** Hence, the application scenarios of these methods are limited.

## Paragraph 3

**3.1 · p.1–2** Considering that the visual and text modalities are well-aligned by pre-trained vision-language models, such as CLIP, TAI-DPT [Guo et al., 2023] proposed to enable low-cost text data instead of labeled visual data to learn text prompt.
**3.2 · p.2** In other words, TAI-DPT leveraged publicly labeled text data for tuning text prompt and directly classified images during testing.
**3.3 · p.2** The training and testing procedure of TAI-DPT is depicted in Figure 1 (b) and Figure 1 (d), respectively.
**3.4 · p.2** Apparently, TAI-DPT failed to learn the diversity of visual knowledge because TAI-DPT only utilized text data and textual class labels for text prompt tuning.

## Paragraph 4

**4.1 · p.2** There also exist some more challenging scenarios compared with those mentioned above.
**4.2 · p.2** A typical scenario is that only labeled text data of common categories is available.
**4.3 · p.2** In this scenario, a reliable option is to utilize the large language models (LLMs) [OpenAI, 2023; Zeng et al., 2023] to generate sufficient pseudo text data for prompt tuning.
**4.4 · p.2** For example, Guangdong-Hong Kong-Macao International Algorithm Competition¹ advises using LLMs and textual class labels to generate pseudo texts.
**4.5 · p.2** We can use generated pseudo text data and adopt the same strategy as TAI-DPT, which only uses text data to perform prompt tuning.
**4.6 · p.2** The training and testing procedure is illustrated in Figure 1 (c) and Figure 1 (d), respectively.
**4.7 · p.2** However, for multi-label image classification, learning a wide range of discriminative visual-level information for each category is essential and indispensable due to the heterogeneity between images and texts.
**4.8 · p.2** For example, different images with the same categories, like cars, planes, or bags, encompass various shapes and attributes.
**4.9 · p.2** To sum up, existing prompt tuning based multi-label classification methods either require a large amount of labeled visual data or fail to learn the diversity of visual knowledge if the algorithm solely adopts text data to perform text prompt tuning.

## Paragraph 5

**5.1 · p.2** How to reconcile this problem?
**5.2 · p.2** In this paper, we design a pseudo-visual prompt module for visual prompt tuning implicitly, mining diverse visual knowledge and explicitly avoiding the usage of massive labeled visual data.
**5.3 · p.2** More concretely, we propose a co-learning method for both visual and text prompt tuning, where the visual prompt tuning is performed implicitly based on the pseudo-visual prompt module.
**5.4 · p.2** As visual and text modalities are well-aligned by pre-trained models, we can learn diverse visual knowledge from aligned space of CLIP instead of using massive labeled visual data.
**5.5 · p.2** Then, we co-learn visual and text prompts with a dual-adapter module by transferring visual knowledge from learned pseudo-visual prompt to text prompt.
**5.6 · p.2** Our contributions are summarized as follows:

## Paragraph 6

**6.1 · p.2** We design a pseudo-visual prompt module to perform visual prompt tuning implicitly and propose a novel transferable prompt co-learning method for both visual and text prompt tuning for multi-label image classification.
**6.2 · p.2** Furthermore, our pseudo-visual prompt can be easily combined with existing methods to improve multi-label image classification performance further.

## Paragraph 7

**7.1 · p.2** We co-learn visual and text prompts by leveraging a dual-adapter module and contrastive learning for transferring visual knowledge to text prompt, thereby enhancing their visual representation capabilities.

## Paragraph 8

**8.1 · p.2** Extensive experiments on three widely-used benchmarks, i.e., VOC2007, MSCOCO, and NUSWIDE, show that our proposed method can outperform SOTA methods for multi-label image classification tasks.
