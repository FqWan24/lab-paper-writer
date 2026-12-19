# 21 · TAI++ · Related Work

[原稿 PDF](../papers/21-TAI-plus-plus.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** Given an image input, multi-label image classification [Wang et al., 2016; Alfassy et al., 2019; Yang et al., 2018; Zhou et al., 2022b; Lin, 2023; Xi et al., 2023] tries to recognize all the target class labels.
**1.2 · p.2** Early works [Wang et al., 2016; Wang et al., 2017] focus on utilizing labeled visual data to learn intra-class relationships.
**1.3 · p.2** However, these methods usually cannot achieve satisfactory performance when labeled visual data is limited.
**1.4 · p.2** Recent works [Lee et al., 2018; Alfassy et al., 2019; Yang et al., 2021; Simon et al., 2022; Wang et al., 2023a] pay more attention to the data-limited scenarios, including the scenarios with zero-shot, few-shot and partial-labeled image data, in past years.

## Paragraph 2

**2.1 · p.2** The partial-labeled data is defined as that some class labels of data are unknown.
**2.2 · p.2** The authors of [Lee et al., 2018] utilized knowledge graph to mine the relationship between different class labels.
**2.3 · p.2** SARB [Pu et al., 2022] tried to learn instance-level and prototype-level semantic representations to complement unknown labels.
**2.4 · p.2** Zero/few-shot multi-label image classification tries to learn novel class labels from limited data.
**2.5 · p.2** LaSO [Alfassy et al., 2019] leveraged relationships among label sets to extract underlying semantic information for few-shot image classification.
**2.6 · p.2** In paper [Chen et al., 2023], the authors introduced an embedding matrix with principal embedding vectors trained using a tailored loss function.

## Paragraph 3

**3.1 · p.2** Prompt tuning [Min et al., 2022; Yan et al., 2023; Yang et al., 2023; Bowman et al., 2023; Yu et al., 2023] has emerged as a promising technique in computer vision and natural language processing, offering a parameter-efficient way to leverage large pre-trained models.
**3.2 · p.2** KnowPrompt [Chen et al., 2022] involved injecting knowledge into a prompt template and encoding rich semantic knowledge among entities and relations.
**3.3 · p.2** Pro-Tuning [Nie et al., 2022] learned task-specific visual prompt for downstream input images while keeping the pre-trained model frozen.

## Paragraph 4

**4.1 · p.2** Amidst the progress in multi-modal pre-training, researchers have explored the application of prompt tuning in the multi-modal domain.
**4.2 · p.2** CoOp [Zhou et al., 2022b] modified the pre-trained vision-language models for image recognition tasks by employing learnable prompt context vectors.
**4.3 · p.2** DualCoOp++ [Hu et al., 2023] efficiently adapted a powerful vision-language model with partial-labeled images by introducing evidence-guided region feature aggregation and winner-take-all modules to improve spatial aggregation and inter-class interaction.
**4.4 · p.2** These methods necessitated visual modality and textual class labels as default prerequisites in both training and testing.
**4.5 · p.2** Consequently, TAI-DPT [Guo et al., 2023] extended this paradigm by treating texts as images for zero-shot image recognition, storing the aligned vision-language information from CLIP into text prompt without seeing any image during training.

## Paragraph 5

**5.1 · p.3** Prompt tuning based methods can boost the performance of multi-label image classification.
**5.2 · p.3** However, these methods either require a large amount of labeled visual data or fail to learn the diversity of visual knowledge.
**5.3 · p.3** In this paper, we propose a novel transferable prompt co-learning method to solve this problem by designing a pseudo-visual prompt module.
