# 11 · GR-LoRA · Related Work

[原稿 PDF](../papers/11-GR-LoRA.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2** The advent of large-scale PTM (Steiner et al., 2022; Radford et al., 2021) has provided robust and generalizable representations for downstream tasks.
**1.2 · p.2** However, fully fine-tuning these models is computationally prohibitive and prone to catastrophic forgetting (French, 1999; French & Ferrara, 2020).
**1.3 · p.2** Consequently, PEFT (Han et al., 2024; Houlsby et al., 2019) has established itself as the mainstream approach for CIL.
**1.4 · p.2** By freezing the pre-trained backbone and optimizing only a minimal set of parameters, PEFT effectively preserves historical knowledge while accommodating new tasks.
**1.5 · p.2** Based on the structural integration of trainable parameters, existing approaches generally fall into three categories: prompt-based, adapter-based, and LoRA-based methods.
**1.6 · p.2** Prompt-based methods insert learnable tokens to encode knowledge via key-query retrieval mechanisms, such as L2P (Wang et al., 2022b) selects dynamic prompts from a pool to instruct the frozen backbone; DualPrompt (Wang et al., 2022a) utilizes general and expert prompts to separate task-invariant knowledge from task-specific ones; CODA-Prompt (Smith et al., 2023) employs a decomposed attention scheme to assemble prompts as weighted linear combinations of pool components.
**1.7 · p.2** Adapter-based methods, such as EASE (Zhou et al., 2024) mitigates feature degradation by integrating multiple adapter predictions with semantic-guided prototype synthesis; SSIAT (Tan et al., 2024) aligns new and old task features by continuously tuning shared adapters and estimating mean shifts; and MOS (Sun et al., 2025) optimizes inference efficiency by merging adapter parameters via a self-optimization retrieval mechanism.
**1.8 · p.2** LoRA-based methods, such as InfLoRA (Liang & Li, 2024) minimizes inter-task interference by imposing orthogonal constraints to isolate low-rank subspaces; CL-LoRA (He et al., 2025) splits the adaptation process by dedicating initial blocks to shared feature learning via early-exit distillation, while employing gradient reassignment on deeper blocks to preserve task-specific knowledge; LoRA-DRS (Liu & Chang, 2025) maintains representation stability by explicitly subtracting task-specific variations to construct a drift-resistant space; and MACIL (Wu et al., 2025) mitigates semantic drift by incorporating mean shift compensation and covariance calibration to align class representations across tasks.
**1.9 · p.2** Despite these advances, existing PTM-based CIL methods still struggle with stability-plasticity dilemma.
**1.10 · p.2** We propose GR-LoRA, a novel orthogonality-based low-rank adaptation method that simultaneously ensuring stability and enhancing plasticity through adaptive recycle gradient.

## Paragraph 2

**2.1 · p.2** Out-of-Distribution (OOD) detection (Sun et al., 2022; Yang & Xu, 2025) is critical for ensuring model reliability by identifying samples deviating from the training distribution.
**2.2 · p.2** Existing approaches generally fall into two paradigms: post-hoc scoring and training-time regularization.
**2.3 · p.2** Post-hoc methods derive uncertainty scores from pre-trained classifiers.
**2.4 · p.2** Baseline metrics, such as entropy (Liu et al., 2020), operate on the assumption that models exhibit higher confidence for In-Distribution (ID) samples than OOD samples.
**2.5 · p.2** In modular CIL, where distinct task-specific models are maintained, identifying the correct module is intrinsically an OOD problem (Aljundi et al., 2017).
**2.6 · p.2** Specifically, TUNA (Wang et al., 2025) has demonstrated that entropy minimization can effectively select the appropriate task-specific expert during inference.
**2.7 · p.2** Conversely, training-time methods modify the optimization objective to enforce compact decision boundaries.
**2.8 · p.2** A seminal approach is Outlier Exposure (Hendrycks et al., 2019; Du et al., 2022), which leverages large-scale auxiliary datasets to explicitly penalize the model’s confidence on anomalies.
**2.9 · p.2** Adapting this to CIL, methods such as TPL (Lin et al., 2024) leverage stored data from past tasks as surrogate OOD classes, thereby reinforcing the boundary discrimination between current and historical task.
