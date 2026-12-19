# 06 · LFM · Method

[原稿 PDF](../papers/06-LFM.pdf) · [全部论文](../README.md)

Source pages　[p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp)

编号公式　[p. 4　式 1、式 2](method-p4.webp) · [p. 5　式 3](method-p5.webp)

Paragraph → page　1 → 3 / 2 → 3 / 3 → 3 / 4 → 4 / 5 → 4 / 6 → 4 / 7 → 4 / 8 → 4 / 9 → 4 / 10 → 4,5 / 11 → 5 / 12 → 5

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.3** We present our proposed method in this section.
**1.2 · p.3** Specifically, we first present the problem definition of multimodal learning.

## Paragraph 2 · from 2.1

**2.1 · p.3** For the sake of simplicity, we use boldface lowercase letters like a and boldface uppercase letters like A to denote vectors and tensors, respectively.
**2.2 · p.3** The i-th element of a is denoted as ai.

## Paragraph 3 · from 3.1

**3.1 · p.3** The goal of multimodal learning is to train a model to predict the category labels for given multimodal data.

## Paragraph 4 · from 4.1

**4.1 · p.4** For deep learning based multimodal approaches, we usually adopt a deep neural network to extract representation from original space into feature space.

## Paragraph 4 · from 4.6

**4.6 · p.4** After vectors for all modalities are extracted, we adopt a fusion function f(·) to fuse the different feature vectors.
**4.7 · p.4** Then, we leverage a fully-connected layer to map the vector into Rc.

## Paragraph 5 · from 5.1

**5.1 · p.4** To bridge the heterogeneous data in feature space, we utilize contrastive learning [33] in multimodal learning.

## Paragraph 8 · from 8.1

**8.1 · p.4** Firstly, we utilize a monotonically decreasing function to adjust the impact of category labels.

## Paragraph 9 · from 9.1

**9.1 · p.4** Then, we further exploit a learning-based integration method by utilizing bi-level optimization strategy [36].

## Paragraph 9 · from 9.3

**9.3 · p.4** In other words, we require the parameters not just to minimize classification loss but also to comply with a precisely defined constraint, i.e., simultaneously minimize a composite loss function—a strategically engineered combination of modality matching loss and multimodal classification loss.

## Paragraph 11 · from 11.1

**11.1 · p.5** We utilize an approximation method proposed by [16] to solve bi-level optimization problem (2) efficiently.

## Paragraph 12 · from 12.3

**12.3 · p.5** Through this structured optimization, the model achieves a delicate balance between multimodal matching and classification losses.
**12.4 · p.5** The overall algorithm of our model is outlined in Algorithm (1), where we utilize method to indicate the chosen updating strategy in practice.
