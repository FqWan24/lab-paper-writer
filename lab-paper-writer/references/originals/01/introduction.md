# 01 · AMSS · Introduction

[原稿 PDF](../papers/01-AMSS.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** IN the real world, object can always be characterized by multiple modalities.
**1.2 · p.1** For example, in action recognition, one can integrate data from video, audio, and motion sensors to identify various human actions [1].
**1.3 · p.1** Similarly, in article classification, predictions can be made by comprehensively fusing both content and images [2].
**1.4 · p.1** Compared with single-modal data, multi-modal data is more informative and covers a wider range of information dimensions and diversity.
**1.5 · p.1** Hence, it is more important to use multiple modal data to perceive the world.
**1.6 · p.1** By leveraging multi-modal data, multi-modal learning strives to surpass single-modal learning, capturing widespread attention across diverse domains [3, 4, 5].
**1.7 · p.1** With the development of deep learning techniques [6, 7, 8], many multi-modal deep fusion networks have been proposed [9, 10, 11, 12, 12].
**1.8 · p.1** They often employ different joint training strategies such as feature interaction [13, 14, 15] (i.e., two modalities interact from the input level) and prediction ensemble [16, 17] (i.e., two modalities interact from the prediction level), all while optimizing a unified learning objective.

## Paragraph 2

**2.1 · p.1** Recent studies [18, 19] reveal that multi-modal approaches maybe perform far from their upper bound even though outperform the single-modal approaches, or even inferior to the single-modal model in certain situations [20].
**2.2 · p.1** This phenomenon is caused by the notorious “modality imbalance” problem [18, 21] during training, which involves the presence of a dominant modality and a non-dominant modality.
**2.3 · p.1** Therefore, in the multi-modal joint training, due to the inherent greediness [22], the model updates excessively lean towards the dominant modalities, neglecting the learning of the non-dominant modality.
**2.4 · p.1** Consequently, the non-dominant modality experiences severely slow learning, resulting in the performance of multi-modal learning inferior to that achieved in single-modal learning.
**2.5 · p.1** Similar phenomena have been observed across various multi-modal tasks [20, 23, 24].
**2.6 · p.1** Therefore, the inefficiency in leveraging and fusing information from diverse modalities poses a significant challenge to the field of multi-modal learning.

## Paragraph 3

**3.1 · p.1–2** To track this problem, initial work [20] found that different modalities may suffer from overfitting and converge at different rates, which leads to inconsistent learning efficiency when directly optimizing a uniform objective across different modalities.
**3.2 · p.2** Furthermore, [22] introduced that the model tends to learn the dominant modality while neglecting the learning of non-dominant modalities, which affects the full utilization of multi-modal information.
**3.3 · p.2** To cope with this issue, currently, the majority of studies [18, 19, 22, 25, 26] have been proposed to modulate each modal gradient during the back-propagation process, either assigning different learning rates to different modal branches or introducing additional losses for each modality.
**3.4 · p.2** These strategies aim to maximize the contribution of each modality in multi-modal learning.
**3.5 · p.2** Overall, these methods consistently utilize coarse-grained control at the modal level (global-wise) by updating the complete parameters of each modality.
**3.6 · p.2** An example of global-wise updating mechanism is presented in the top panel of Figure 1, where v⁽¹⁾/v⁽²⁾ represents the gradient modulation coefficient of the Audio/Video encoder.
**3.7 · p.2** Within this mechanism, a uniform scaling factor is applied to scale gradients for parameters within the same modality, disregarding the distinctions in importance among different parameters.
**3.8 · p.2** Inspired by recent advanced progress in subnetwork optimization [27, 28], we explore a fine-grained subnetworks optimization (element-wise updating) to update the gradients during backward procedure.
**3.9 · p.2** In contrast to the global-wise updating mechanism, which utilizes the gradient modulation coefficient v to scale all gradients, the element-wise updating mechanism updates partial gradients according to a specified parameter update ratio ρ.
**3.10 · p.2** As illustrated in the bottom panel of Figure 1, ρ⁽¹⁾/ρ⁽²⁾ represents the gradient update ratio of the Audio/Video encoder, and the gradients to be updated are generated through uniform sampling.
**3.11 · p.2** We compare the global-wise and element-wise updating mechanisms through a preliminary experiment.
**3.12 · p.2** Specifically, we adopt a multi-modal classification task and take the Kinetics-Sound dataset [29] which includes audio (dominant) and video (non-dominant) modalities as an example.
**3.13 · p.2** The multi-modal network employs concatenation fusion at the last layer of each uni-modal stream before prediction.
**3.14 · p.2** Table 1 illustrates the comparison between random strength gradient global modulation across different modalities and parameter mask element-wise modulation.
**3.15 · p.2** The results reveal that in the majority of cases, the element-wise modulation strategy outperforms its counterparts.
**3.16 · p.2** In certain instances, it even surpasses the performance of current state-of-the-art methods.

## Paragraph 4

**4.1 · p.2** Drawing inspiration from importance sampling [30], we intend to refine the direct uniform parameters sampling strategy by dynamically adapting it based on the training data.
**4.2 · p.2** Building upon this concept, we turn to optimizing each modal subnetwork, thereby fine-grained stimulating the non-dominant modality and alleviating the suppression from the dominant modality.
**4.3 · p.2** To this end, we design the Adaptively Mask Subnetworks strategy considering modal Significance (AMSS).
**4.4 · p.2** Specifically, we first introduce a simple yet effective mechanism to capture the batch-level significance of each modality, by calculating the mutual information rate with each modal prediction.
**4.5 · p.2** Different from existing imbalanced multi-modal learning that directly weights the entire parameter gradients of each modality, we mask different sizes of promising parametric subnetworks, through non-uniform adaptive sampling (NAS) for each modality based on the modal significance.
**4.6 · p.2** Therefore, the non-dominant modality masks a smaller subnetwork, while the dominant modality masks a larger subnetwork.
**4.7 · p.2** After selection, we then perform partial gradient updates for each modality after masking the gradient of subnetwork parameters.
**4.8 · p.2** Different from pruning operations, our mask strategy involves differentially updating various parameters within the model during back-propagation.
**4.9 · p.2** Throughout the model forward process, we still use all parameters to calculate the loss.
**4.10 · p.2** Furthermore, we present a theoretical validation of the reliability of the AMSS optimization strategy via convergence analysis.
**4.11 · p.2** Nonetheless, this validation is contingent upon certain assumptions, leading to biased estimation.
**4.12 · p.2** To mitigate this issue, we introduce an enhanced optimization strategy termed AMSS+, grounded in unbiased estimation principles, thereby circumventing constraints imposed by specific assumptions.
**4.13 · p.2** In summary, the main contributions of this paper are summarized as follows:

## Paragraph 5

**5.1 · p.2** Based on the preliminary experiment, we propose a novel element-wise updating method called AMSS to solve the modality imbalance problem.
**5.2 · p.2** AMSS can fine-grained stimulate the non-dominant modality and alleviate the suppression from the dominant modality.
**5.3 · p.2** To the best of our knowledge, this is the first work that adopts element-wise updating mechanism in multi-modal learning.

## Paragraph 6

**6.1 · p.2** We engage in theoretical analysis to showcase the effectiveness of subnetwork update strategies in imbalanced multi-modal learning.
**6.2 · p.2** Additionally, drawing from theoretical findings, we introduce a novel mask strategy under unbiased estimation, termed AMSS+.

## Paragraph 7

**7.1 · p.2–3** We conduct extensive experiments across various modal scenarios, clearly demonstrating the effectiveness of fine-grained subnetworks optimization optimization in achieving a balanced learning approach for a multi-modal network.
