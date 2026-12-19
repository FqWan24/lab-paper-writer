# 11 · GR-LoRA · Experiments

[原稿 PDF](../papers/11-GR-LoRA.pdf) · [全部论文](../README.md)

Source pages　[p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp) · [p. 8](experiments-p8.webp) · [p. 9](experiments-p9.webp)

图表　[p. 6　表 1、图 3](experiments-p6.webp) · [p. 7　表 2](experiments-p7.webp) · [p. 8　表 3、表 4、表 5、图 4](experiments-p8.webp)

Paragraph → page　1 → 6 / 2 → 6 / 3 → 6 / 4 → 7 / 5 → 7 / 6 → 7 / 7 → 7,8 / 8 → 8 / 9 → 8 / 10 → 8,9

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.6** We train and evaluate our method on four widely used CIL benchmarks.
**1.2 · p.6** The benchmarks include CIFAR-100 (Krizhevsky et al., 2009) with 100 categories, and ImageNet-R (Hendrycks et al., 2021a), CUB-200 (Wah et al., 2011), and ImageNet-A (Hendrycks et al., 2021b), each comprising 200 categories.

## Paragraph 2 · from 2.1

**2.1 · p.6** Following CIL protocols (Liu & Chang, 2025), we evaluate performance using two metrics: the final accuracy ALast and the average accuracy AAvg.

## Paragraph 4 · from 4.2

**4.2 · p.7** Following prior work (Liang & Li, 2024; Liu & Chang, 2025), the model is optimized with Adam and a cosine annealing schedule.
**4.3 · p.7** All results are reported as the mean and standard deviation over three runs with different random seeds.
**4.4 · p.7** More implementation details and hyperparameter settings are provided in the Appendix A.

## Paragraph 6 · from 6.1

**6.1 · p.7** To assess the generalizability of GR-LoRA, we further evaluate it under standard short-task settings with 10 tasks on four benchmark datasets, as reported in Table 2.
**6.2 · p.7** The experimental results can be summarized as follows: (1) GR-LoRA demonstrates consistently strong performance across all evaluated settings, indicating robust generalization under short task sequences; (2) on more challenging benchmarks, including ImageNet-A and the fine-grained CUB-200, GR-LoRA remains competitive and maintains stable performance.

## Paragraph 7 · from 7.1

**7.1 · p.7** As shown in Table 3, we analyze the impact of each proposed component on ImageNet-R.

## Paragraph 8 · from 8.1

**8.1 · p.8** As shown in Figure 4, we analyze the evolution of module selection accuracy for each task on CIFAR-100 and ImageNet-R under the 20-task and 50-task setting after integrating LMS and GMS.
**8.2 · p.8** The results show that the proposed suppression strategies significantly improve the final model performance by increasing the accuracy of task-specific module selection at inference time.
**8.3 · p.8** Specifically, the two suppression strategies encourage each module to exhibit correct behavior on features corresponding to its associated task, while reducing confidence on mismatched features originating from other tasks.

## Paragraph 9 · from 9.1

**9.1 · p.8** As show in Table 4 we compare the Multiply-Accumulate operations computation (Molchanov et al., 2017), trainable parameters, and accuracy metrics (ALast and AAvg).
**9.2 · p.8** The results show that GR-LoRA consistently achieves superior accuracy while incurring only modest training and computation overhead, demonstrating a favorable performance–efficiency trade-off.
**9.3 · p.8** Moreover, the efficient variant E-GR-LoRA substantially reduces the number of trainable parameters with only negligible performance degradation, making it particularly suitable for resource-constrained scenarios.
**9.4 · p.8** In addition, sensitivity analysis with respect to the rank r shows that the proposed method is largely insensitive to rank variations.

## Paragraph 10 · from 10.2

**10.2 · p.9** Since our task-inference strategy relies on an entropy-based selection mechanism, each input needs to be evaluated by multiple task-specific branches during inference.
**10.3 · p.9** This design introduces non-negligible time overhead, which increases with the number of tasks.
**10.4 · p.9** However, such linear computational scaling is a systemic limitation of entropy-based routing architectures rather than a limitation specific to GR-LoRA.
