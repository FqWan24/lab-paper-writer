# 14 · IPRM · Introduction

[原稿 PDF](../papers/14-IPRM.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.1** Inspired by the human ability to perceive and understand the world through multiple senses, multimodal learning (MML) [Zhao et al., 2016; Yang et al., 2019; Baltrusaitis et al., 2019; Sun et al., 2023] has emerged as a highly popular research field in recent years.
**1.2 · p.1** In the era of deep learning, leveraging the powerful representational capabilities of deep neural networks, deep learning-based multimodal learning [Sun et al., 2023] has achieved significant advancements.
**1.3 · p.1** In real-world applications, multimodal learning has also been successfully applied across a wide range of fields [Chang et al., 2015; Wang et al., 2018; Zhu et al., 2023; Yang et al., 2024b].

## Paragraph 2

**2.1 · p.1** Despite the abundant information provided by multimodal data, multimodal learning is expected to deliver superior performance compared to unimodal approaches.
**2.2 · p.1** However, recent studies have revealed that multimodal models sometimes underperform compared to unimodal models in specific scenarios [Wang et al., 2020].
**2.3 · p.1** Since different modalities vary in the amount of information they contain and their representation capabilities, their performances also tend to be inconsistent.
**2.4 · p.1** Generally, strong modalities contain richer information and exhibit higher performance, resulting in superior outcomes, whereas weak modalities lack such advantages and perform worse [Yang et al., 2015].
**2.5 · p.1** This phenomenon is commonly referred to as modality imbalance [Wang et al., 2020; Huang et al., 2022; Du et al., 2022].

## Paragraph 3

**3.1 · p.1** To deal with this problem, many efforts [Wang et al., 2020; Huang et al., 2022; Wu et al., 2022; Zong et al., 2024] have been made in recent years.
**3.2 · p.1** Some scholars have approached this topic from a theoretical perspective, investigating issues such as generalization [Huang et al., 2021], training competitiveness [Huang et al., 2022], and the greedy nature [Wu et al., 2022] of multimodal learning.
**3.3 · p.1** Simultaneously, numerous multimodal learning methods have been proposed to address modality imbalance, including gradient-based approaches [Peng et al., 2022; Fan et al., 2023], learning rate modulation techniques [Yao and Mihalcea, 2022], and alternating optimization paradigms designed to enhance interaction [Zhang et al., 2024; Fan et al., 2024; Hua et al., 2024].
**3.4 · p.1** These efforts lay a theoretical and methodological foundation for a comprehensive understanding of the nature of multimodal learning and, to some extent, mitigate performance degradation caused by modality imbalance.

## Paragraph 4

**4.1 · p.1** Although numerous methods have been proposed to address the problem of modality imbalance, existing methods [Wang et al., 2020; Li et al., 2023] predominantly adopt a deferred strategy for modality rebalancing, i.e., probing the strength at first and performing multimodal learning under the imbalanced status.
**4.2 · p.1** Among existing methods, some of them, e.g., OGR-GB [Wang et al., 2020] and OGM [Peng et al., 2022], first explicitly calculate multimodal imbalance-related metrics like OGM score, and then make adjustments based on metrics.
**4.3 · p.1–2** While others [Li et al., 2023; Zhang et al., 2024; Zong et al., 2024] leverage key quantities like gradients or logits that implicitly reflect the learning state of one modality to guide interventions in another.
**4.4 · p.2** Regardless of the method, the rebalancing learning process is based on the current imbalanced status, rather than the balanced status after instantaneous adjustment.
**4.5 · p.2** This deferred rebalancing strategy has an inherent limitation: it addresses modal imbalance only after it has occurred, mitigating its impact but failing to prevent the problem from arising in the first place.

## Paragraph 5

**5.1 · p.2** Can we design an instantaneous modality rebalancing method?
**5.2 · p.2** The answer is yes.
**5.3 · p.2** We propose a simple two-pass forward strategy: the first forward pass probes the modality strength and recalibrates the status weights instantaneously, while the second forward pass applies these calibrated weights to perform model learning under the balanced status.
**5.4 · p.2** Specifically, we first utilize geodesic multimodal mixup [Oh et al., 2023], a powerful tool to capture heterogeneous representation within hypersphere, to establish the relationship across modalities with fusion representations.
**5.5 · p.2** With this architecture, we can effortlessly adjust the modality strength between different modalities.
**5.6 · p.2** Subsequently, we perform the first forward pass to probe the strength of each modality based on information entropy.
**5.7 · p.2** Using this strength, we adjust the intervention intensity for different modalities in the mixup process.
**5.8 · p.2** With this adjustment, the fusion of different modalities achieves a more balanced status.
**5.9 · p.2** After that, the second forward pass is conducted to finalize the forward computation, loss calculation, gradient backpropagation, and parameter updates, all under a relatively balanced status.
**5.10 · p.2** This two-pass forward process, involving evaluation followed by balanced learning, is consistently applied throughout the entire training procedure.
**5.11 · p.2** To this end, this approach enables instantaneous multimodal rebalancing, maximizing the potential for improving the model’s overall performance.
**5.12 · p.2** Our contributions are listed as follows:

## Paragraph 6

**6.1 · p.2** A novel fusion representation strategy using geodesic multimodal mixup is proposed, enabling the dynamic adjustment of fusion weights based on modality strength.

## Paragraph 7

**7.1 · p.2** A novel two-pass forward strategy is proposed, which first probes the strength of modality imbalance and then facilitates multimodal learning under the balanced status in the second forward pass.

## Paragraph 8

**8.1 · p.2** A novel learning method that incorporates a two-pass forward approach into the entire training process is proposed, dynamically performing both the evaluation and balanced multimodal learning stages.

## Paragraph 9

**9.1 · p.2** Experiments reveal that our IPRM can achieve the best performance on various datasets by comparing with SOTA baselines.
