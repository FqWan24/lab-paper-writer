# 01 · AMSS · Experiments

[原稿 PDF](../papers/01-AMSS.pdf) · [全部论文](../README.md)

Source pages　[p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp) · [p. 8](experiments-p8.webp) · [p. 9](experiments-p9.webp) · [p. 10](experiments-p10.webp) · [p. 11](experiments-p11.webp) · [p. 12](experiments-p12.webp)

图表　[p. 7　表 2](experiments-p7.webp) · [p. 8　表 3](experiments-p8.webp) · [p. 9　表 4、表 5](experiments-p9.webp) · [p. 10　表 6、表 7、图 3、图 4](experiments-p10.webp) · [p. 11　图 5](experiments-p11.webp) · [p. 12　表 8](experiments-p12.webp)

Paragraph → page　1 → 6 / 2 → 6 / 3 → 6,7 / 4 → 7 / 5 → 7 / 6 → 7,8 / 7 → 8 / 8 → 8 / 9 → 8,9 / 10 → 9 / 11 → 9,10 / 12 → 10 / 13 → 10,11 / 14 → 11 / 15 → 11,12

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.6** Following the prior research considering multi-modal imbalance [18, 19], we adopt the Kinetics-Sound [29] and CREAM-D [60] datasets for validation, which includes audio and video modalities.
**1.2 · p.6** To further validate the effectiveness of the proposed method, our research is extended in two dimensions.
**1.3 · p.6** Firstly, the analysis is expanded to encompass the text-image modality, incorporating the Sarcasm Detection [61] and Twitter-15 [62] datasets.

## Paragraph 2 · from 2.1

**2.1 · p.6** Kinetics-Sound is used for video action recognition.
**2.2 · p.6** It comprises 31 human action categories.
**2.3 · p.6** The dataset contains a total of 19,000 10-second video clips (15k training set, 1.9k validation set, 1.9k test set).
**2.4 · p.6** CREMA-D is designed for speech emotion recognition.
**2.5 · p.6** It consists of 7,442 original clips.
**2.6 · p.6** These clips are divided into 6,698 samples for the training set and 744 samples for the test set.
**2.7 · p.6** CREMA-D can be categorized into six emotions.
**2.8 · p.6** Sarcasm-Detection is designed for the task of sarcasm detection.
**2.9 · p.6** It consists of 24,635 text-image pairs (19,816 training set, 2,410 validation set, 2,409 test set).
**2.10 · p.6** The dataset is categorized into two classes.
**2.11 · p.6** Twitter-15 is used for emotion recognition tasks, consisting of three classes.
**2.12 · p.6** The data is collected from Twitter data [64], which comprises 5338 text-image pairs (3,179 training set, 1,122 validation sets, and 1,037 test set).
**2.13 · p.6** NVGesture is collected using multiple sensors to investigate human-computer interfaces.
**2.14 · p.6** It encompasses 1532 dynamic hand gestures (1,050 training set and 482 test set).
**2.15 · p.6** We randomly sample 20% of training examples as the validation set, following [22], and use RGB, depth, and optical flow modalities in our setting.

## Paragraph 3 · from 3.2

**3.2 · p.7** In detail, modal rebalancing fusion methods include ORG-GB [20], MSES [65], OGM-GE [18], Greedy [22], DOMFN [66], MSLR [25], PMR [19], AGM [26].
**3.3 · p.7** The traditional fusion methods encompass feature concatenation fusion, affine transformation fusion [35], channel-wise fusion [14], multi-layers lstm fusion [36], prediction summation fusion, prediction weight fusion [11] and ETMC [49].
**3.4 · p.7** For convenience in the description, we abbreviate these methods as Concat, Affine, Channel, ML-LSTM, Sum, and Weight.
**3.5 · p.7** Concat involves concatenating multiple modal features to obtain high-dimensional features, which are then used for downstream tasks.
**3.6 · p.7** Affine applies a feature-wise affine transformation to intermediate neural network features.
**3.7 · p.7** Channel recalibrates channel features of different CNN streams through the squeeze and multi-modal excitation steps.
**3.8 · p.7** ML-LSTM method employs the LSTM structure to fully integrate various modalities.
**3.9 · p.7** Sum predicts by calculating the probability mean of various modal prediction results.
**3.10 · p.7** Weight assigns a weight to each individual modal branch using an attention mechanism.

## Paragraph 4 · from 4.1

**4.1 · p.7** We use accuracy (Acc) and mean Average Precision (mAP) for audio-video datasets following [18].
**4.2 · p.7** For the text-image dataset and NVGesture dataset, we utilize the Acc and Macro F1-score (Mac-F1) following [61, 62].
**4.3 · p.7** The Acc measures the proportion of concordance between predicted outcomes and true labels.

## Paragraph 5 · from 5.1

**5.1 · p.7** In all our experiments, we use raw data as input.
**5.2 · p.7** Following [18, 19], for the Kinetics-Sound and CREMA-D datasets, we use ResNet18 [59] as the backbone for both modalities.
**5.3 · p.7** In detail, for the video modality, we extract 10 frames from video clips and uniformly sample 3 frames as the input.
**5.4 · p.7** The input channels are changed from 3 to 1, as demonstrated in [67].

## Paragraph 5 · from 5.6

**5.6 · p.7** For the backbone of the text-image datasets, we employ ResNet50 and BERT [7] for the image and text modality, respectively.

## Paragraph 5 · from 5.8

**5.8 · p.7** We use stochastic gradient descent (SGD) as the optimizer for the audio-video and NVGesture datasets, with a momentum of 0.9 and weight decay of 1e-4.
**5.9 · p.7** The initial learning rate is set to 1e-2, and when the loss is saturated, it is multiplied by 0.1.
**5.10 · p.7** For the text-image dataset, following [61, 62], we use Adam as the optimizer, with an initial learning rate of 1e-5.

## Paragraph 5 · from 5.12

**5.12 · p.7** Besides, For the NVGesture dataset, we follow the data preparation steps outlined in [22] and employ the I3D [69] as uni-modal branches.
**5.13 · p.7** We train all models on a single RTX 4090 GPU.
**5.14 · p.7** The selection scope of subnetworks S(k) varies depending on different fusion methods, as the parameters corresponding to each modality, i.e. w(k), vary under different fusion methods.
**5.15 · p.7** Therefore, below, we provide details of the parameter composition for each modality w(k), under different fusion strategies.

## Paragraph 6 · from 6.1

**6.1 · p.7** To substantiate the advantages of AMSS and AMSS+, we conduct a comprehensive comparison, considering both modal rebalancing methods and traditional fusion approaches.

## Paragraph 6 · from 6.3

**6.3 · p.8** Additionally, to ensure experimental fairness, we evaluate AMSS, AMSS+, and all comparative methods using the same backbone, and use Concat for all multi-modal rebalance fusion methods to ensure a unified fusion strategy.
**6.4 · p.8** We employ experiments on NVGesture from scratch (scratch) and with pre-training (pretrain).

## Paragraph 7 · from 7.1

**7.1 · p.8** The results for both audio-video datasets and text-image datasets are presented in Table 2, while results of the NVGesture dataset are depicted in Table 3.
**7.2 · p.8** From the results, we draw the following observations: (1) On both the Twitter-15 and NVGesture datasets, we observe the phenomenon where the best uni-modal performance surpasses that of multi-modal joint learning.
**7.3 · p.8** Besides, on other datasets, fusion methods without rebalancing exhibit limited improvement compared to the best uni-modal performance, especially on the CREMA-D and Sarcasm-Detection datasets.

## Paragraph 7 · from 7.8

**7.8 · p.8** We observe a significant improvement in the performance of AMSS+ on Kinetics-Sound/CREMA-D.

## Paragraph 7 · from 7.11

**7.11 · p.8** In the evaluation of the NVGesture dataset, AMSS+ consistently achieves the best performance compared to other methods designed for multiple modalities.
**7.12 · p.8** It is worth noting that, unlike other methods, the effectiveness of the AMSS+ in training from scratch is even better than pre-training.

## Paragraph 7 · from 7.15

**7.15 · p.8** This improvement indicates that AMSS+ leads to more accurate parameter estimation and superior performance.

## Paragraph 8 · from 8.1

**8.1 · p.8** Currently, numerous works in multi-modal learning are built upon a unified multi-modal transformer architecture.
**8.2 · p.8** To assess the effectiveness of the AMSS/AMSS+ method within this framework, we investigate alternative backbone networks.
**8.3 · p.8** While handling audio-video datasets, in addition to utilizing CNN as the backbone, we introduce a fusion architecture based on Transformer, namely MBT [17].
**8.4 · p.8** This methodology comprises cross-modal interaction layers utilizing bottlenecks to integrate information between modalities.
**8.5 · p.8** We employ two training approaches: training from scratch (scratch) and pre-training using ImageNet/Audioset for the ViT/AST models (pretrain) in MBT.

## Paragraph 8 · from 8.8

**8.8 · p.8** In complex cross-modal interaction scenarios, certain modality imbalance methods prove ineffective.

## Paragraph 9 · from 9.1

**9.1 · p.8** In the aforementioned context, we noted that traditional fusion methods are affected by the challenge of modality imbalance compared to multi-modal rebalancing strategies.
**9.2 · p.8** The problem of modality imbalance constrains the performance of these methods.
**9.3 · p.8** Therefore, we investigate the efficacy of integrating AMSS/AMSS+ with various fusion techniques to tackle the challenge of modality imbalance under different fusion strategies.
**9.4 · p.8** The AMSS/AMSS+ strategy is applied to five fusion methods: Affine, Channel, ML-LSTM, Sum, and Weight, all of which have been introduced previously.
**9.5 · p.8** It is noteworthy that Sum and Weight are prediction-level fusion methods, Channel is hybrid fusion method, while the others operate at the feature level.
**9.6 · p.8** Fusion strategies at different levels correspond to different methods for the selection scope of subnetworks for each modal parameter.
**9.7 · p.8** The relevant content is introduced in implementation details.

## Paragraph 10 · from 10.1

**10.1 · p.9** In this section, our objective is to delve into the significance of multi-modal subnetworks derived from non-uniform adaptive sampling techniques.
**10.2 · p.9** To achieve this, we employ the uniform sampling mechanism (Random) to conduct ablation studies for AMSS+.
**10.3 · p.9** In the Random method, similar to that in preliminary experiments, each mask unit is sampled with an identical probability.

## Paragraph 10 · from 10.5

**10.5 · p.9** As shown in Table 6, the Random method selects a multi-modal subnetwork that exhibits superior performance compared to the Baseline, highlighting the effectiveness of updating each modality with distinct update ratios depending on AMSS+.
**10.6 · p.9** Across both biased and unbiased estimation scenarios, the utilization of non-uniform adaptive sampling showcases significant superiority over uniform sampling in performance metrics.

## Paragraph 11 · from 11.1

**11.1 · p.9** Our theoretical analysis is grounded in the SGD optimizer.
**11.2 · p.9** To further substantiate the adaptability of our approach when integrated with a variety of optimizers, AdaGrad [70] and Adam [71] optimizers are also employed in our experimental validation.
**11.3 · p.9** These optimizers are applied to two distinct types of datasets to ensure a comprehensive evaluation of our approach’s performance.
**11.4 · p.9** Subsequently, we integrate the AMSS or AMSS+ strategy and assess its performance across different optimizers.

## Paragraph 11 · from 11.7

**11.7 · p.10** Significantly, our method consistently showcases exceptional adaptability, consistently surpassing baseline results and achieving substantial performance improvements.
**11.8 · p.10** Furthermore, compared to other optimizers, the improvement in the effectiveness of our method is more pronounced under the SGD optimizer.
**11.9 · p.10** This is attributed to the adaptive adjustment of learning parameters inherent to the optimizer itself.

## Paragraph 12 · from 12.3

**12.3 · p.10** Table 7 illustrates the impact of each module on our method.
**12.4 · p.10** We present four model variants for examination: Baselines; Model with classifier masks/masks+, excluding backbone masks/masks+; Model with backbone masks/masks+, excluding classifier masks/masks+; The proposed AMSS/AMSS+.
**12.5 · p.10** In our analysis, each module integrated into our method consistently demonstrates a contribution to the overall performance enhancement of the model.

## Paragraph 13 · from 13.1

**13.1 · p.10** In our research, we scrutinize the impact of diverse parameter update strategies on model training, concentrating on a comparative study of four distinct methods employed for multi-modal joint learning in the Kinetics-Sound dataset.
**13.2 · p.10** Figure 4 demonstrates that the implementation of Mask Subnetwork (AMSS, AMSS+) strategies appears to moderate the pace at which the model learns, in contrast to the baseline model.
**13.3 · p.10** From the theoretical perspective, subnetwork optimization strategies are expected to moderately slow the model’s rate of convergence, a trend that is consistent with the trajectory of training loss depicted in Figure 4.
**13.4 · p.10** It is noteworthy that despite this deceleration, such strategies maintain robust performance levels and demonstrate superior generalization abilities.

## Paragraph 13 · from 13.6

**13.6 · p.11** Additionally, the AMSS+ strategy, which provides an unbiased approach to subnetwork optimization, surpasses its biased counterpart, showing improved convergence rates and overall performance.

## Paragraph 14 · from 14.1

**14.1 · p.11** The issue of modality imbalance highlights a challenge in the process of multi-modal learning, where the dominance of one modality inhibits the exploration of distinctive features in other modalities.
**14.2 · p.11** To further scrutinize the impact of our approach on model optimization, we initially define the degree of modality imbalance, denoted as u(1) u(2) , utilizing the modal significance derived from Equation 3.
**14.3 · p.11** We use ua uv and ut ui to represent the imbalance degree of the audio-video and text-image modalities, respectively.
**14.4 · p.11** Subsequently, we analyze the performance of the multi-modal model both before and after the application of the AMSS+ strategy, along with an examination of the performance of uni-modal branches within the multi-modal model.
**14.5 · p.11** The observations and conclusions from the imbalance analysis are presented in Figure 5.

## Paragraph 14 · from 14.8

**14.8 · p.11** As depicted in the curve of imbalance degree variations, our method effectively alleviates the modality imbalance to varying degrees across the two datasets.
