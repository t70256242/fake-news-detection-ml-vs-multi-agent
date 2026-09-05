# Fake News Detection Using NLP, Machine Learning and a Multi-Agent Architecture

A fake news detection system combining NLP preprocessing, traditional machine learning, and a multi-agent architecture. The project evaluates whether a multi-agent approach provides measurable benefits over a strong conventional machine-learning baseline.

## Project Overview

This project investigates automated fake news classification using:

* Natural Language Processing (NLP)
* Text preprocessing
* TF-IDF and Bag-of-Words feature representations
* Four machine-learning classifiers
* A multi-agent architecture for prediction and analysis
* Comparative evaluation and reproducible experimental artefacts

The project uses the Kaggle ISOT Fake News dataset mirror and evaluates both conventional and multi-agent approaches using the same test set.

## Dataset

**Dataset:** Kaggle ISOT Fake News dataset mirror

* Records: 44,898
* Training samples: 35,918
* Test samples: 8,980
* Missing values: 0
* Duplicate rows: 6,251

The dataset was selected following a comparison with the LIAR dataset.

## Machine-Learning Experiments

Two feature representations were evaluated:

* TF-IDF
* Bag-of-Words

Four classifiers were tested:

* Random Forest
* Linear SVM
* Logistic Regression
* Naive Bayes

This produced eight single-model experiments.

### Best Conventional Model

**TF-IDF + Random Forest**

| Metric      |     Result |
| ----------- | ---------: |
| Accuracy    |   0.997884 |
| Precision   |   0.997884 |
| Recall      |   0.997884 |
| F1-score    |   0.997884 |
| Test errors | 19 / 8,980 |

## Multi-Agent Architecture

The multi-agent system consists of:

1. **Linguistic Agent** — analyses linguistic characteristics of the text.
2. **Statistical Agent** — provides statistical analysis.
3. **ML Agent** — reuses the trained TF-IDF + Random Forest model.
4. **Evidence Agent** — contributes evidence-oriented analysis.
5. **Adjudicator** — combines the available agent outputs into the final decision.

The architecture was evaluated against the conventional baseline using the same test samples.

## Key Finding

The multi-agent system achieved **exactly the same performance** as the best conventional model:

* Accuracy: **0.997884**
* Precision: **0.997884**
* Recall: **0.997884**
* F1-score: **0.997884**
* Errors: **19**
* Prediction agreement: **100%**
* Disagreements: **0**

Therefore, this project does **not** claim that the multi-agent architecture improves predictive accuracy. Instead, the results demonstrate that the additional architectural complexity produced no measurable predictive improvement under the tested conditions.

## Project Structure

```text
.
├── data/
├── notebooks/
├── src/
│   ├── preprocessing/
│   ├── feature_engineering/
│   ├── models/
│   └── multi_agents/
├── reports/
│   ├── dataset_selection/
│   ├── preprocessing/
│   ├── single_model/
│   ├── multi_agent/
│   └── final_evaluation/
├── requirements.txt
└── README.md
```

## Reproducibility

The project stores experimental artefacts including:

* Preprocessing metrics
* Dataset comparison results
* Feature statistics
* Trained model artefacts
* TF-IDF vectorizer
* Bag-of-Words vectorizer
* Sparse training and test matrices
* Classification reports
* Confusion matrices
* Prediction results
* Model comparison tables
* Evaluation figures

These artefacts provide an audit trail from experimentation to the final reported results.

## Evaluation

The evaluation compares:

**Conventional ML baseline**

TF-IDF → Random Forest → Prediction

against

**Multi-agent system**

Input → Multiple Agents → Adjudicator → Prediction

Both systems were evaluated on the same 8,980 test samples.

## Limitations

The results should not be interpreted as demonstrating that the system can determine whether news is objectively true.

The classifier learns patterns associated with the labelled dataset. High classification performance therefore does not necessarily imply factual verification or real-world truth determination.

The multi-agent architecture was also evaluated under the specific experimental configuration used in this project, so the findings should not be generalised to all multi-agent systems or datasets.

## Ethical Considerations

The project considers issues including:

* Accuracy versus factual truth
* Dataset bias
* False positives and false negatives
* Transparency and explainability
* Potential misuse of automated classification
* Human oversight
* Accountability for automated decisions

The system should therefore be regarded as a research and decision-support prototype rather than an autonomous fact-checking authority.

## Technologies

* Python
* Natural Language Processing
* Scikit-learn
* TF-IDF
* Bag-of-Words
* Random Forest
* Linear SVM
* Logistic Regression
* Naive Bayes
* Multi-agent architecture
* Jupyter Notebook
* Pandas
* NumPy
* Matplotlib

## Academic Context

This repository accompanies an MSc project investigating fake news detection using NLP, conventional machine learning, and a multi-agent architecture.

The primary research contribution is the empirical comparison between a strong conventional baseline and the multi-agent architecture, including the transparent finding of performance parity.

## Status

**Completed — MSc Dissertation Project**
