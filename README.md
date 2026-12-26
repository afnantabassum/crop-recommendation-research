# Crop Recommendation Research

A reproducible comparison of Random Forest and Decision Tree classifiers on soil and environmental measurements. This is a separate research assignment inspired by the [original academic group project](https://github.com/afnantabassum/soil-quality-crop-recommendation), not a replacement for its application.

## Run the experiment

1. Install Python with pandas, scikit-learn and Jupyter.
2. Download the [original project's dataset](https://github.com/PAIshanMadusha/crop-recommendation-model/blob/main/dataset/Crop_recommendation.csv) into `dataset/Crop_recommendation.csv`.
3. Open `experiment.ipynb` and run all cells. Saved outputs are included.

The dataset is not tracked in the Git history; verify redistribution permissions before publishing it separately. The notebook also attempts to read the cited CSV URL if no local copy exists.

See `literature_review.md` for sources and `methodology.md` for research design.

## Research paper and presentation

- [Research paper](paper.md)
- [Executed experiment notebook](experiment.ipynb)
- [Presentation (Canva PDF, 6 slides)](presentation.pdf)
- [Literature review](literature_review.md)
- [Methodology](methodology.md)
- [Figure-generation script](generate_figures.py)
- [Reference library (RIS, importable into Zotero)](references.ris)

### Result summary

| Model | Test accuracy | Macro F1 |
|---|---:|---:|
| Decision Tree | 98.41% | 0.9841 |
| Random Forest | 99.55% | 0.9955 |

The benchmark results do not establish real-world crop suitability. The figures can be regenerated using Python and Matplotlib with `python generate_figures.py`.
