# 22 · TaAM-CPT · Experiments

[原稿 PDF](../papers/22-TaAM-CPT.pdf) · [全部论文](../README.md)

Source pages　[p. 5](experiments-p5.webp) · [p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp) · [p. 8](experiments-p8.webp)

图表　[p. 5　图 3](experiments-p5.webp) · [p. 6　表 1、表 2、表 3、表 4、表 5](experiments-p6.webp) · [p. 7　表 6、表 7、表 8、表 9](experiments-p7.webp) · [p. 8　图 4、图 5、图 6](experiments-p8.webp)

Paragraph → page　1 → 5 / 2 → 5 / 3 → 6 / 4 → 6 / 5 → 6 / 6 → 6 / 7 → 6 / 8 → 6 / 9 → 6 / 10 → 6,7 / 11 → 7 / 12 → 7 / 13 → 7 / 14 → 7 / 15 → 7,8 / 16 → 8 / 17 → 8 / 18 → 8

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.5** We conduct extensive experiments on 13 datasets across video, image, and audio modalities.
**1.2 · p.5** For video classification, we select UCF101 and the large-scale datasets Kinetic-400/600/700.
**1.3 · p.5** For image classification, besides MSCOCO, VOC2007, and NUSWIDE used in previous works, we also select the VOC2012, ImageNet-mini, and Objects365 to evaluate our method.

## Paragraph 2 · from 2.1

**2.1 · p.5** We select the pre-trained models, open-sourced by the LAION [42], as the modality-specific encoders, i.e., ViCLIP-Base for video modality, CLIP-ViT-B-32 for image modality, and CLAP for audio modality.
**2.2 · p.5** The LLaMA-2-7B is selected for generating 100k text sentences for each modality, on a single Tesla V100, it takes about 2 hours.
**2.3 · p.5** By simply adding some spatial relationships instructions in the template, LLaMA-2-7B can generate texts that accurately reflect spatial relationships.
**2.4 · p.5** For each class-specific prompt, we initialize it as a vector with a length of 512, mean being 0, and std being 0.02.
**2.5 · p.5** During training, all modality-aligned text encoders are fixed, and only prompts are optimized.
**2.6 · p.5** We evaluate TaAM-CPT by top-1/5 accuracy and mean average precision (mAP) metrics.

## Paragraph 3 · from 3.1

**3.1 · p.6** To evaluate TaAM-CPT, besides the zero-shot performance comparison with pre-trained multimodal models (i.e. ViCLIP, CLIP, CLAP), we also compare its performance with existing SOTA methods on image classification and audio classification tasks.
**3.2 · p.6** Notably, in the zero-shot video classification field, there has been no research that explores a similar training setting, i.e., solely training with text data for prompt tuning.

## Paragraph 4 · from 4.1

**4.1 · p.6** We adopt the default prompt "a video of a [CLASS]" to obtain the zero-shot results of ViCLIP.
**4.2 · p.6** From Table 3, TaAM-CPT outperforms ZS-ViCLIP by 2.1% top-1 and 2.4% top-5 accuracy on UCF101.

## Paragraph 5 · from 5.1

**5.1 · p.6** For zero-shot image classification, we present the results in Table 1 and compare our approach with SOTAs TAI-DPT [16], TAI-Adapter [76], Data-free [66], and PVP [58] trained with complex prompt design or adapter module.
**5.2 · p.6** The results of ZS-CLIP are obtained by inputting the default prompt "a photo of a [CLASS]" to CLIP.
**5.3 · p.6** From Table 1, TaAM-CPT outperforms ZS-CLIP by a large margin of 12.5% and 12.4% mAP on MSCOCO and NUSWIDE, respectively.

## Paragraph 6 · from 6.1

**6.1 · p.6** The results for zero-shot audio classification with CLAP and recent SOTA PT-Text [26] are shown in Table 2.
**6.2 · p.6** Our TaAM-CPT outperforms ZS-CLAP with 3.7% and 9.0% accuracy on ESC50 and US8K, despite the high performance of CLAP.

## Paragraph 7 · from 7.1

**7.1 · p.6** Following TAI-DPT [16], we conduct the experiments of integrating TaAM-CPT with other supervised models in an off-the-shelf manner, further improving their performance.

## Paragraph 8 · from 8.1

**8.1 · p.6** We select the Base size model of Video Swin Transformer [33], MTV [65], AIM [67], UniFormerV2 [23], and UMT [24] as baselines.
**8.2 · p.6** The results are shown in Table 4.

## Paragraph 9 · from 9.3

**9.3 · p.6** In Table 6, while DualCoOp++* obtains promising performance, +TaAM-CPT can further enhance the image classification results.
**9.4 · p.6** Compared with +TAI-DPT and +PVP, our +TaAM-CPT achieves higher performance in all cases, and surpasses +PVP by considerable margins of 0.2%, 0.3%, and 1.2% mAP on these datasets.
**9.5 · p.6** Notably, TAI-DPT and PVP rely on costly prompt encoders and are only customized for a single image modality.

## Paragraph 10 · from 10.1

**10.1 · p.6** We also study the audio classification results of integrating with HTS-AT [5] and CrissCross [40].

## Paragraph 11 · from 11.1

**11.1 · p.7** We conduct further analysis to explore TaAM-CPT.

## Paragraph 12 · from 12.1

**12.1 · p.7** We first explore the feasibility of TaAM-CPT for unlimited modalities and categories.
**12.2 · p.7** For clarity, we adopt Bert-base [8] with 110MB parameters as reference.
**12.3 · p.7** TaAM-CPT initializes each prompt with a 512-d vector, meaning one class prompt occupies 512 parameters.
**12.4 · p.7** Therefore, for N modalities, TaAM-CPT can accommodate approximately 110,000,000 512n class prompts.

## Paragraph 13 · from 13.1

**13.1 · p.7** Our TaAM-CPT is designed as a general model toward unlimited modalities, exhibiting more robust object recognition capabilities than single modality-specific models.

## Paragraph 15 · from 15.1

**15.1 · p.7** The trainable parameters of TaAM-CPT are the class-specific prompts.

## Paragraph 15 · from 15.3

**15.3 · p.8** The novel concepts consist of additional labels (K400 with 20 video labels, MSCOCO with 20 image labels), and the novel audio modality (ESC50 with 20 labels), with each label containing 500 text descriptions using LLMs.

## Paragraph 15 · from 15.5

**15.5 · p.8** Among them, (K400_Novel_20, MSCOCO_Novel_20, and ESC50_Novel_20) represent the added new labels and new modality.
**15.6 · p.8** We can see that for the normal labels (K400_Normal_30, MSCOCO_Normal_30), whether they continue training (Continue training) or are frozen (Frozen), neither affects the learning of the new modality labels and maintains the performance that matches the initial joint training (Initial training).

## Paragraph 16 · from 16.1

**16.1 · p.8** Our TaAM-CPT is trained with text data generated by LLMs instead of modality-specific labeled data.
**16.2 · p.8** Therefore, we conduct various experiments with different sizes of text training data on the Kinetic-400, MSCOCO, and ESC50 datasets.
**16.3 · p.8** As shown in Figure 4, on the Kinetic-400 dataset with text data size being 1k, the top-1 accuracy is only 9.8% due to the insufficient number of text data for each class, which hinders the learning of robust class-specific representations.
**16.4 · p.8** However, as we continue to expand the scale of text training data, the corresponding text data for each class also increases gradually.
**16.5 · p.8** When the text data reaches 100K, our TaAM-CPT outperforms ZS-ViCLIP.
**16.6 · p.8** On the MSCOCO and ESC50 datasets, which contain 80 and 50 class labels, respectively, when the amount of text data is 5K, our method has already significantly surpassed ZS-CLIP and ZS-CLAP by 7% mAP and 2% top-1 accuracy.

## Paragraph 17 · from 17.1

**17.1 · p.8** We randomly selected 20 video classes on Kinetic-400.
**17.2 · p.8** For each video sample, we computed its similarity with each video prompt, resulting in a 400-d vector and using t-SNE [49] for visualization, which reflects the learning process of each video class prompt in Figure 5.
**17.3 · p.8** Since the initialization method is identical, video samples from the same category show a uniform distribution before model training (Step: 0).

## Paragraph 18 · from 18.1

**18.1 · p.8** We select Kinetic-400, MSCOCO, and ESC50 datasets, which contain 400, 80, and 50 class labels, respectively.
**18.2 · p.8** As shown in Figure 6, before model training (Step: 0), the prompt pools for each modality are initialized in the same vector.
