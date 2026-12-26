# Literature Review

**Topic:** Comparative analysis of machine learning models for crop recommendation using soil and environmental data.

## 1. Data-driven crop recommendation from soil and climate parameters: a comparative machine-learning study
T. Rajendran, International Journal of Agriculture and Animal Production. [DOI](https://doi.org/10.55529/ijaap.52.71.80).

This study compares seven classifiers on a publicly available dataset containing 2,200 observations, 22 crop categories and seven agricultural measurements. Its results suggest that ensemble and probabilistic approaches can predict crop labels effectively, motivating a controlled comparison between Random Forest and Decision Tree.

## 2. Incorporating soil information with machine learning for crop recommendation to improve agricultural output
Scientific Reports (2025). [Article](https://www.nature.com/articles/s41598-025-88676-z).

The study compares several machine learning classifiers for recommending one of 22 crops and proposes a combination of Random Forest and XGBoost. Its use of cross-validation and comparison with individual classifiers highlights the importance of evaluating a proposed model against simpler alternatives.

## 3. Random Forests
Leo Breiman (2001), Machine Learning, 45, 5–32. [Paper](https://bit.csc.lsu.edu/~jianhua/random_forest.pdf).

Breiman introduces a classifier that combines many decision trees built using randomization. Combining trees can reduce the instability of an individual tree, which provides a theoretical reason to test Random Forest against a single Decision Tree.

## 4. Decision Trees
Scikit-learn user guide. [Documentation](https://scikit-learn.org/stable/modules/tree.html).

The guide describes classification trees that divide the feature space into regions using decision rules and predict classes within those regions. A single tree offers a simple, interpretable baseline; comparing it with a forest helps determine whether an ensemble improves performance on this dataset.

## Research gap and direction

These sources support the use of soil and climate variables for crop classification, but high scores on a benchmark do not establish field-level suitability. This experiment compares two models on an identical held-out test set, examines macro-averaged performance and treats results as benchmark evidence rather than an agronomic guarantee.
