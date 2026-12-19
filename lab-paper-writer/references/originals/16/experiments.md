# 16 · IntS² · Experiments

[原稿 PDF](../papers/16-IntS2.pdf) · [全部论文](../README.md)

Source pages　[p. 5](experiments-p5.webp) · [p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp)

图表　[p. 5　表 1](experiments-p5.webp) · [p. 6　表 2、表 3、图 3](experiments-p6.webp) · [p. 7　表 4、图 4、图 5](experiments-p7.webp)

Paragraph → page　1 → 5 / 2 → 6 / 3 → 6 / 4 → 6 / 5 → 6,7 / 6 → 7 / 7 → 7 / 8 → 7 / 9 → 7 / 10 → 7

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.5** Following prior works (Zhou et al. 2025b; Zhang et al. 2026) to evaluate the performance of our method on nine benchmark datasets in CLIP-based CIL, i.e. CIFAR100 (Krizhevsky, Hinton et al. 2009), CUB200 (Wah et al. 2011), ObjectNet (Barbu et al. 2019), ImageNet-R (Hendrycks et al. 2021), FGVCAircraft (Maji et al. 2013), StanfordCars (Krause et al. 2013), Food101 (Bossard, Guillaumin, and Van Gool 2014), SUN397 (Xiao et al. 2010), and UCF101 (Soomro, Zamir, and Shah 2012).

## Paragraph 3 · from 3.1

**3.1 · p.6** We compare IntS2 with representative methods.

## Paragraph 4 · from 4.1

**4.1 · p.6** All methods are implemented in PyTorch and evaluated on a single NVIDIA RTX 4090 GPU.
**4.2 · p.6** For fair comparison, all methods use the same pre-trained CLIP ViT-B/16 backbone (Zhou et al. 2025b).
**4.3 · p.6** Following prior work (Zhang et al. 2026), we adapt CLIP to the downstream data with lightweight fine-tuning on the first task.

## Paragraph 4 · from 4.5

**4.5 · p.6** After this adaptation stage, the CLIP backbone is frozen and used to extract visual and textual features for all subsequent tasks.
**4.6 · p.6** We use the same hyperparameter configuration across all datasets.

## Paragraph 5 · from 5.1

**5.1 · p.6** We compare IntS2 with representative CIL methods across nine benchmarks under different settings.
**5.2 · p.6** Results are reported in Table 1, with performance curves presented in Figure 3.
**5.3 · p.6** Visual adaptation methods generally show limited performance, indicating that visual-only adaptation cannot fully exploit the textual information provided by vision-language models.

## Paragraph 6 · from 6.1

**6.1 · p.7** We further evaluate IntS2 under substantially longer task sequences containing 20, 25, and 50 tasks, with results summarized in Table 3.
**6.2 · p.7** As the sequence length increases, accumulating heterogeneous cross-modal knowledge within a single joint space increasingly favors shared knowledge while weakening task-specific knowledge.
**6.3 · p.7** This limitation becomes more pronounced over long task sequences and leads to a progressive loss of model plasticity.

## Paragraph 7 · from 7.1

**7.1 · p.7** Table 2 evaluates shared knowledge, task-specific knowledge, and adaptive integration.
**7.2 · p.7** Shared knowledge improves performance by capturing reusable cross-modal knowledge across observed tasks, while task-specific knowledge provides further gains by preserving knowledge induced by individual task distributions.
**7.3 · p.7** Adaptive integration further improves performance by modulating task-specific scores according to task relevance.

## Paragraph 9 · from 9.1

**9.1 · p.7** Table 4 compares the computational and storage costs of different methods.
**9.2 · p.7** IntS2 estimates covariance statistics and derives the corresponding projection matrices in closed form, thereby avoiding iterative optimization for each task.

## Paragraph 9 · from 9.4

**9.4 · p.7** Although IntS2 maintains task-specific projection matrices for observed tasks, these matrices are compact and do not require exemplar memory.
**9.5 · p.7** Compared with methods that additionally store textual descriptions or other auxiliary information, IntS2 incurs a more moderate storage overhead.

## Paragraph 10 · from 10.1

**10.1 · p.7** Figure 5 presents representative cases in which shared knowledge alone yields incorrect predictions, whereas incorporating task-specific scores corrects the final decision.
**10.2 · p.7** A negative ∆S indicates that the shared score of a confusing class exceeds that of the correct class, while a positive ∆T reflects the relative gain introduced by task-specific knowledge.
