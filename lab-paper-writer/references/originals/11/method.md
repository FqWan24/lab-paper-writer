# 11 · GR-LoRA · Method

[原稿 PDF](../papers/11-GR-LoRA.pdf) · [全部论文](../README.md)

Source pages　[p. 3](method-p3.webp) · [p. 4](method-p4.webp) · [p. 5](method-p5.webp) · [p. 6](method-p6.webp)

编号公式　[p. 3　式 1、式 2、式 3](method-p3.webp) · [p. 4　式 4、式 5、式 6、式 7、式 8](method-p4.webp) · [p. 5　式 9、式 10、式 11、式 12、式 13、式 14、式 15](method-p5.webp)

Paragraph → page　1 → 3 / 2 → 3 / 3 → 3 / 4 → 3 / 5 → 3 / 6 → 3 / 7 → 4 / 8 → 4 / 9 → 4 / 10 → 4 / 11 → 4 / 12 → 4 / 13 → 4 / 14 → 4,5 / 15 → 5 / 16 → 5 / 17 → 5 / 18 → 5 / 19 → 5 / 20 → 5 / 21 → 5 / 22 → 5 / 23 → 5 / 24 → 6

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 7 · from 7.1

**7.1 · p.4** Before learning task t, the feature space of the new task is isolated by temporarily removing the accumulated LoRA parameters from previous tasks (Liu & Chang, 2025).

## Paragraph 12 · from 12.1

**12.1 · p.4** Upon the completion of task, the system must identify the optimal task-specific LoRA module for each input x without access to task identity (Wan & Yang, 2025).

## Paragraph 12 · from 12.3

**12.3 · p.4** A critical challenge in CIL is that historical modules often exhibit high confidence on current task data due to semantic overlap, acting as an OOD disturbance (Xu & Yang, 2025).
**12.4 · p.4** To mitigate this, we employ entropy as a selection metric (Wang et al., 2025).

## Paragraph 13 · from 13.1

**13.1 · p.4** However, sole reliance on intrinsic entropy is insufficient, as mismatched historical modules may still exhibit high confidence on current task data.
**13.2 · p.4** To address this, we propose two Mismatch Suppression strategies, comprising LMS and GMS.

## Paragraph 14 · from 14.3

**14.3 · p.5** Crucially, instead of enforcing a generic uniform distribution that risks degrading ID feature discriminability, we utilize the ground truth label as a directional OOD target.
**14.4 · p.5** This allows us to employ the standard CE loss to concentrate probability mass onto this foreign class, effectively suppressing activations on the module’s native classes while preserving historical performance.
**14.5 · p.5** To reduce the computational overhead of traversing all historical modules, we uniformly sample a single mismatched module index j per mini-batch to impose this constraint.

## Paragraph 15 · from 15.1

**15.1 · p.5** While LMS effectively prevents historical modules from overfitting to the current data, it provides only local regularization.
**15.2 · p.5** It fails to capture the converse failure mode, where task-specific modules of the current task over-generalize to classes from previous tasks, leading to global task confusion.
**15.3 · p.5** To address this limitation, we propose GMS, which synthesizes virtual OOD features across all task-specific modules to enforce a globally consistent decision boundary, as shown in Figure 2(c).

## Paragraph 20 · from 20.1

**20.1 · p.5** To analyze the plasticity of the proposed method, we study the attainable population risk under different parameter constraints from an optimization perspective.

## Paragraph 24 · from 24.1

**24.1 · p.6** As established in Theorem 3.2, by introducing task-specific module to recycle the residual gradient components, the plasticity gap is no longer governed by the entire discarded gradient, but only by the portion that cannot be represented within the subspace spanned by the task-specific module.
**24.2 · p.6** This result demonstrates that explicitly recycling non-orthogonal gradient components into task-specific module effectively restores the model’s usable optimization space, thereby mitigating the plasticity gap induced by orthogonal constraints.
