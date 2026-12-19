# 14 · IPRM · Experiments

[原稿 PDF](../papers/14-IPRM.pdf) · [全部论文](../README.md)

Source pages　[p. 4](experiments-p4.webp) · [p. 5](experiments-p5.webp) · [p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp)

图表　[p. 5　表 1、表 2、表 3](experiments-p5.webp) · [p. 6　表 4、表 5、图 2、图 3](experiments-p6.webp) · [p. 7　表 6、图 4](experiments-p7.webp)

Paragraph → page　1 → 4 / 2 → 4 / 3 → 4 / 4 → 4 / 5 → 4,5 / 6 → 5 / 7 → 5 / 8 → 5,6 / 9 → 6 / 10 → 6 / 11 → 6 / 12 → 6 / 13 → 6 / 14 → 6 / 15 → 6,7 / 16 → 7 / 17 → 7

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.4** We utilize five datasets for experiments, i.e., CREMA-D [Cao et al., 2014], KSounds [Arandjelovic and Zisserman, 2017], NVGesture [Molchanov et al., 2016], IEMOCAP [Busso et al., 2008], and Sarcasm [Cai et al., 2019] datasets.
**1.2 · p.4** Among these datasets, the CREMA-D and KSounds datasets involve audio and video modalities.
**1.3 · p.4** NVGesture consists of RGB, optical flow (OF), and Depth modalities.
**1.4 · p.4** IEMOCAP is also a trimodal dataset, which contains audio, video and text modalities.

## Paragraph 2 · from 2.1

**2.1 · p.4** The CREMA-D dataset contains 7,442 clips from 91 actors.
**2.2 · p.4** And it is divided into a training set with 6,698 samples and a testing set with 744 samples.
**2.3 · p.4** The KSounds dataset is divided into a training set with 15K samples, a validation set with 1.9K samples, and a testing set with 1.9K samples.
**2.4 · p.4** For NVGesture dataset, it is split as 1,050 data points for training and 482 for testing.
**2.5 · p.4** And IEMOCAP dataset is split as a training set with 3,318 samples and a testing set with 1,107 samples.

## Paragraph 3 · from 3.1

**3.1 · p.4** Considering that geodesic multimodal mixup can be treated as a modified fusion function, we first utilize unimodal approaches and naive fusion strategies including Concat, Sum and Weight for comparison.
**3.2 · p.4** Furthermore, a wide range of SOTA rebalanced multimodal learning approaches are used for comparison.

## Paragraph 4 · from 4.1

**4.1 · p.4** Following [Zhang et al., 2024; Yang et al., 2024a], the accuracy and mean average precision (MAP) are used to evaluate the performance on CREMA-D and KSounds datasets.
**4.2 · p.4** Furthermore, for the remaining datasets, we utilize accuracy and macro F1 (Macro-F1) for evaluation.
**4.3 · p.4** The accuracy evaluates the degree of agreement between predictions and ground-truth labels.

## Paragraph 5 · from 5.1

**5.1 · p.4** Following [Peng et al., 2022], we adopt ResNet18 [He et al., 2016] as backbones for both audio and video modalities on CREMA-D and KSounds datasets.
**5.2 · p.4** And the models are trained from scratch.
**5.3 · p.4** For NVGesture dataset, we use I3D [Carreira and Zisserman, 2017] as unimodal backbone, as described in [Wu et al., 2022].
**5.4 · p.4** Following [Zhang et al., 2024], we respectively employ large pretrained model M3AE [Geng et al., 2022] and CAV-MAE [Gong et al., 2023] as encoders for image/text and audio modalities on IEMOCAP dataset.
**5.5 · p.4** For Sarcasm, ResNet50 is utilized for the image modality and BERT [Devlin et al., 2019] for the text modality, which is consistent with [Yang et al., 2024a].

## Paragraph 5 · from 5.8

**5.8 · p.5** It is then reduced by a factor of 10 when the loss saturates.
**5.9 · p.5** The batch size is set to be 64 for CREMA-D, KSounds and Sarcasm, while is respectively set to be 2 and 16 for NVGesture and IEMOCAP due to out-of-memory issue.

## Paragraph 5 · from 5.11

**5.11 · p.5** Unless otherwise specified, the mixup in our experiments all uses the paired sample method, and we will discuss the impact of this strategy in subsection 5.5.

## Paragraph 6 · from 6.1

**6.1 · p.5** We first compare our method with unimodal approaches and naive multimodal learning with different fusion functions, i.e., concat, sum, and weight [Yang et al., 2019].
**6.2 · p.5** The results are reported in Table 1, where “A/A/R/A/I” and “V/V/O/V/T” denote the abbreviations of the modalities used for evaluation across all datasets, and “D/T” respectively denote the abbreviations of depth (for NVGesture dataset) and text (for IEMOCAP dataset).

## Paragraph 7 · from 7.1

**7.1 · p.5** Then we compare our IPRM with various existing SOTA rebalanced multimodal learning approaches.
**7.2 · p.5** Table 2 provides the corresponding results, where the results of OGM and PMR on NVGesture and IEMOCAP datasets are denoted as “N/A” as these approaches cannot be applied to the case with three modalities.

## Paragraph 8 · from 8.1

**8.1 · p.5** We study the impact of key components of our IPRM, including geodesic multimodal mixup, EMA strategy, and two-pass forward phase.

## Paragraph 9 · from 9.2

**9.2 · p.6** The results reveal that both geodesic multimodal mixup, EMA strategy and two-pass forward phase can boost performance.
**9.3 · p.6** On CREMA-D, KSounds, and IEMOCAP datasets, the most significant performance improvement is attributed to the use of geodesic multimodal mixup.

## Paragraph 11 · from 11.1

**11.1 · p.6** In IPRM, we utilize paired multimodal data to perform model training.
**11.2 · p.6** Thus we do not discuss the fusion strategy for category label when we apply the geodesic multimodal mixup [Oh et al., 2023] in our method.
**11.3 · p.6** In practical scenarios, unpaired multimodal data may often be used for training.
**11.4 · p.6** Therefore, this section discusses the impact of paired and unpaired sampling strategies on the overall performance.

## Paragraph 11 · from 11.8

**11.8 · p.6** From Figure 3, we can see that across all datasets, the overall performance of the unpaired sampling method is slightly inferior to that of the paired sampling method.

## Paragraph 12 · from 12.1

**12.1 · p.6** As IPRM adopts a two-pass forward strategy, we compare the computation cost to illustrate the influence of training time.
**12.2 · p.6** We report the accuracy and computation cost on CREMA-D for naive MML, MLA, LFM, and IPRM.
**12.3 · p.6** The results in Table 4 show that IPRM exhibits slightly slower training compared to naive MML.
**12.4 · p.6** However, it achieves the best performance among all methods.
**12.5 · p.6** Notably, the IPRM’s algorithmic complexity remains linear with respect to the sample size N, i.e., O(N), reflecting its linear scalability.

## Paragraph 13 · from 13.1

**13.1 · p.6** For trimodal datasets, we employ the GMM strategy between any two modalities to achieve modal fusion.
**13.2 · p.6** Consequently, our structure incorporates three fused classification heads.
**13.3 · p.6** For instance, in NVGesture dataset, the classification heads correspond to RGB and OF, RGB and depth, as well as OF and depth.
**13.4 · p.6** However, this structure is somewhat cumbersome.

## Paragraph 14 · from 14.1

**14.1 · p.6** Specifically, we design random modality sampling strategy for trimodal dataset.
**14.2 · p.6** In the architecture, we only utilize one classifier for all three modalities.
**14.3 · p.6** During the forward phase, we randomly select two modalities to perform modality fusion.
**14.4 · p.6** We compare these two strategies on trimodal datasets, i.e., NVGesture and IEMOCAP datasets.
**14.5 · p.6** The results in Table 5 demonstrate that the method based on the random modality sampling strategy achieves comparable results, where the random modality sampling strategy and the strategy adopted in the paper are respectively denoted as “Single-CLS” and “Tri-CLS”.

## Paragraph 15 · from 15.1

**15.1 · p.6** We further study the applicability of IPRM for large-scale language vision pre-trained models like CLIP [Radford et al., 2021] on Sarcasm dataset.

## Paragraph 15 · from 15.3

**15.3 · p.7** Then the fine-tuning process is performed to fit the downstream task.
**15.4 · p.7** The accuracy performance is reported in Table 6, where we utilize “CLIP+Method” to denote the specific Method to train the models with replaced encoders.

## Paragraph 16 · from 16.1

**16.1 · p.7** To study the properties of the learned embeddings for different methods, we present the visualization results by using t-SNE [Van der Maaten and Hinton, 2008] on CREMA-D dataset.

## Paragraph 17 · from 17.1

**17.1 · p.7** The t-SNE visualzation results on CREMA-D dataset are presented in Figure 4, where we also present the average distance of each multimodal data sample to its respective cluster center in each sub-figure.
**17.2 · p.7** We can find that our IPRM can achieve smaller distance compared with the remaining approaches, demonstrating that IPRM effectively learns discriminative representations.
