# Methodology

## Research question

On the existing 2,200-row crop recommendation benchmark, does Random Forest achieve higher macro F1 and accuracy than a single Decision Tree when both use the same soil and environmental features and stratified data split?

## Dataset

The [original project](https://github.com/afnantabassum/soil-quality-crop-recommendation) identifies [this CSV](https://github.com/PAIshanMadusha/crop-recommendation-model/blob/main/dataset/Crop_recommendation.csv) as its dataset. The retrieved CSV has 2,200 rows, seven numerical predictors and 22 crop labels (100 records per label). The source file has no missing values or exact duplicate rows.

| Column | Description |
|---|---|
| N | Nitrogen measurement |
| P | Phosphorus measurement |
| K | Potassium measurement |
| temperature | Temperature |
| humidity | Relative humidity |
| ph | Soil pH |
| rainfall | Rainfall |
| label | Target: crop category |

The file does not independently establish measurement units, collection dates, sampling geography or field outcomes. It represents a balanced benchmark, not necessarily the crop distribution in Bangladesh or real-world production. It omits economic, seasonal and field-level factors, and recommendations cannot establish crop yield or suitability in practice.

## Cleaning plan

Check expected columns, convert features to numeric, normalize label whitespace and case, inspect missing values and exact duplicates, and remove incomplete/duplicate records. Reject nonfinite measurements and obviously invalid values (negative nutrients or rainfall, humidity outside 0–100, pH outside 0–14). Inspect resulting class counts; do not remove valid extremes solely because they are unusual.

## Feature engineering plan

Use the seven original numerical predictors, plus two deterministic features: total nutrient measurement (N + P + K) and absolute distance of pH from neutral (|ph − 7|). The nutrient total is a numerical summary, not a validated agronomic index; it assumes comparable reported measurement scales and is exploratory. Use string crop labels as the target. No scaling is required for these threshold-based trees. Do not use the target to construct predictors.

## Models

- Decision Tree classifier (Gini criterion and fixed random seed): a simple baseline capable of learning nonlinear rules.
- Random Forest classifier (100 trees and fixed random seed): an ensemble of randomized trees that can improve robustness over a single tree.

Use an identical stratified 80/20 split (random_state=42) for both models. Fit only on the training set. Use five-fold stratified cross-validation on training data as an additional stability check, then evaluate both fixed models on the untouched test set. Do not select parameters using test data.

## Evaluation

- Accuracy: fraction of correctly predicted crops.
- Macro precision: average per-crop precision, giving each class equal weight.
- Macro recall: average per-crop recall, giving each class equal weight.
- Macro F1: average per-crop harmonic mean of precision and recall; primary metric because it reflects errors in both directions across classes.
- Five-fold training cross-validation macro F1 (mean and standard deviation): checks stability across splits.
- Confusion summary: inspect the incorrect predictions by true and predicted crop labels.

Compare models with these same metrics; report results honestly, even if models tie. A single dataset and split cannot establish generalization to new regions.
