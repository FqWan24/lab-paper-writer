# 01 · AMSS · Method

[原稿 PDF](../papers/01-AMSS.pdf) · [全部论文](../README.md)

Source pages　[p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp) · [p. 6](method-p6.webp)

编号公式　[p. 4　式 1、式 2](method-p4.webp) · [p. 5　式 3、式 4](method-p5.webp) · [p. 6　式 5](method-p6.webp)

Paragraph → page　1 → 3 / 2 → 3 / 3 → 3 / 4 → 3,4 / 5 → 4 / 6 → 4 / 7 → 4 / 8 → 4 / 9 → 4 / 10 → 4,5 / 11 → 5 / 12 → 5 / 13 → 5 / 14 → 5 / 15 → 5,6 / 16 → 6 / 17 → 6 / 18 → 6 / 19 → 6 / 20 → 6 / 21 → 6 / 22 → 6 / 23 → 6

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.3** In this section, we introduce the mask subnetworks (MS) for multi-modal learning in subsection 3.1.
**1.2 · p.3** Then we employ MS for the multi-modal model to balance the learning speed across different modalities.
**1.3 · p.3** Consequently, we propose the method named Adaptively Mask Subnetworks considering modal significance (AMSS).
**1.4 · p.3** In subsection 3.2, we elaborate on the adaptive construction process of mask subnetworks of the multi-modal model.

## Paragraph 2 · from 2.1

**2.1 · p.3** For simplicity, we use boldface lowercase letters like z to denote the vectors, and the i-th element of z is denoted as zi.
**2.2 · p.3** Boldface uppercase letters like Z denote matrices and the element in the i-th row and j-th column of Z is denoted as Zij.
**2.3 · p.3** We use numerical superscripts inside parentheses to denote specific modality, e.g., z(k) denotes the k-th modality of z.
**2.4 · p.3** The notation S(k) represents the parameter subnetwork set for the k-th modality.
**2.5 · p.3** E(·), H(·) and I(·) denote the exception, information entropy and mutual information, respectively.

## Paragraph 4 · from 4.1

**4.1 · p.3** Most multi-modal deep neural networks [17, 19, 49] adopt multiple separate branches for the final prediction.

## Paragraph 6 · from 6.1

**6.1 · p.4** In the rest of this section, we provide the details of the gradient updating with rebalanced strategy.
**6.2 · p.4** For simplicity, we adopt the k-th modality for illustrating and omit the superscript “(k)”.
**6.3 · p.4** We represent the parameters at the t-th iteration as w(t).

## Paragraph 6 · from 6.10

**6.10 · p.4** However, these methods multiply the weight to each model gradient equally (but not all parameters contribute equally to the optimization of training), which we argue is sub-optimal and will lead to excessive computation.

## Paragraph 7 · from 7.1

**7.1 · p.4** Based on preliminary experiments, we found that the MS strategy with uniform sampling performs excellently as shown in Table 1.
**7.2 · p.4** Additionally, inspired by importance sampling, which involves selecting parameters based on input data, we propose Adaptively Mask Subnetworks considering Modal Significance (AMSS), as illustrated in Figure 2.
**7.3 · p.4** The most crucial challenge of AMSS is how to adaptively obtain S(k)(t) for each modality.

## Paragraph 8 · from 8.1

**8.1 · p.4** In most multi-modal learning tasks, both modalities are assumed to be predictive of the target.

## Paragraph 9 · from 9.1

**9.1 · p.4** Furthermore, considering the strong correlation between mutual information and the information content in each modality, we turn to employ the straightforward yet effective mutual information rate for evaluation, which has placed greater emphasis on the inherent changes within each modality during the training process.

## Paragraph 9 · from 9.5

**9.5 · p.4** H(X(k)) denotes the information entropy of of k-th modality.
**9.6 · p.4** Intuitively, when the mutual information rate of a modality is higher, it signifies that this modality has a significant impact on the predictive task.
**9.7 · p.4** This is because this modality can reduce uncertainty in the predictive task, thereby enhancing predictive capability.
**9.8 · p.4** However, due to the inherent challenge of directly estimating mutual information in high-dimensional space as [51], conducting such an estimation is practically infeasible.

## Paragraph 10 · from 10.4

**10.4 · p.5** To address the problem of modality imbalance, we need to provide a greater advantage to the non-dominant modality during network updates while suppressing the dominant modality.
**10.5 · p.5** Therefore, we mask fewer parameters for the non-dominant modality and comparatively more parameters for the dominant modality.

## Paragraph 10 · from 10.10

**10.10 · p.5** Furthermore, insights drawn from Table 1 suggest a preliminary conclusion: a higher ratio of non-dominant modal parameter updates relative to dominant ones often leads to improved model performance.

## Paragraph 11 · from 11.1

**11.1 · p.5** As demonstrated in [47, 53, 54], it is evident that parameters with Fisher information estimation [55] play a pivotal role in learning the target task.
**11.2 · p.5** Therefore, we adopt the Fisher information estimation as the selection criteria, which can provide an estimation of how much information a random variable carries about a parameter of the distribution [56], and measure the relative significance of the parameters.

## Paragraph 12 · from 12.1

**12.1 · p.5** Actually, F(w(k)) can be viewed as the covariance of the gradient of the log-likelihood with respect to the parameters w(k).
**12.2 · p.5** Following [57], given the batch data, we use the diagonal elements of the empirical Fisher information matrix to estimate the significance of the parameters.

## Paragraph 14 · from 14.1

**14.1 · p.5** As a result, the more important the parameter towards the target task, the higher p(k) j it conveys.

## Paragraph 14 · from 14.3

**14.3 · p.5** Then, we employ the non-uniform adaptive sampling [58] without replacement for parameter selection.
**14.4 · p.5** This approach allows S(k) to concentrate on parameters associated with high information content.
**14.5 · p.5** In contrast to the method of directly selecting the highest information parameters, it can encompass a more extensive scope of parameters through probabilistic sampling.

## Paragraph 15 · from 15.2

**15.2 · p.6** To address this, we introduce the concept of the mask unit as a replacement for masking individual parameters and perform sampling based on this.
**15.3 · p.6** Here we use the ResNet network (CNN-based network) [59] as an example.
**15.4 · p.6** In Resnet architecture , each convolutional layer deploys multiple convolutional kernels to extract features spanning different scales, in which we define a mask unit corresponding to a convolutional kernel.
**15.5 · p.6** We consider the parameters within the mask unit as a set, simultaneously masking or selecting the parameters within it.
**15.6 · p.6** The previous notion of parameter importance is transformed into convolutional kernel importance, which can be computed by summing the Fisher information of all parameters within a convolutional kernel.
**15.7 · p.6** Furthermore, in order to prevent the situation where a majority of convolutional kernels in a layer remain unsampled, we apply the update ratio to each convolutional layer, performing sampling across them.

## Paragraph 16 · from 16.1

**16.1 · p.6** In this subsection, we conduct a theoretical analysis of the convergence properties for updating parameters in the Mask Subnetwork under the non-convex optimization setting.

## Paragraph 16 · from 16.4

**16.4 · p.6** Under the Mask-Incurred Error assumption, we have the following convergence result for AMSS.

## Paragraph 22 · from 22.1

**22.1 · p.6** Inspired by the theoretical foundation, we propose an improved method AMSS+.
