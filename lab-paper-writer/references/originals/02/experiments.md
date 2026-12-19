# 02 · BEM · Experiments

[原稿 PDF](../papers/02-BEM.pdf) · [全部论文](../README.md)

Source pages　[p. 7](experiments-p7.webp) · [p. 8](experiments-p8.webp) · [p. 9](experiments-p9.webp) · [p. 10](experiments-p10.webp)

图表　[p. 8　表 1](experiments-p8.webp) · [p. 9　表 2、表 3、表 4、表 5](experiments-p9.webp) · [p. 10　表 6、表 7、图 3](experiments-p10.webp)

Paragraph → page　1 → 7 / 2 → 7 / 3 → 7 / 4 → 7 / 5 → 8 / 6 → 8 / 7 → 9 / 8 → 9 / 9 → 9,10 / 10 → 10 / 11 → 10 / 12 → 10

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.7** We utilize the widely employed CLIP (Radford et al., 2021) model as source model and select the multi-label datasets VOC (Everingham et al., 2010), MSCOCO (Lin et al., 2014), and NUSWIDE (Chua et al., 2009) as target domains.
**1.2 · p.7** The VOC dataset includes 20 categories, covering both VOC2007 and VOC2012 versions, which contain 4,952 and 5,823 test images, respectively.
**1.3 · p.7** The MSCOCO dataset extends the category range to 80, and for testing purposes, we employ the validation sets of COCO2014 with 40,504 images and COCO2017 with 5,000 images, as the test set labels are not accessible.

## Paragraph 2 · from 2.1

**2.1 · p.7** All experiments are based on the CLIP model, encompassing RN50, RN101, ViT-B/32, and ViT-B/16 architectures, each consisting of an image encoder and a corresponding text encoder.
**2.2 · p.7** For the initialization of the view and caption prompts, we employ the token embedding of the “a photo of a” hard prompt as initialization weights and another using learned prompts from CoOp (Zhou et al., 2022b) and MaPLE (Khattak et al., 2023).
**2.3 · p.7** The learning rate for the view prompt is 1e-2, while for the caption prompt is 1e-3.
**2.4 · p.7** For all settings, multi-label test-time adaptation is performed on a single instance, i.e., the batch size is 1.
**2.5 · p.7** The ratio for filtering confident views and captions is 0.1.
**2.6 · p.7** The optimizer is AdamW (Loshchilov & Hutter, 2019) with a single update step, followed by immediate inference on the test instance.
**2.7 · p.7** Following PVP (Xiangyu et al., 2024), we collect 100k text descriptions for each dataset, resulting in a total size of 300k text description base.

## Paragraph 3 · from 3.1

**3.1 · p.7** To our knowledge, our work is the first to investigate the feasibility of traditional entropy minimization in the multi-label setting.

## Paragraph 4 · from 4.1

**4.1 · p.7** Table 1 compares ML–TTA with both online and episdoic TTA methods on different CLIP (Radford et al., 2021) architectures, demonstrating the superior performance across various multi-label datasets.
**4.2 · p.7** Specifically, for the RN50 and RN101 architectures on COCO2014/2017 (Lin et al., 2014) datasets, ML–TTA achieves 4∼5% improvement in mAP over the original CLIP (Radford et al., 2021) model, whereas TPT (Shu et al., 2022) and DiffTPT (Feng et al., 2023) yield only 1% enhancement.
**4.3 · p.7** Despite introducing dual-memory network knowledge from historical samples, DMN (Zhang et al., 2024b) and TDA Karmanov et al. (2024) present a slight performance decline, due to intensifying the optimization bias towards top-1 label.
**4.4 · p.7** Notably, RLCF (Zhao et al., 2024a) employs a reinforcement learning-based knowledge distillation and more adaptation steps, resulting in a catastrophic degradation in the multi-label adaptation performance for smaller models due to excessive optimizations of top-1 label.

## Paragraph 5 · from 5.1

**5.1 · p.8** For the vision transformer series architectures, compared to CLIP (Radford et al., 2021), ML–TTA consistently achieves 2 ∼4% mAP improvement on the COCO2014/2017 (Lin et al., 2014) and VOC2007/2012 (Everingham et al., 2010) datasets.
**5.2 · p.8** However, most TTA methods, except TDA (Karmanov et al., 2024) and DART (Liu et al., 2024b), exhibit a slight performance decrement, particularly among episodic methods.
**5.3 · p.8** Additionally, we observed an intriguing observation: all TTA methods, excluding RLCF (Zhao et al., 2024a), fail to substantially enhance the mAP performance of CLIP (Radford et al., 2021) on the NUSWIDE (Chua et al., 2009) dataset, with an improvement of merely about 1%.
**5.4 · p.8** This may be attributed to the low image resolution of NUSWIDE dataset, where random data augmentation struggles to preserve sufficient visual information.

## Paragraph 6 · from 6.1

**6.1 · p.8** For this comparison, we adopt the learned prompt from CoOp (Zhou et al., 2022b) and Maple (Khattak et al., 2023) to initialize the prompt weights, replacing the template “a photo of a [CLS]” employed in the original CLIP model.
**6.2 · p.8** As shown in Table 2, the application of both CoOp and Maple prompt weights in our ML–TTA framework results in a significant enhancement of over 4% in mAP on the COCO2014/2017 datasets.
**6.3 · p.8** For instance, the mAP increases from 47.53% to 51.58% and from 47.32% to 51.39% on COCO2014/2017 with CoOp prompt initialization, whereas other episdoic methods, TPT (Shu et al., 2022) and DiffTPT (Feng et al., 2023), yield improvements of no more than 1.5%.

## Paragraph 8 · from 8.1

**8.1 · p.9** Furthermore, we analyze adapting time per test instance with methods that also do not require retaining historical knowledge.
**8.2 · p.9** Table 4 shows that ML-TTA presents a significant advantage compared to DiffTPT, which involves generating multiple pseudo-images via a diffusion model, and RLCF, which requires distillation from a teacher model along with more gradient update steps.

## Paragraph 9 · from 9.1

**9.1 · p.9** In Table 5, we discuss the effectiveness of different components within our proposed ML–TTA framework on the COCO2014 and VOC2007 datasets, including view prompt (VP, i.e., TPT (Shu et al., 2022)), caption prompt (CP), and Bound Entropy Minimization (BEM).
**9.2 · p.9** Across both RN50 and ViT-B/16 architectures, BEM consistently enhances the mAP performance of VP, CP, and VP+CP, which indicates the reasonable effectiveness of our proposed Bound Entropy Minimization objective.

## Paragraph 10 · from 10.1

**10.1 · p.10** Here, we conduct a comparison between Bound Entropy Minimization (BEM) and the conventional binary cross-entropy (BCE) loss function in multi-label classification tasks.
**10.2 · p.10** Specifically, we regarded the weak label set of confident views as hard labels for those views and the strong label set of confident captions as hard labels for those captions, then using BCE loss to optimize the view and caption prompts.
**10.3 · p.10** The results are shown in Table 6.
**10.4 · p.10** Compared to CLIP, the mAP improvement using BCE loss on the COCO2014 is less than 1%.
**10.5 · p.10** In contrast, our BEM objective surpasses BCE loss by 3∼4% in mAP across all benchmarks, which demonstrates BEM is not only more effective than vanilla entropy minimization but also more robust compared to binary cross-entropy loss.

## Paragraph 11 · from 11.1

**11.1 · p.10** Following TPT (Shu et al., 2022), we conduct parameter experiments of different numbers of augmented views on the COCO2014 dataset using ViT-B/16 architecture.
**11.2 · p.10** As depicted in Figure 3, as the number of views increases from 1 to 128, the mAP performance of RLCF and ML–TTA both show an upward trend and begin to stabilize at 64 views.

## Paragraph 12 · from 12.1

**12.1 · p.10** We also investigate the impact of allocating different numbers of retrieved captions for each augmented view on the performance of ML–TTA.
**12.2 · p.10** As shown in Table 7, when only one caption is allocated to each view, ML–TTA outperforms CLIP or TPT by 3∼4%.
**12.3 · p.10** As the number of captions increases, the performance of ML–TTA gradually improves until it stabilizes.
