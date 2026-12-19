# 21 · TAI++ · Method

[原稿 PDF](../papers/21-TAI-plus-plus.pdf) · [全部论文](../README.md)

Source pages　[p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp)

编号公式　[p. 3　式 1](method-p3.webp) · [p. 4　式 2、式 3、式 4](method-p4.webp) · [p. 5　式 5](method-p5.webp)

Paragraph → page　1 → 3 / 2 → 3 / 3 → 3 / 4 → 3,4 / 5 → 4 / 6 → 4 / 7 → 4 / 8 → 4 / 9 → 4 / 10 → 4,5 / 11 → 5 / 12 → 5 / 13 → 5 / 14 → 5 / 15 → 5 / 16 → 5

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.3** In this section, we introduce the architecture of our proposed pseudo-visual prompt (PVP) method in detail.
**1.2 · p.3** The whole architecture of our proposed method is illustrated in Figure 2.
**1.3 · p.3** Our proposed method comprises two key phases: the pseudo-visual prompt learning phase and the transferable prompt co-learning phase.
**1.4 · p.3** During training, these two phases will be performed sequentially.
**1.5 · p.3** In practice, we observed that direct co-learning pseudo-visual prompt and text prompt, without pre-learning pseudo-visual prompt, will lead to difficulty in convergence of pseudo-visual prompt.
**1.6 · p.3** The reason is that the PVP is initialized randomly without textual class labels while the text prompt combines textual class labels.
**1.7 · p.3** Hence, we adopt the two-stage learning strategy for our proposed method.

## Paragraph 2 · from 2.1

**2.1 · p.3** The accurate learning of diverse and comprehensive visual knowledge for each class label is pivotal for image classification tasks.
**2.2 · p.3** Text prompt, combined with textual class labels, can only capture visual information aligned with the textual class labels from the aligned space.

## Paragraph 3 · from 3.1

**3.1 · p.3** As shown in Figure 2 (a), we innovatively design the class-specific pseudo-visual prompt for each category without combining them with any explicit visual or textual labels.
**3.2 · p.3** Image modality encompasses a wide range of diversity, which has been learned in the well-aligned space of CLIP.
**3.3 · p.3** Hence, the class-specific pseudo-visual prompt can learn and store the unique visual knowledge of each category.

## Paragraph 4 · from 4.1

**4.1 · p.3** Then, we utilize the well-aligned space of CLIP, collected text training data, and frozen image/text encoder to learn pseudo-visual prompt.

## Paragraph 4 · from 4.13

**4.13 · p.4** We then perform noun filtering to obtain the positive and negative labels.
**4.14 · p.4** Specifically, given a text embedding hi and a pseudo-visual prompt embeddings vj, if the class label filtered from input text by noun filtering is contained in the target category set, hi and vj are positive pair.
**4.15 · p.4** Otherwise, they are negative pairs.

## Paragraph 5 · from 5.1

**5.1 · p.4** After the first learning phase, the diverse class-specific visual knowledge is well aligned with class labels and stored in pseudo-visual prompt.
**5.2 · p.4** Furthermore, inspired by TAI-DPT [Guo et al., 2023], we design contrastive loss and a dual-adapter module to co-learn the pseudo-visual prompt and text prompt by transferring visual information to the text prompt.

## Paragraph 6 · from 6.1

**6.1 · p.4** Figure 2 (b) illustrates the transferable prompt co-learning procedure.
**6.2 · p.4** We first adopt the same definition of pseudo-visual prompt P from Equation (1) during this phase.

## Paragraph 8 · from 8.1

**8.1 · p.4** To mine the knowledge of origin CLIP and downstream task, we apply an identical adapter module [Gao et al., 2021] for image encoder and text encoder, a.k.a., a dual-adapter module.
**8.2 · p.4** Both image and text adapter consist of two fully connected layers, an activation function, and a residual connection.
**8.3 · p.4** We apply an image adapter for pseudo-visual prompt and a text adapter for both text prompt and global text embedding extraction.

## Paragraph 9 · from 9.1

**9.1 · p.4** After embedding extraction, we design the objective function for pseudo-visual prompt and text prompt co-learning.
**9.2 · p.4** We present the objective function based on the given pseudo-visual prompt, text prompt, and global text embeddings.
**9.3 · p.4** Specifically, we first utilize contrastive loss to preserve the similarity between pseudo-visual prompt and text prompt of N class labels.

## Paragraph 9 · from 9.5

**9.5 · p.4** And the ground truth for pseudo-visual prompt and text prompt of N class labels is an identity matrix.
**9.6 · p.4** Note that the size of the similarity matrix is batch-size agnostic and equals the number of target categories N.

## Paragraph 10 · from 10.1

**10.1 · p.4** Moreover, we utilize ranking loss to obtain Lvisual and Ltext similar to Equation (3).
**10.2 · p.4** Specifically, we use Lvisual to measure the disparity between global text and pseudo-visual prompt.

## Paragraph 13 · from 13.1

**13.1 · p.5** In this section, we discuss the training text data construction for different application scenarios.
**13.2 · p.5** To obtain training text data in this paper, we utilize two strategies, i.e., human-annotated labeled text data construction [Guo et al., 2023] and LLMs-based pseudo text data construction.
**13.3 · p.5** The first strategy was introduced by TAI-DPT [Guo et al., 2023], and we follow the setting of TAI-DPT.
**13.4 · p.5** Specifically, we directly employ public object detection datasets like MSCOCO [Lin et al., 2014] and localized narratives [Krasin et al., 2017] to form labeled text data.
**13.5 · p.5** For the second strategy, pseudo text data is generated using constructed templates and LLMs [OpenAI, 2023; Zeng et al., 2023] for automatic generation.
**13.6 · p.5** Concretely, we first combine several class labels with a query template to construct a query prompt.
**13.7 · p.5** Then, we utilize LLMs to generate pseudo text data.

## Paragraph 14 · from 14.2

**14.2 · p.5** Will the scene described in this text appear in reality?

## Paragraph 15 · from 15.1

**15.1 · p.5** Moreover, we judge the reasonableness of the text through the output likely/unlikely.
**15.2 · p.5** For word-level filtered labels in input text, we follow the setting of TAI-DPT [Guo et al., 2023] using NLTK2 to perform noun filtering.

## Paragraph 16 · from 16.1

**16.1 · p.5** During testing procedure, we first replace the input text data with testing images and utilize the image encoder of CLIP to obtain the image embeddings.
**16.2 · p.5** Then, we utilize image embeddings to compute visual and textual cosine similarities with class label embedding generated by the pseudo-visual prompt and the text prompts, respectively.
