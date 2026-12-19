# 02 · BEM · Related Work

[原稿 PDF](../papers/02-BEM.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.2–3** Test-time adaptation (TTA) (Zhang et al., 2022; Shu et al., 2022; Ma et al., 2023; Karmanov et al., 2024; Zhao et al., 2024a; Lee et al., 2024; Chi et al., 2024; Ma et al., 2024) enables models to adapt changing distributions during testing time without accessing to the source domain data or extensive target domain data.
**1.2 · p.3** Within the spectrum of TTA settings, e.g., “fully” TTA (Wang et al., 2021; Zhao et al., 2023), “online” TTA (Lee & Chang, 2024; Lee et al., 2024), “continuous” TTA (Liu et al., 2024a; Song et al., 2023), and “prior” TTA (Wei et al., 2023; 2024), “online” TTA (Shu et al., 2022; Karmanov et al., 2024; Zhao et al., 2024a) focuses on adapting to individual samples and is particularly valuable in many application domains, such as autonomous driving, where weather conditions are constantly changing, and road monitoring, where traffic patterns are continually evolving.
**1.3 · p.3** MEMO (Zhang et al., 2022) is the pioneering work that proposes consistent predictions across diverse augmented views.
**1.4 · p.3** Following this, TPT (Shu et al., 2022) notably enhances the generalization capabilities of the CLIP (Radford et al., 2021) model to unseen test data by entropy minimization.
**1.5 · p.3** SwapPrompt (Ma et al., 2023) utilizes online and target prompts, enhancing the CLIP’s adaptability by preserving historical information and alternating prediction.
**1.6 · p.3** In contrast, TDA (Karmanov et al., 2024) adapts to streaming input data by constructing a dynamic key-value cache from historical data.
**1.7 · p.3** RLCF (Zhao et al., 2024a) incorporates reinforcement learning to distill knowledge into more compact models.
**1.8 · p.3** Among these works, MEMO (Zhang et al., 2022), TPT (Shu et al., 2022), and RLCF (Zhao et al., 2024a) are particularly challenging, as the model is reset after adapting a test instance, obviating the need to retain historical knowledge, and thereby accommodating continuously shifting test distributions.
**1.9 · p.3** Nonetheless, these methods are primarily designed for multi-class classification and may not be as effective in the more common multi-label scenario.

## Paragraph 2

**2.1 · p.3** Visual-language models (VLMs) (Li et al., 2021; Zhong et al., 2022; Radford et al., 2021; Li et al., 2023; Zeng et al., 2024), trained on massive image-text pairs (Sharma et al., 2018; Schuhmann et al., 2022), have demonstrated remarkable proficiency in cross-task learning.
**2.2 · p.3** To further enhance the transfer abilities of CLIP (Radford et al., 2021), researchers have developed various prompt learning techniques (Zhou et al., 2022b;a; Khattak et al., 2023; Li et al., 2024b; Yao et al., 2024; Guo et al., 2023; Xiangyu et al., 2024).
**2.3 · p.3** For instance, the groundbreaking work CoOp (Zhou et al., 2022b), and its advancement CoCoOp (Zhou et al., 2022a), are the first to propose optimizing context vectors to improve the generalization capabilities of CLIP.
**2.4 · p.3** Maple (Khattak et al., 2023) introduces a multimodal prompt learning method, designed to recalibrate both visual and language modalities.
**2.5 · p.3** Dept (Zhang et al., 2024a) and PromptKD (Li et al., 2024b) take on the challenge from the perspectives of knowledge retention and distillation, respectively, to promote robust generalization on novel tasks.
**2.6 · p.3** Exploiting the aligned visual-language space of CLIP (Radford et al., 2021), TAI-DPT (Guo et al., 2023), PVP (Xiangyu et al., 2024) and RC-TPL (Zhao et al., 2024b) propose to regard texts as images for prompt tuning in zero-shot multi-label image classification.
**2.7 · p.3** Investigations like DualCoOp (Sun et al., 2022), DualCoOp++ (Hu et al., 2023), and VLPL (Xing et al., 2024) consider more intricate tasks, enhancing multi-label classification capabilities in the partial-label scenario.
**2.8 · p.3** In contrast, our study focuses on a training-free paradigm, termed multi-label test-time adaptation, which obviates the need for the source training data and is exclusively at the testing instance level.
