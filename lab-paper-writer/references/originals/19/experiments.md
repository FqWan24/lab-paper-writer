# 19 · AUG · Experiments

[原稿 PDF](../papers/19-AUG.pdf) · [全部论文](../README.md)

Source pages　[p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp) · [p. 8](experiments-p8.webp) · [p. 9](experiments-p9.webp) · [p. 10](experiments-p10.webp)

图表　[p. 7　表 1](experiments-p7.webp) · [p. 8　表 2、表 3、图 2、图 3](experiments-p8.webp) · [p. 9　图 4、图 5、图 6、图 7](experiments-p9.webp) · [p. 10　表 4、表 5](experiments-p10.webp)

Paragraph → page　1 → 6 / 2 → 6 / 3 → 6 / 4 → 6 / 5 → 6,7 / 6 → 7 / 7 → 7 / 8 → 8 / 9 → 8 / 10 → 8 / 11 → 8 / 12 → 8 / 13 → 8 / 14 → 8,9 / 15 → 9 / 16 → 9 / 17 → 9,10 / 18 → 10

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.6** We carry out the experiments on six extensive multimodal datasets, i.e., CREMAD [4], KSounds [2], NVGesture [31], VGGSound [6], Twitter [51], and Sarcasm [3] datasets.
**1.2 · p.6** The CREMAD, KSounds, and VGGSound datasets consist of audio and video modalities.
**1.3 · p.6** NVGesture dataset contains three modalities, i.e., RGB, optical flow (OF), and Depth.

## Paragraph 2 · from 2.1

**2.1 · p.6** To ensure a fair comparison, we strictly follow the data partitioning strategy adopted by representative methods [42, 35, 52, 21].
**2.2 · p.6** Specifically, the CREMAD dataset contains 7,442 clips, which are divided into training set with 6,698 samples and testing set with 744 samples.
**2.3 · p.6** For KSounds dataset, which contains 19,000 video clips, is divided into training set with 15,000 clips, validation set with 1,900 clips, and testing set with 1,900 clips.
**2.4 · p.6** VGGSound dataset includes 168,618 videos for training and validation, and 13,954 videos for testing.
**2.5 · p.6** The NVGesture dataset is divided into 1,050 samples for training and 482 samples for testing.
**2.6 · p.6** Twitter dataset is divided into training set with 3,197 pairs, validation set with 1,122 pairs and testing set with 1,037 pairs.
**2.7 · p.6** Sarcasm dataset includes 19,816 pairs for the training set, 2,410 pairs for the validation set, and 2,409 pairs for the testing set.

## Paragraph 3 · from 3.1

**3.1 · p.6** We select two categories of methods for comparison, i.e., traditional multimodal fusion methods and rebalanced multimodal learning methods.
**3.2 · p.6** In detail, traditional multimodal fusion methods include concatenation fusion (Concat), affine transformation fusion (Affine) [36], multi-layers lstm fusion (ML-LSTM) [34], prediction summation fusion (Sum) [48], and prediction weighting fusion (Weight) [48].

## Paragraph 4 · from 4.1

**4.1 · p.6** Following the setting of MLA [52] and ReconBoost [21], we adopt accuracy, mean average precision (MAP) and MacroF1 as evaluation metrics.
**4.2 · p.6** The accuracy measures the proportion of correct predictions of total predictions.
**4.3 · p.6** MAP returns the average precision of all samples.

## Paragraph 5 · from 5.1

**5.1 · p.6** Following OGM [35], we employ ResNet18 [19] as the backbone to encode audio and video for CREMAD, KSounds and VGGSound datasets.
**5.2 · p.6** All the parameters of the backbone are randomly initialized.
**5.3 · p.6** For NVGesture dataset, we employ the I3D [5] as unimodal branch following the setting of [45].
**5.4 · p.6** We initialize the encoder with the pre-trained model trained on ImageNet.

## Paragraph 5 · from 5.6

**5.6 · p.6** Here, D denotes the output dimensions of encoders, “Layer1”/“Layer2” are fully connected layer, and “ReLU” denotes the ReLU [1] activation layer.
**5.7 · p.6** Furthermore, the Layer2 is utilized as shared head for all modalities as described in Section 3.
**5.8 · p.6** Both Layer1 and Layer2 are randomly initialized.
**5.9 · p.6** In addition, all hyper-parameters are selected by using the cross-validation strategy.

## Paragraph 5 · from 5.12

**5.12 · p.6** During training, the learning rate is progressively reduced by a factor of ten upon observing loss saturates.
**5.13 · p.6** The batch size is set to be 64 for CREMAD and KSounds datasets, 16 for VGGSound dataset, and 2 for NVGesture dataset.

## Paragraph 5 · from 5.19

**5.19 · p.7** The batch size is set to 32 for Twitter and Sarcasm datasets.
**5.20 · p.7** The other parameter settings are the same as audio-video datasets.
**5.21 · p.7** For comparison methods, the source codes of all baselines are kindly provided by their authors.
**5.22 · p.7** For fair comparison, all baselines also adopt the same backbone and initialization strategy for the experiment.

## Paragraph 6 · from 6.1

**6.1 · p.7** The classification results on all datasets are reported in Table 1, where “−” denotes that corresponding methods cannot applied to the dataset with more than two modalities.
**6.2 · p.7** And Unimodal-1/2/3 is used to denote the results based on unimodal.
**6.3 · p.7** Unimodal-1/2 respectively denote the video/audio for CREMAD and KSounds, and text/image for Twitter and Sarcasm.
**6.4 · p.7** Unimodal-1/2/3 denotes the RGB/OF/Depth modality for NVGesture dataset, respectively.
**6.5 · p.7** Furthermore, the results with a gray background indicate that the performance based on multimodal learning is inferior to that of the best unimodal approach.

## Paragraph 10 · from 10.2

**10.2 · p.8** The accuracy results on CREMAD and KSounds datasets are reported in Table 2.

## Paragraph 10 · from 10.5

**10.5 · p.8** While the unimodal performance of the method using all objectives may not always reach the highest level, it achieves a more balanced classification performance across modalities.

## Paragraph 11 · from 11.1

**11.1 · p.8** We further investigate the impact of residual learning on classification performance by comparing the performance of all t classifiers with that of the first t −1 classifiers during the training.
**11.2 · p.8** The results are presented in Figure 3, where the former accuracy is denoted as “Full Prediction” and the latter is denoted as “Prediction of t −1 CLS”.
**11.3 · p.8** In Figure 3, we also present the number of the video classifier.
**11.4 · p.8** We observe that the number of classifiers for the video modality has increased, and the performance of all t classifiers is generally superior to that of the first t −1 classifiers.

## Paragraph 12 · from 12.1

**12.1 · p.8** We conduct an experiment to study the influence of adaptive classifier assignment strategy.
**12.2 · p.8** Specifically, we design a fixed classifier assignment strategy for comparison.
**12.3 · p.8** This approach allocates n(fix) classifiers for weak modality during the init stage.

## Paragraph 13 · from 13.1

**13.1 · p.8** The results on CREMAD dataset are reported in Table 3, where n(fix) is set to be 10 and 12.
**13.2 · p.8** The results in Table 3 demonstrate that our proposed adaptive classifier assignment strategy can boost performance compared with fixed classifier strategy.

## Paragraph 14 · from 14.1

**14.1 · p.8** We further study the property of embeddings through visualization.

## Paragraph 14 · from 14.5

**14.5 · p.9** Compared to ReconBoost, our method demonstrates significantly superior classification performance on the video modality, with several distinct categories highlighted by circle markers in Figure 4 (f).

## Paragraph 15 · from 15.1

**15.1 · p.9** Considering that our method introduces additional computational overhead due to the use of the sustained boosting strategy, we compare its training cost with that of competitive SOTA baselines, including Naive, PMR, AGM, MLA, and ReconBoost, through empirical experiments under the same setting.
**15.2 · p.9** The results are shown in Figure 5.

## Paragraph 16 · from 16.1

**16.1 · p.9** To further validate the convergence of the gap function, we conducted experiments on the CREMAD dataset.

## Paragraph 16 · from 16.3

**16.3 · p.9** It can be observed that as training progresses, the gap function gradually converges.
**16.4 · p.9** Moreover, we report the accuracy changes during training in Figure 7.

## Paragraph 17 · from 17.1

**17.1 · p.9** Since our method utilizes multiple designed classifiers for weak modality, it essentially utilizes more model parameters than baselines.
**17.2 · p.9** Does our method benefit solely from having more model parameters?

## Paragraph 17 · from 17.5

**17.5 · p.10** Then we run the baselines and our method on CREMAD dataset.
**17.6 · p.10** The results are shown in Table 4.
**17.7 · p.10** From Table 4, we can find that our approach improves accuracy by nearly 20% with only an additional 1M parameters compared to naive MML with the same network architecture.
**17.8 · p.10** Our method also outperforms the naive MML baseline with larger backbone.
**17.9 · p.10** Furthermore, we observe an interesting and counterintuitive phenomenon.
**17.10 · p.10** That is, the method with ResNet34 is worse than that with ResNet18.

## Paragraph 18 · from 18.1

**18.1 · p.10** Our method is adaptable to scenarios involving missing modalities.
**18.2 · p.10** We comprehensively evaluate its performance under test-time missing modality conditions.
**18.3 · p.10** Specifically, test-time missing refers to cases where the modalities are complete during training but missing during the testing phase.
**18.4 · p.10** The experiments are conducted on CREMAD dataset with different missing rate [52].
**18.5 · p.10** Naive MML, ReconBoost [21], and MLA [52] are selected as baselines for comparison, where MLA introduces specifically designed algorithms to address the corresponding challenges in modality missing.
**18.6 · p.10** We report the results with missing rate 20% and 50% in Table 5.
**18.7 · p.10** We can find that as the modality missing rate increases, the performance of all methods declines.
