# 20 · Vision–Language Retrieval · Experiments

[原稿 PDF](../papers/20-Vision-Language-Retrieval.pdf) · [全部论文](../README.md)

Source pages　[p. 5](experiments-p5.webp) · [p. 6](experiments-p6.webp) · [p. 7](experiments-p7.webp) · [p. 8](experiments-p8.webp) · [p. 9](experiments-p9.webp) · [p. 10](experiments-p10.webp) · [p. 11](experiments-p11.webp)

图表　[p. 6　表 III、表 IV](experiments-p6.webp) · [p. 7　表 V、图 4](experiments-p7.webp) · [p. 8　表 VI、图 5](experiments-p8.webp) · [p. 9　表 VII、图 6](experiments-p9.webp) · [p. 10　表 VIII、图 7](experiments-p10.webp)

Paragraph → page　1 → 5,6 / 2 → 6 / 3 → 6 / 4 → 6,7 / 5 → 7 / 6 → 7,8 / 7 → 8 / 8 → 9 / 9 → 9 / 10 → 9 / 11 → 9 / 12 → 9,10 / 13 → 10 / 14 → 10 / 15 → 11 / 16 → 11 / 17 → 11 / 18 → 11

Selected complete prose sentences only. Gaps in the original numbering mark omissions. Read each run independently. Equations and surrounding text require the source page.

## Paragraph 1 · from 1.1

**1.1 · p.5** To verify the effectiveness of our method, we conduct experiments on three datasets.
**1.2 · p.5** In detail, MS-COCO [43] contains 123,287 images, including 82,783 training images and 40,504 validation images, each labeled with 5 captions.
**1.3 · p.5** Following [44], we use the splits of 5,000 images for validation, 1,000/5,000 images for testing, and the rest for training.
**1.4 · p.5** FLICKR30K [45] consists of 31,000 images, and each image is associated with 5 captions.

## Paragraph 1 · from 1.6

**1.6 · p.6** Vizwiz [46] consists of 39,181 images originating from people who are blind that are each paired with 5 captions.

## Paragraph 2 · from 2.5

**2.5 · p.6** Imbalance multi-modal learning methods, i.e., CYCLIP [51] and UMT [52].
**2.6 · p.6** Note that CY-CLIP incorporates regularizers about single-modal and cross-modal structural information into the cross-modal contrastive item in the form of a multi-task loss, and UMT optimizes the cross-modal model by distilling the instance’ relations learned by the single-modal model.
**2.7 · p.6** Since the baselines utilize different backbones, we conducted an experiment that integrates our method with these baselines in a plug-and-play manner to ensure a fair comparison.

## Paragraph 3 · from 3.2

**3.2 · p.6** Detailed implementation of these three retrieval tasks is provided in Section I of the supplementary.
**3.3 · p.6** We evaluate performance using the recall at A (R@A) metric, which is commonly adopted in most cross-modal retrieval methods for both image-to-text (I2T) and text-to-image (T2I) retrieval tasks [8, 27, 31, 35].
**3.4 · p.6** During cross-modal retrieval, the corresponding captions of the given image or corresponding images of the given caption are expected, while in single-modal retrieval, what we need are relatively similar instances [53, 54, 55].
**3.5 · p.6** As a result, the R@A metric as a binary correlation that only examines whether the retrieval results are relevant is not suitable for single-modal and mixed retrieval (I2IT and T2IT).
**3.6 · p.6** Following [27, 56], a more comprehensive metric NDCG@A [56] is adopted instead to promote the items with higher relevance scores to appear in better ranking positions.

## Paragraph 4 · from 4.2

**4.2 · p.7** Without any loss of generality, we choose X-VLM without the bounding box module as the student model to validate the effectiveness of our method, and in subsequent experiments, we will extend this module to traditional cross-modal retrieval and visual-language pre-training models, to further demonstrate its generalization.
**4.3 · p.7** X-VLM consists of a vision encoder which is initialized using Swin Transformer/12 [38], a language encoder which is initialized using the first 6 layers of the BERTbase [20], and text-oriented cross-attention transformer are initialized using the last 6 layers of the BERTbase.
**4.4 · p.7** In total, our model has 214.4M parameters for training.
**4.5 · p.7** We also study the impact of using larger models such as CLIP for training, as discussed in Section V of the supplementary.

## Paragraph 4 · from 4.7

**4.7 · p.7** For text input, the maximum number of tokens is 30.
**4.8 · p.7** We use the AdamW [58] optimizer with a weight decay of 0.1.
**4.9 · p.7** The learning rate is warmed up to 0 from 3e−5 in the first epoch and decayed to 1e−5 following a cosine schedule.
**4.10 · p.7** The momentum parameter for updating the momentum model is 0.995.

## Paragraph 5 · from 5.1

**5.1 · p.7** I2T and T2I retrievals are considered to evaluate cross-modal retrieval performance.
**5.2 · p.7** Table III records the results on four public datasets.
**5.3 · p.7** To ensure experimental fairness, we exclusively utilized the given datasets for model training, rather than pre-training additional data as the large-scale models (i.e., ALBEF, X-VLM, CYCLIP, and BLIP) do.
**5.4 · p.7** So we retrained the ALBEF and other large models from scratch (marked with “*”), thus causing different results compared to the original paper.

## Paragraph 5 · from 5.6

**5.6 · p.7** Our X-VLM*+ outperforms the best cross-modal retrieval method, i.e., X-VLM, on I2T Recall@1 and T2I Recall@1 by 6.2/11.4/7.5/6.2 and 3.1/5.1/7.9/6.5 respectively, on four datasets.

## Paragraph 6 · from 6.1

**6.1 · p.7** Conducting two tasks, i.e., I2I and T2T, we aim to verify whether traditional vision-language models can preserve structural information of single modality after cross-modal representation learning.
**6.2 · p.7** Table IV exhibits the single-modal retrieval performance between traditional models and vision-language pre-training models.

## Paragraph 6 · from 6.7

**6.7 · p.8** Although several cross-modal retrieval methods can improve the I2I retrieval, e.g., ALBEF* increases the NDCG@10 compared with Swin Transformer (1.7/2.8 on MS-COCO (1K)/MS-COCO (5K)), almost all methods exhibit varying degrees of performance decline in T2T retrieval, with the improvement in the weak modality’s performance being less pronounced than the decline in the strong modality’s performance.

## Paragraph 7 · from 7.1

**7.1 · p.8** It further simulates the real task that retrieves all modal instances with single-modal query (i.e., image or text).

## Paragraph 7 · from 7.3

**7.3 · p.8** As the position of the expected instances A increases, the performance of several models degrades.

## Paragraph 7 · from 7.5

**7.5 · p.8** Our X-VLM*+ outperforms nearly all comparison methods on four datasets, which validates that our method can effectively learn cross-modal consistent and structure-preserving representations simultaneously.

## Paragraph 8 · from 8.1

**8.1 · p.9** Furthermore, we conduct ablation studies to validate the effectiveness of each module: cross-modal matching (litc and litm), representation-level distillation losses (liic and lttc) and the structure-aware distillation module (lsa).
**8.2 · p.9** Due to the large size of the MS-COCO dataset, we focus on the smaller FLICKR30K and Vizwiz datasets in subsequent experiments.

## Paragraph 11 · from 11.2

**11.2 · p.9** Fig. 5 (b) and (e) record the results.

## Paragraph 13 · from 13.1

**13.1 · p.10** To explore the effectiveness of graph-matching criteria, we conducted more experiments.
**13.2 · p.10** To be specific, we replace the MAE distance with other distance measurements, i.e., the Mean Squared Error (MSE), Kullback-Leibler divergence (KL), and Wasserstein distance (WD).
**13.3 · p.10** The results in Table VI reveal that our graph-matching criteria, independent of specific distance metrics, demonstrate excellent flexibility, as observed in the MAE, MSE, and WD outcomes.

## Paragraph 14 · from 14.1

**14.1 · p.10** To assess the generalization ability of our multi-granularity distillation strategy, we extended experiments to include the retrieval methods SCAN and VSRN based on dual encoders, along with the transformer-based retrieval method ALBEF.
**14.2 · p.10** These experiments were conducted on the FLICKR30K and Vizwiz datasets.
**14.3 · p.10** SCAN adopts a local representation matching approach, while VSRN introduces a global semantic reasoning module alongside attention to region relationships.
**14.4 · p.10** As dual encoder methods do not learn modal fusion representations, we introduced the structure-aware distillation module for each single modality, aiming to enhance instance-level modality matching by leveraging the representation structure information from the single-modal teacher model.

## Paragraph 15 · from 15.1

**15.1 · p.11** To explore the effectiveness of our proposed coordinate optimization strategy for large-scale multi-modal models, we apply our method to the fine-tuning process (marked with “+”).
**15.2 · p.11** Table VII takes X-VLM as an example on the FLICKR30K dataset.

## Paragraph 16 · from 16.1

**16.1 · p.11** To analyze the retrieval visualizations, we randomly sample cross-modal and mixed retrieval cases from the FLICKR30K dataset to validate the effectiveness of our proposed method.
**16.2 · p.11** The visualization examples are exhibited in Fig. 6 and Fig. 7, in which green ticks/boxes/values represent exactly aligned instances, red forks/boxes/values denote unaligned instances, the mixed retrieval instances are with ROUGE-L value (the larger the better).

## Paragraph 17 · from 17.1

**17.1 · p.11** Fig. 6 shows the qualitative results of cross-modal retrieval using our method and VSRN.
**17.2 · p.11** First, most of the retrieved cross-modal instances using our method are correct (shown as green ticks) on both the I2T and T2I retrieval.
**17.3 · p.11** Some outputs are mismatched (shown as red forks), but reasonable, for example, (a) 5 contains similar semantic meanings to the image.
**17.4 · p.11** On the other hand, our method outperforms the VSRN on both the I2T and T2I retrieval considering the same query.

## Paragraph 18 · from 18.1

**18.1 · p.11** Fig. 7 shows the qualitative results of mixed retrieval using our method compared with the SCAN.
**18.2 · p.11** We find that our method can not only find accurate cross-modal instances but also find semantically similar intra-modal instances.
**18.3 · p.11** For example, in the image query case (a), our method can retrieve similar images and exactly aligned cross-modal instances, while SCAN only retrieves images with lower similarities (i.e., lower ROUGE-L values), and several unaligned sentences.
**18.4 · p.11** This phenomenon further validates the effectiveness of our proposed method in mixed retrieval.
**18.5 · p.11** Moreover, we can intuitively find the differences between consistent representations learned by different cross-modal approaches in (d).
