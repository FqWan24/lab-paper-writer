# 01 · AMSS · Related Work

[原稿 PDF](../papers/01-AMSS.pdf) · [全部论文](../README.md)

## Paragraph 1

**1.1 · p.3** Multi-modal learning aims to fuse different modalities from diverse sources [31, 32, 33].
**1.2 · p.3** Existing multi-modal methods commonly employ model-agnostic approaches, which can be classified based on fusion stages [31, 34] into early fusion [15, 35, 36, 37], late fusion [38, 39, 40, 41], and hybrid fusion [14, 42].
**1.3 · p.3** In detail, early fusion methods fuse features after extraction through either simple or meticulously designed networks.
**1.4 · p.3** For example, concatenating features from different modalities to create a joint representation or applying affine transformations [35] to features for adaptive influence on the neural network’s output has been explored.
**1.5 · p.3** Additionally, late fusion, also termed prediction fusion, performs integration after each model makes predictions.
**1.6 · p.3** Many studies have explored sophisticated late fusion methods beyond basic operations like summation and mean operations.
**1.7 · p.3** For instance, [11] introduced an additional attention network for adaptive weight assignment to modality predictions, [17] employed an innovative Transformer-based late fusion architecture with bottlenecks as channels for inter-modal information interaction.
**1.8 · p.3** Meanwhile, Hybrid fusion [14] endeavored to amalgamate the advantages of both approaches within the architecture and enhance the late fusion framework by incorporating a multi-modal transfer module to increase the interaction among features.
**1.9 · p.3** However, the effectiveness of these approaches relies on the assumption that each modality makes a sufficient contribution throughout the joint training process.

## Paragraph 2

**2.1 · p.3** Recent studies [18, 19, 20, 26, 43, 44] have demonstrated that despite having access to more information in multi-modal learning, the performance improvement is often limited, and in some cases even worse than single-modal learning.
**2.2 · p.3** Therefore, imbalanced multi-modal learning aims to rebalance the fitting speeds of non-dominant and dominant modalities, ensuring that each modality is fully utilized during the model training process.
**2.3 · p.3** Based on this idea, [20] proposed a gradient blending technique that assigns different weights to branches based on the overfitting behavior of each modality, which aims to achieve optimal gradient blending.
**2.4 · p.3** [18, 26] utilized a dynamic gradient modulation strategy, which reduces the learning rate of the dominant modality.
**2.5 · p.3** [19] attempted to stimulate non-dominant modalities using prototype cross-entropy and employ prototypical entropy regularization to reduce dominant modality suppression.
**2.6 · p.3** However, they always directly control the entire parameters update of each modality with unified weight.
**2.7 · p.3** Furthermore, several attempts tried to employ extra networks to help multi-modal learning.
**2.8 · p.3** For example, [43] introduced additional uni-modal branches and distilled the features from these branches into the multi-modal network, [22] introduced a hierarchical interaction module based on inter-modal information gain for modal representation learning, which can stabilize the differences between modalities during the training process.
**2.9 · p.3** Nevertheless, the addition of extra modules introduces intricacies into the training procedure.

## Paragraph 3

**3.1 · p.3** Subnetwork optimization strategies have demonstrated their effectiveness in mitigating the challenge of overfitting in deep neural networks.
**3.2 · p.3** Current research in this domain can be categorized into two distinct approaches.
**3.3 · p.3** The first category involves network pruning strategies during the forward process, exemplified by techniques such as DropConnect [27], Gaussian Dropout [45], and Spatial Dropout [46].
**3.4 · p.3** These methodologies entailed the pruning of network nodes or connections, thereby reducing the scale of neural networks.
**3.5 · p.3** The second category of methods [28, 47, 48] entailed retaining the complete set of network parameters for learning during the forward pass, and then specific neuron gradients are strategically masked to prevent their updates during the back-propagation.
**3.6 · p.3** Nonetheless, it is worth noting that all subnetwork optimization techniques are devised with a focus on individual training models and are difficult to extend to the joint training of multi-modal models under scenarios characterized by data imbalance.
