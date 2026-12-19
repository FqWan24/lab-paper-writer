# 22 · TaAM-CPT · Related Work

[原稿 PDF](../papers/22-TaAM-CPT.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** Video classification involves identifying actions in the video.
**1.2 · p.2** Early works [12, 48, 56] focus on designing two-stream networks and 3D CNNs for action recognition.
**1.3 · p.2** Building on the success of transformers in the image, recent works [25, 53, 63, 64, 70, 71] explore effective objectives for adapting pre-trained image models to video understanding.
**1.4 · p.2** To handle the problem of local video redundancy, UniFormerV2 [23] introduces local and global relation aggregators to learn discriminative representations.

## Paragraph 2

**2.1 · p.2** Image classification aims to recognize all the categories in an image.
**2.2 · p.2** To explore the correlations among labels, some works propose to incorporate semantic dependencies via object proposals [30, 54], semantic graph [73, 77], and transformer-based architecture [1, 41].
**2.3 · p.2** When labeled data is limited, another line of work [31, 32, 44] attempts to solve more challenging scenarios, including zero-shot, few-shot, and partial-label tasks.

## Paragraph 3

**3.1 · p.2** Audio classification involves tagging audio signals into different categories.
**3.2 · p.2** Traditional works [17, 34] mainly rely on machine learning technology and manual feature extraction.
**3.3 · p.2** In recent years, driven by advancements in deep learning, some works [40, 62] have begun to explore the application of neural networks.
**3.4 · p.2** Additionally, some efforts [14, 28] attempt to apply the transformer to audio classification, thereby capturing the long-term dependencies.

## Paragraph 4

**4.1 · p.2** Prompt tuning [10, 21, 52, 74] has emerged for rapidly adapting to downstream tasks by adjusting a minimal number of parameters.
**4.2 · p.3** For instance, some works [35, 74] introduce learnable context vectors to align with images via frozen CLIP encoders.
**4.3 · p.3** When labeled data is limited, TAI-DPT [16] and PT-Text [26] introduced multi-grained text prompts, surpassing pre-trained multimodal models in image and audio classification tasks, solely training text data.
**4.4 · p.3** TAI-Adapter [76] combines LLM-driven data generation and cross-modal learning to enhance multi-label image classification tasks.
**4.5 · p.3** PVP [58] further enhances image classification performance by co-learning pseudo-visual prompts and text prompts.
