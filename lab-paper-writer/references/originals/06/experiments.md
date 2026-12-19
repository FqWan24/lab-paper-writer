# 06 · LFM · Experiments

[原稿 PDF](../papers/06-LFM.pdf) · [全部论文](../README.md)

Source pages　[p. 5](experiments-p5.webp) · [p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp) · [p. 8](experiments-p8.webp) · [p. 9](experiments-p9.webp) · [p. 10](experiments-p10.webp)

图表　[p. 6　表 1](experiments-p6.webp) · [p. 7　表 2](experiments-p7.webp) · [p. 8　表 3、表 4](experiments-p8.webp) · [p. 9　图 2、图 3](experiments-p9.webp) · [p. 10　表 5、图 4](experiments-p10.webp)

Paragraph → page　1 → 5,6 / 2 → 6 / 3 → 6 / 4 → 6,7 / 5 → 7 / 6 → 7 / 7 → 7 / 8 → 8 / 9 → 8 / 10 → 8,9 / 11 → 9 / 12 → 9 / 13 → 9 / 14 → 9,10

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.5** We select six widely used datasets, including KineticsSounds [2], CREMA-D [5], Sarcasm [4], Twitter2015 [49], NVGesture [42], and VGGSound [7] datasets, to validate our proposed method.
**1.2 · p.5** Among these datasets, the KineticsSounds, CREMA-D and VGGSound datasets consist of both audio and video modalities.
**1.3 · p.5** The KineticsSounds dataset, which contains 19,000 video clips categorized into 31 distinct actions, aims to advance video action recognition.
**1.4 · p.5** It is divided into a training set of 15,000 clips, a validation set of 1,900 clips, and a test set of 1,900 clips.
**1.5 · p.5** The CREMA-D dataset, encompassing 7,442 clips, is divided into six emotional categories to enhance speech emotion analysis, with 6,698 clips in the training set and 744 clips in the test set.
**1.6 · p.5** The VGGSound dataset, which contains 310 classes and a wide range of audio events in everyday life, is a relatively large dataset.
**1.7 · p.5** It includes 168,618 videos for training and validation, and 13,954 videos for testing.
**1.8 · p.5** Furthermore, the Sarcasm and Twitter2015 datasets consist of image and text modalities.
**1.9 · p.5** The Sarcasm dataset offers a compilation of 24,635 text-image pairs, divided into 19,816 for the training set, 2,410 for the validation set, and 2,409 for the test set.

## Paragraph 1 · from 1.11

**1.11 · p.6** Lastly, the NVGesture dataset is used to construct research that goes beyond the limitation of two modalities.

## Paragraph 2 · from 2.1

**2.1 · p.6** We select a wide range of baselines for comparison.
**2.2 · p.6** These baselines can be divided into two categories, i.e., traditional MML approaches and fusion methods with modal rebalancing strategies.
**2.3 · p.6** The former category encompasses techniques like feature concatenation (CONCAT), affine transformation (Affine) [32], channel-wise fusion (Channel) [22], multi-layer LSTM fusion (ML-LSTM) [30], prediction summation (Sum), prediction weighting (Weight) [45], and enhanced trust modal combination (ETMC) [17].
**2.4 · p.6** And the latter category includes MSES [15], G-Blend [38], OGM [31], Greedy [41], DOMFN [46], MSLR [47], PMR [13], AGM [24], MLA [52], ReconBoost [19], and MMPareto [40].

## Paragraph 3 · from 3.1

**3.1 · p.6** Following [31], we use accuracy (ACC) and mean Average Precision (MAP) as evaluation metrics for audio-video datasets.
**3.2 · p.6** For text-image datasets, we adopt ACC and Macro F1-score (F1) [4].
**3.3 · p.6** ACC measures the proportion of correct predictions to total predictions, indicating the overall predictive accuracy.
**3.4 · p.6** Macro F1 calculates the average of F1 scores across all categories, balancing precision and recall to evaluate performance evenly across classes.

## Paragraph 4 · from 4.1

**4.1 · p.6** In our experiments, we utilize raw data for experiments.
**4.2 · p.6** Following [31, 13], for the KineticsSounds and CREMA-D datasets, ResNet18 [18] serves as the foundational architecture for processing both audio and video data.
**4.3 · p.6** For video analysis, we select 10 frames from each clip and subsequently sample three frames uniformly as inputs.
**4.4 · p.6** We adapt ResNet18’s input channels from three to one to accommodate our data format [7].

## Paragraph 4 · from 4.6

**4.6 · p.7** For text-image datasets, our framework incorporates ResNet50 for images and BERT [9] for text processing.

## Paragraph 5 · from 5.1

**5.1 · p.7** The main results for all datasets, except VGGSound, are presented in Table 1, where “Our-H” and “Ours-LB” denote the proposed method based on heuristic strategy and learning-based strategy, respectively.
**5.2 · p.7** In Table 1, Unimodal-1 and Unimodal-2 refer to the audio and video modalities for audio-video datasets, and the image and text modalities for image-text datasets, respectively.
**5.3 · p.7** For NVGesture dataset, Unimodal-1/2/3 respectively denote the RGB/OF/Depth.

## Paragraph 5 · from 5.5

**5.5 · p.7** Compared with all baselines including traditional multimodal learning approaches and fusion methods with modal rebalancing strategies, our proposed method with learning-based strategy can achieve best performance by a large margin in almost all cases.

## Paragraph 5 · from 5.7

**5.7 · p.7** Across the Twitter2015 dataset, there is a discernible trend where the optimal unimodal performance outstrips that of multimodal joint learning.
**5.8 · p.7** Additionally, in other datasets, fusion methodologies devoid of rebalancing mechanisms manifest negligible enhancements relative to the foremost unimodal performance, notably on the CREMA-D and Sarcasm datasets.

## Paragraph 5 · from 5.10

**5.10 · p.7** Every modality rebalancing technique demonstrates significant improvements over traditional feature concatenation fusion.

## Paragraph 5 · from 5.12

**5.12 · p.7** For NVGesture dataset, differing from modal rebalancing methods restricted to scenarios with only two modalities, such as Greedy, our approach with learning-based strategy can address challenges in scenarios involving more than two modalities and achieve best results.

## Paragraph 6 · from 6.1

**6.1 · p.7** For the relatively large dataset VGGSound, we select a set of recent algorithms, including AGM [24], MLA [52], ReconBoost [19], and MMPareto [40], for experimental evaluation.
**6.2 · p.7** The results are shown in Table 2.

## Paragraph 7 · from 7.1

**7.1 · p.7** To comprehensively assess the effectiveness of our proposed method, we conduct experiments to study the influence of main components, i.e., contrastive learning (CL) and dynamic integration (DI).
**7.2 · p.7** The results are shown in Table 3, where the “CL” and “DI” denote that whether the contrastive learning and dynamic integration are applied during training.
**7.3 · p.7** The unimodal MAP results are based on audio and video modalities for KineticsSounds and CREMA-D datasets, and unimodal F1 results are based on image and text modalities for Sarcasm and Twitter2015 datasets.
**7.4 · p.7** Please note that dynamic integration depends on the contrastive learning loss.
**7.5 · p.7** Hence the method with dynamic integration but without contrastive learning cannot be performed.
**7.6 · p.7** From Table 3, we can see that both contrastive learning and dynamic integration can boost performance in multimodal learning.

## Paragraph 8 · from 8.1

**8.1 · p.8** We further study the impact of different integration strategies for contrastive loss and classification loss.
**8.2 · p.8** Specifically, we analyze three categories of integration strategy, i.e., constant, stepwise and dynamic strategy.

## Paragraph 9 · from 9.1

**9.1 · p.8** The experimental results are shown in Table 4.

## Paragraph 9 · from 9.4

**9.4 · p.8** In general, the model with a stepwise strategy can outperform the model with a constant strategy.

## Paragraph 9 · from 9.7

**9.7 · p.8** Moreover, the model with the learning-based strategy can achieve the best performance.
**9.8 · p.8** And the performance gap of this model is nil or negligible.

## Paragraph 10 · from 10.3

**10.3 · p.9** As the total epochs for different datasets are different, we change the x-axis as the proportion of the current epoch, i.e., #epoch/#total_epochs.

## Paragraph 10 · from 10.8

**10.8 · p.9** Hence, we can see that our method has good adaptability in different scenarios.

## Paragraph 10 · from 10.10

**10.10 · p.9** The answer is yes.
**10.11 · p.9** This issue can be easily verified by using a third-order polynomial function to approximate the learning-based curve.

## Paragraph 11 · from 11.1

**11.1 · p.9** As mentioned in the paper [25], modality gap characterizes the correlation between different modalities in multimodal learning.
**11.2 · p.9** And large modality gap leads to better performance in some situations.
**11.3 · p.9** We further illustrate the modality gap for CONCAT, G-Blend, MLA, and our method.
**11.4 · p.9** The results are shown in Figure 2.

## Paragraph 12 · from 12.1

**12.1 · p.9** We further exploit the robustness of the large-scale language vision pretrained model CLIP [33] model on Sarcasm and Twitter2015 datasets.
**12.2 · p.9** We replace the encoders for image and text as the corresponding encoders pretrained by CLIP and fine-tune the model on Sarcasm and Twitter2015 datasets respectively.

## Paragraph 14 · from 14.1

**14.1 · p.9** We utilize GradCAM [34] to showcase the visualization of image regions that attract the weak modality’s focus during training.

## Paragraph 14 · from 14.3

**14.3 · p.10** We compare the visualization for CONCAT and our proposed method.
**14.4 · p.10** The visualization results are presented in Figure 4, where the second, the third, and the last columns denote the results of the first, the seventh, and the last epoch, respectively.
