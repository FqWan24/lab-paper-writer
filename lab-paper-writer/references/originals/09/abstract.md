# 09 · TCMax · Abstract

[原稿 PDF](../papers/09-TCMax.pdf) · [全部论文](../README.md)

## Paragraph 1

**1 · p.1** Multimodal learning integrates data from diverse sensors to effectively harness information from different modalities.
**2 · p.1** However, recent studies reveal that joint learning often overfits certain modalities while neglecting others, leading to performance inferior to that of unimodal learning.
**3 · p.1** Although previous efforts have sought to balance modal contributions or combine joint and unimodal learning—thereby mitigating the degradation of weaker modalities with promising outcomes—few have examined the relationship between joint and unimodal learning from an information-theoretic perspective.
**4 · p.1** In this paper, we theoretically analyze modality competition and propose a method for multimodal classification by maximizing the total correlation between multimodal features and labels.
**5 · p.1** By maximizing this objective, our approach alleviates modality competition while capturing inter-modal interactions via feature alignment.
**6 · p.1** Building on Mutual Information Neural Estimation (MINE), we introduce Total Correlation Neural Estimation (TCNE) to derive a lower bound for total correlation.
**7 · p.1** Subsequently, we present TCMax, a hyperparameter-free loss function that maximizes total correlation through variational bound optimization.
**8 · p.1** Extensive experiments demonstrate that TCMax outperforms state-of-the-art joint and unimodal learning approaches.
