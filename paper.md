# Comparative Analysis of Decision Tree and Random Forest for Crop Recommendation Using Soil and Environmental Parameters

**Research assignment — Afnan Tabassum**

## Abstract

This study compared Decision Tree and Random Forest classifiers for crop recommendation using a public benchmark of 2,200 observations covering 22 crop categories. Seven soil and environmental measurements were retained, and two exploratory features were derived: total reported nutrient measurement and absolute pH distance from neutral. A stratified 80:20 train–test split was applied, and five-fold stratified cross-validation was conducted on training data. Models were evaluated using accuracy, macro precision, macro recall and macro F1. On 440 held-out observations, Random Forest correctly classified 438 (99.55%), compared with 433 (98.41%) for Decision Tree. Macro F1 was approximately 0.9955 and 0.9841, respectively. The results indicate that Random Forest performed better on this benchmark and split, but they do not demonstrate field-level suitability or generalization to Bangladesh. Independent regional validation and feature-ablation experiments are recommended.

**Keywords:** Crop recommendation, machine learning, Random Forest, Decision Tree, soil nutrients, classification.

## 1. Introduction

Selecting crops appropriate for soil and climatic conditions is important for agricultural decision-making. Measurements such as soil nutrients, pH, temperature, humidity and rainfall offer information that can be used to predict crop categories. Machine learning provides a way to learn patterns in such measurements and compare possible predictions, although an accurate predicted label is not proof of actual agricultural yield.

Rajendran (2025) compared seven classifiers using a dataset of 2,200 records and 22 crops, reporting strong performance from ensemble and probabilistic models. Afzal et al. (2025) investigated multiple classifiers for crop recommendation and proposed an ensemble approach combining Random Forest and extreme gradient boosting. These studies show why comparing classifiers on common data and evaluation criteria is useful. Breiman (2001) described how randomized trees can be combined into a forest, providing a theoretical motivation for comparing a single tree with an ensemble.

**Research question:** On the existing 2,200-record crop recommendation benchmark, does Random Forest achieve higher macro F1 and accuracy than a single Decision Tree using identical features and a stratified data split?

The study extends the earlier academic crop recommendation project by comparing two models under a common experimental design rather than reporting the performance of one classifier alone.

## 2. Methodology

### 2.1 Dataset

The dataset was retrieved from the CSV source linked by the [original project](https://github.com/afnantabassum/soil-quality-crop-recommendation): [Crop_recommendation.csv](https://github.com/PAIshanMadusha/crop-recommendation-model/blob/main/dataset/Crop_recommendation.csv). The dataset contains 2,200 observations divided equally among 22 crop labels (100 observations each). There are seven original numerical predictors: N (nitrogen), P (phosphorus), K (potassium), temperature, humidity, pH and rainfall. The target is the crop label. The CSV does not independently document precise measurement units, collection dates, field outcomes or geographic sampling.

### 2.2 Cleaning and feature engineering

The notebook confirmed the expected columns, converted measurements to numerical values, standardized label whitespace and case, checked for missing values and duplicates, and excluded nonfinite or obviously invalid measurements. No rows were removed. All seven original predictors were retained. Two additional deterministic features were calculated: total nutrient measurement (N + P + K) and pH distance from neutral (|pH − 7|). The nutrient total is an exploratory numerical summary, not a validated agronomic index. There was no scaling because the models use threshold-based splits, and crop labels were not used to construct features.

### 2.3 Model training and evaluation

A stratified random split (random state 42) assigned 1,760 samples to training and 440 to testing, retaining 20 test observations per crop. Decision Tree (Gini criterion, random state 42) provided a simple baseline. Random Forest used 100 trees and the same random seed. Each model used an identical training set with five-fold stratified cross-validation on training data, then the fitted models were evaluated on the unseen test set. Macro F1 was the primary metric because it combines class-level precision and recall while giving each crop equal weight. Accuracy, macro precision, macro recall and the number of errors were reported as additional metrics. The test set was not used for model tuning. All results originate from the executed [experiment notebook](experiment.ipynb).

## 3. Results

Table 1 summarizes held-out performance. Scores are rounded to four decimal places, except accuracy displayed as a percentage.

| Model | Accuracy | Macro precision | Macro recall | Macro F1 | Correct / 440 |
|---|---:|---:|---:|---:|---:|
| Decision Tree | 98.41% | 0.9846 | 0.9841 | 0.9841 | 433 |
| Random Forest | 99.55% | 0.9957 | 0.9955 | 0.9955 | 438 |

![Figure 1. Model performance by classifier with labeled accuracy, macro precision, recall and F1.](figures/model_performance.png)

*Figure 1. Held-out test performance (440 observations). Source: Assignment 2 experiment notebook. All metrics use a 0–100% scale.*

![Figure 2. Decision Tree made seven errors; Random Forest made two errors.](figures/test_errors.png)

*Figure 2. Count of incorrect test predictions by classifier (out of 440). Source: Assignment 2 experiment notebook.*

Random Forest reduced incorrect predictions from seven to two on the same test set, improving accuracy by approximately 1.14 percentage points. Five-fold cross-validation on training data also favored Random Forest: mean macro F1 was 0.9932 (SD 0.0039) compared with Decision Tree's 0.9847 (SD 0.0072). Both models confused blackgram with maize and rice with jute in individual test samples. The Decision Tree produced additional errors, including confusion between lentil and mothbeans.

## 4. Discussion

The results answer the research question in favor of Random Forest for this dataset and experimental setup. The ensemble achieved higher accuracy and macro F1; its smaller cross-validation standard deviation also indicates more stable performance across these particular folds. A plausible explanation is that averaging randomized trees reduces the sensitivity of individual split decisions, consistent with Breiman's (2001) description of Random Forests. The observed gap is only five additional correct predictions, however, and no statistical significance test was conducted. Therefore, it would be inappropriate to claim that Random Forest is universally superior.

The results share the general pattern of prior studies that found tree ensembles useful for crop prediction (Rajendran, 2025; Afzal et al., 2025), but differences in data splits, features and models prevent direct comparison of reported accuracy. The benchmark is balanced by design and contains no independent evidence of crop yield, economic outcomes, geographic distribution or seasonal variation. A random split can also overestimate generalization if records share preparation or sampling processes. Finally, the benefit of the two engineered features was not isolated with an ablation study, so no specific improvement can be attributed to them. Future work should evaluate independent, regionally representative field data, compare original versus engineered features, and tune models on training cross-validation only.

## 5. Conclusion

This research compared two classification models for crop recommendation based on a balanced public benchmark of soil and environmental measurements. Random Forest achieved 99.55% test accuracy and a macro F1 of 0.9955, while Decision Tree achieved 98.41% and 0.9841, respectively. Random Forest also performed better on the training cross-validation folds, suggesting that it is the stronger benchmark model in this experiment. These results should be interpreted as crop-label prediction performance, not a guarantee of yield or a practical recommendation for farmers. Further validation using independent regional field data is needed before agricultural deployment.

## References

Afzal, H., Amjad, M., Raza, A., Munir, K., Villar, S. G., Lopez, L. A. D., & Ashraf, I. (2025). Incorporating soil information with machine learning for crop recommendation to improve agricultural output. *Scientific Reports, 15*, Article 8560. https://doi.org/10.1038/s41598-025-88676-z

Breiman, L. (2001). Random forests. *Machine Learning, 45*, 5–32. https://doi.org/10.1023/A:1010933404324

Rajendran, T. (2025). Data-driven crop recommendation from soil and climate parameters: A comparative machine-learning study. *International Journal of Agriculture and Animal Production, 5*(2), 71–80. https://doi.org/10.55529/ijaap.52.71.80
