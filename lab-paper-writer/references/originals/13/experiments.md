# 13 · IGM · Experiments

[原稿 PDF](../papers/13-IGM.pdf) · [全部论文](../README.md)

Source pages　[p. 5](experiments-p5.webp) · [p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp)

图表　[p. 6　表 1、表 2、表 3、表 4](experiments-p6.webp) · [p. 7　图 3、图 4、图 5](experiments-p7.webp)

Paragraph → page　1 → 5 / 2 → 5 / 3 → 5 / 4 → 5 / 5 → 5 / 6 → 5 / 7 → 5,6 / 8 → 6 / 9 → 6 / 10 → 6 / 11 → 6,7 / 12 → 7 / 13 → 7 / 14 → 7 / 15 → 7

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.5** We adopt five datasets, i.e., CREMA-D [Cao et al., 2014], Kinetics-Sounds [Arandjelovic and Zisserman, 2017], Twitter2015 [Yu and Jiang, 2019], Sarcasm [Cai et al., 2019], and NVGesture [Molchanov et al., 2016], for evaluation.
**1.2 · p.5** CREMA-D consists of 7,442 clips from 91 actors.
**1.3 · p.5** The clips are divided into 6,698 samples for training and 744 samples for testing.
**1.4 · p.5** Kinetics-Sounds comprises 31 human action category labels.
**1.5 · p.5** It is divided into a training set with 15K samples, a validation set with 1.9K samples, and a testing set with 1.9K samples.
**1.6 · p.5** Twitter2015 contains 5,338 image-text pairs with 3,179 for training, 1,122 for validation, and 1,037 for testing.
**1.7 · p.5** Sarcasm consists of 24,635 image-text pairs.
**1.8 · p.5** We split this dataset as 19,816 for training, 2,410 for validation, and 2,409 for testing following the setting of the original paper.
**1.9 · p.5** NVGesture dataset contains 1,532 dynamic hand gestures.
**1.10 · p.5** This dataset is divided into 1,050 for training and 482 for testing.

## Paragraph 2 · from 2.1

**2.1 · p.5** We select various methods for comparison, including OGR-GB [Wang et al., 2020], OGM [Peng et al., 2022], DOMFN [Yang et al., 2022], MSES [Fujimori et al., 2019], PMR [Fan et al., 2023], AGM [Li et al., 2023], MSLR [Yao and Mihalcea, 2022], ReconBoost [Hua et al., 2024], sample-level modality valuation (SMV) [Wei et al., 2024], MMPareto [Wei and Hu, 2024], and MLA [Zhang et al., 2024].
**2.2 · p.5** Among these methods, OGR-GB, OGM, DOMFN, SMV, and MMPareto are early fusion methods.

## Paragraph 3 · from 3.1

**3.1 · p.5** We use accuracy (Acc.) and mean average precision (MAP) for CREMA-D and Kinetics-Sounds datasets following the setting of OGM [Yang et al., 2022].
**3.2 · p.5** For Twitter2015, Sarcasm, and NVGesture datasets, we use accuracy and macro-F1 as evaluation metrics following the setting of the paper [Cai et al., 2019].
**3.3 · p.5** The accuracy is used to measure the proportion of concordance between predictions and ground-truth labels.
**3.4 · p.5** The MAP can be calculated by taking the mean of average precision for each category.

## Paragraph 4 · from 4.1

**4.1 · p.5** Following the setting of OGM, we use ResNet18 [He et al., 2016] as the backbone to encode audio and video for CREMA-D and Kinetics-Sounds datasets.
**4.2 · p.5** For Twitter2015 and Sarcasm datasets, we adopt BERT [Devlin et al., 2019] as the text encoder and ResNet50 [He et al., 2016] as the image encoder following the setting of the paper [Yu and Jiang, 2019].
**4.3 · p.5** For NVGesture dataset, we follow the data preparation steps outlined in the paper [Wu et al., 2022a] and employ the I3D [Carreira and Zisserman, 2017] as unimodal branches.
**4.4 · p.5** For a fair comparison, all baselines adopt the same backbone for the experiment.

## Paragraph 4 · from 4.6

**4.6 · p.5** Here, “FC” and “ReLU” denote the full-connected layer and ReLU [He et al., 2016] layer, respectively, and “Dim” denotes the dimension of features extracted by the encoder.
**4.7 · p.5** For audio and video modalities, the dimension of the feature is 512.
**4.8 · p.5** For image-text modalities and NVGesture dataset, the dimension is 1024.
**4.9 · p.5** The gradient modification strategy is applied for the classification head for IGM.

## Paragraph 4 · from 4.15

**4.15 · p.5** During calculating cumulative variance, we set batch size as 12 for all datasets except NVGesture.
**4.16 · p.5** For NVGesture dataset, the batch size is set to 6 due to memory limitation.
**4.17 · p.5** For all hyper-parameters, we utilize a cross-validation strategy on a validation set to determine their value.

## Paragraph 5 · from 5.1

**5.1 · p.5** We conduct comprehensive experiments to verify the superiority of IGM.
**5.2 · p.5** We compare IGM with SOTA MML baselines on all datasets.
**5.3 · p.5** We report the results in Table 1, where the best and the second-best results are shown in bold and underlining, respectively.
**5.4 · p.5** We use Unimodal-1/2/3 to denote the results based on unimodal.
**5.5 · p.5** Unimodal-1/2 respectively denote the video/audio for CREMA-D and Kinetics-Sounds, and text/image for Twitter2015 and Sarcasm.
**5.6 · p.5** For NVGesture dataset, Unimodal-1/2/3 denotes the RGB/OF/Depth modality, respectively.
**5.7 · p.5** Furthermore, the results of “MLA*” are referred from the original paper of MLA.
**5.8 · p.5** And the results of “MLA” are reproduced by us based on the authors’ source code.
**5.9 · p.5** For IGM, we adopt the same weighting strategy as the MLA method for fair comparison.

## Paragraph 6 · from 6.4

**6.4 · p.5** IGM outperforms IGM w/o SAM in call cases, demonstrating that SAM-based optimization can further boost model performance.

## Paragraph 7 · from 7.1

**7.1 · p.5** To fully explore the effectiveness of IGM, we study the influence of different components, including the gradient modification strategy and SAM loss.

## Paragraph 7 · from 7.3

**7.3 · p.6** And “Audio”, “Video”, and “Multi” denote that the results based on audio, video, and multiple modalities, respectively.

## Paragraph 8 · from 8.1

**8.1 · p.6** We carry out an experiment on CREMA-D dataset to further analyze the necessity of interactive enhancement.
**8.2 · p.6** The algorithm of IGM designs an interactive learning strategy by using the gradient modification matrix of one modality to modify the gradient of another modality.
**8.3 · p.6** To verify the effectiveness of this strategy, we design a unidirectional gradient modification experiment for comparison.
**8.4 · p.6** Specifically, we only use the model of audio modality to modify the gradient of video modality, which is denoted as “w/o v-GM”.
**8.5 · p.6** The notation “w/o a-GM” is defined similarly.
**8.6 · p.6** We report the results in Table 3.
**8.7 · p.6** In Table 3, we report the accuracy after initialization in the column of “Initial”.
**8.8 · p.6** The other columns represent the accuracy calculated after completing the learning of a certain mode at different iterations.

## Paragraph 9 · from 9.3

**9.3 · p.6** Compared with the “w/o a-GM”, “w/o v-GM” can achieve better performance.

## Paragraph 10 · from 10.3

**10.3 · p.6** The results are shown in Figure 3.

## Paragraph 11 · from 11.2

**11.2 · p.7** We carry out this experiment on CREMA-D dataset, where the network architectures of audio and video modalities are the same, i.e., a ResNet18 as encoder and three full-connected layers as classification head.
**11.3 · p.7** We select parameters along the deep to shallow layers of the neural network.
**11.4 · p.7** And we define the scope of gradient modification as the proportion of the selected network parameters to the total parameters.
**11.5 · p.7** The results are shown in Table 4, where “0% (w/o GM)” is used as the baseline and means that we don’t perform gradient modification strategy during training.
**11.6 · p.7** We can see that the best performance is achieved when we choose 30% parameters for gradient modification.
**11.7 · p.7** In contrast, choosing all parameters for gradient modification does not achieve the best performance.
**11.8 · p.7** We argue that the essence of this phenomenon is that the shallow neural network focuses on the learning of visual feature patterns, and it is not suitable for too much perturbation, especially for heterogeneous data.

## Paragraph 12 · from 12.1

**12.1 · p.7** To illustrate the impact of SAM optimization, we utilize the DNN visualization method [Li et al., 2018] to plot 2D loss function of MLA and IGM on CREMA-D dataset.
**12.2 · p.7** The results of the loss landscape are shown in Figure 4.
**12.3 · p.7** We can find that the loss change of IGM is smaller than that of MLA.

## Paragraph 13 · from 13.2

**13.2 · p.7** We report the singular values of different layers for the IGM and the method which does not adopt SAM loss (denoted as “IGM w/o SAM”).
**13.3 · p.7** The average singular values for different layers on CREMA-D dataset are shown in Figure 5 (a).
**13.4 · p.7** From Figure 5 (a), we can find that the singular values of IGM are smaller than that of the IGM w/o SAM in most cases.

## Paragraph 14 · from 14.1

**14.1 · p.7** We further explore the robustness of the large vision-language pre-trained model on Twitter2015 dataset.
**14.2 · p.7** Following the setting of MLA [Zhang et al., 2024], we replace the backbones of image and text modalities as the corresponding encoders of CLIP [Radford et al., 2021].
**14.3 · p.7** We adopt the same three-layer network as the classification head for multimodal learning.
**14.4 · p.7** Then we fine-tune the model on Twitter2015 dataset.
**14.5 · p.7** We report accuracy results in Figure 5 (b), where “CLIP+MLA” and “CLIP+IGM” denote that during fine-tuning we apply MLA and IGM, respectively.

## Paragraph 15 · from 15.1

**15.1 · p.7** We compare the training overhead of IGM with competitive state-of-the-art baselines, including Baseline, AGM, PMR, MLA, and ReconBoost, through empirical experiments under the same setting on CREMA-D dataset.
**15.2 · p.7** The results are shown in Figure 5 (c), where the training times are reported in hours.
