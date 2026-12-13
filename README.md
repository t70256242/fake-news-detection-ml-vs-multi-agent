# Fake-News Detection: Conventional ML vs a Transparent Multi-Agent Architecture

![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![scikit-learn](https://img.shields.io/badge/scikit--learn-TF--IDF%20%7C%20RF%20%7C%20SVM-F7931E)
![NLP](https://img.shields.io/badge/NLP-NLTK%20%7C%20spaCy-09A3D5)
![MSc](https://img.shields.io/badge/MSc%20Dissertation-University%20of%20Hertfordshire-4B0082)

MSc Computer Science dissertation (University of Hertfordshire, 2026). It asks one question:
**does wrapping a strong text classifier in a multi-agent architecture make fake-news detection better?**

- Compared **6 preprocessing pipelines**, then **2 representations (TF-IDF, Bag-of-Words) × 4
  classifiers**, on 44,898 news articles with a fixed, stratified 80/20 split.
- Best baseline: **TF-IDF + Random Forest: accuracy / F1 0.9979, 19 errors in 8,980 test articles.**
- Built a five-component **multi-agent system** (linguistic, statistical, ML, evidence agents and an
  adjudicator) that reuses the same trained model, so the architecture is the only thing that changes.
- Result: **exact parity**. Identical metrics, identical 19 errors, identical prediction on all
  8,980 test articles. Below I explain why that happened, what it does and doesn't show, and
  what I would change in a second version.

![Final performance comparison](reports/final_evaluation/figures/final_performance_comparison.png)

## Research questions

| | Question | Answer in this study |
|---|---|---|
| RQ1 | How do preprocessing strategies change the data's statistics and cost? | Measured vocabulary size, tokens, lexical diversity, compression and run time for 6 pipelines |
| RQ2 | Which representation + classifier is strongest? | TF-IDF + Random Forest (F1 0.9979) |
| RQ3 | Does the multi-agent system perform differently? | No: 100% prediction agreement |
| RQ4 | How do the two systems behave differently? | Same errors; the agents add inspectable signals, not different decisions |
| RQ5 | What ethical and professional issues arise? | Classification ≠ fact-checking; human oversight, bias, accountability (ACM/BCS, NIST AI RMF) |

## Pipeline

```mermaid
flowchart LR
    D[ISOT news<br/>Fake.csv + True.csv] --> S[Stratified 80/20 split<br/>seed 42]
    S --> P[Preprocessing<br/>6 pipelines compared]
    P --> F[TF-IDF / BoW<br/>10,000 features]
    F --> M[4 classifiers × 2 representations]
    M --> B[Best: TF-IDF + Random Forest]
    B --> MLA
    subgraph MAS[Multi-agent system]
      LA[Linguistic agent] --> ADJ[Adjudicator]
      SA[Statistical agent] --> ADJ
      MLA[ML agent<br/>same model] --> ADJ
      EA[Evidence agent] --> ADJ
    end
    B --> E[Head-to-head evaluation<br/>same 8,980 test articles]
    ADJ --> E
```

## Data

[ISOT Fake News dataset](https://onlineacademiccommunity.uvic.ca/isot/?p=457) (Ahmed et al.,
University of Victoria), via its Kaggle mirror: 23,481 fake and 21,417 real articles, mostly US
politics and world news from 2016–2017. The real articles come from Reuters; the fake ones come
from sites flagged by PolitiFact and Wikipedia.

| | Count |
|---|---|
| Total articles | 44,898 |
| Train / test | 35,918 / 8,980 (stratified, `random_state=42`) |
| Test fake / real | 4,696 / 4,284 |

The dataset is not redistributed here. LIAR was also assessed and rejected; see
`reports/dataset_selection/`.

## Results

### Conventional models (test set)

| Representation | Model | F1 | Accuracy |
|---|---|---|---|
| **TF-IDF** | **Random Forest** | **0.9979** | **0.9979** |
| Bag-of-Words | Random Forest | 0.9978 | 0.9978 |
| Bag-of-Words | Linear SVM | 0.9972 | 0.9972 |
| Bag-of-Words | Logistic Regression | 0.9968 | 0.9968 |
| TF-IDF | Linear SVM | 0.9961 | 0.9961 |
| TF-IDF | Logistic Regression | 0.9888 | 0.9888 |
| Bag-of-Words | Naive Bayes | 0.9606 | 0.9606 |
| TF-IDF | Naive Bayes | 0.9506 | 0.9506 |

### Baseline vs multi-agent system

| System | Accuracy | Precision | Recall | F1 | Errors |
|---|---|---|---|---|---|
| TF-IDF + Random Forest | 0.997884 | 0.997884 | 0.997884 | 0.997884 | 19 |
| Multi-agent system | 0.997884 | 0.997884 | 0.997884 | 0.997884 | 19 |

Both systems made the same prediction on **8,980 of 8,980** test articles: 10 fake articles
classified as real and 9 real articles classified as fake.

![Confusion matrices](reports/final_evaluation/figures/confusion_matrix_comparison.png)

## The multi-agent system

The agents are plain Python classes with explicit interfaces. No agent framework is used, so every
decision path can be read in the code (`src/multi_agent/`).

| Agent | Produces |
|---|---|
| Linguistic | Word count, uppercase ratio, exclamation and punctuation counts |
| Statistical | Document-level statistics: character and unique-word counts, average word length, digits |
| ML | Label + confidence from the persisted TF-IDF vectoriser and Random Forest |
| Evidence | Evidence-oriented cues: URLs and a list of suspicious terms |
| Adjudicator | Final label, confidence, and an auxiliary suspicion score |

## What the parity result means, and what it doesn't

An honest reading, written after looking back at the work with more experience:

1. **In the evaluated version, the adjudicator could not overrule the ML agent.** The final label
   is the ML agent's label; the other agents only contribute a `suspicion_score` that is reported
   alongside it. So the 100% agreement confirms the pipeline is wired consistently. It does
   **not** measure whether the extra agents carry useful information.
   (`agents/adjudicator.py` sketches a voting variant that *can* change the decision; it was not
   the evaluated configuration.)
2. **The baseline is near the ceiling for this dataset.** With 19 errors out of 8,980, there is
   very little room for any architecture to improve on it.
3. **The headline accuracy is optimistic, for two known reasons:**
   - *Source shortcut:* every real article in ISOT is from Reuters, and nearly all of them start
     with a "‘city’ (Reuters) –" dateline. A model can partly learn "written by Reuters" rather
     than "fake vs real".
   - *Duplicates:* the raw data contains 6,251 duplicate rows, and they were not removed before
     the split. Some test articles therefore also appear in the training set.

The conclusion I stand by is narrow but useful: **extra architecture has to be tested against a
strong baseline before anyone assumes it helps.** Here, the agents added inspectable signals
but no predictive gain.

## What I'd do in a second version

- **Fix the evaluation first:** remove duplicates *before* splitting; strip the Reuters dateline and
  other source cues; test on a second dataset (e.g. WELFake, or LIAR for short claims) to see
  whether the model generalises.
- **Let the agents matter:** have the adjudicator overrule the ML agent when the other agents
  strongly disagree, or learn the combination (stacking) on a validation split.
- **Ablation study:** remove each agent in turn and measure the change. If removing an agent
  changes nothing, it isn't contributing.
- **Calibration and cost:** report calibrated confidence and the latency each agent adds, not
  just F1.
- **Retrieval-based evidence agent:** check claims against external sources. That is the step
  from classification towards actual fact-checking.

## Reproducing

```bash
uv sync                                   # or: pip install -e .
python -m spacy download en_core_web_sm
```

1. Download `Fake.csv` and `True.csv` (ISOT, via Kaggle) into `data/raw/kaggle/`.
2. Run the notebooks in order: `01_dataset_selection` → `07_final_evaluation`.

Every stage writes its tables, figures and a JSON manifest to `reports/<stage>/`, which gives an
audit trail from raw data to the numbers above. Large generated files (sparse matrices, the trained
model) are not committed; notebooks 04–05 regenerate them.

## Repository layout

```
notebooks/   01–07: dataset selection → EDA → preprocessing → features → models → agents → evaluation
src/
  data/            loading, validation, stratified split, manifests
  preprocessing/   configurable pipelines + metrics
  features/        TF-IDF / Bag-of-Words experiments
  models/          classifier experiments
  multi_agent/     agents + adjudicator (evaluated version)
  analysis/, visualization/, core/   statistics, plots, experiment infrastructure
reports/     per-stage tables, figures and manifests (the evidence behind every number above)
config.py    paths, split size, random seed
```

## Ethics and limitations

This is a research prototype, **not a fact-checker**. It learns the patterns that separate the two
labels in one dataset. It doesn't verify claims, and a confident label is not a judgement of truth.
Any real use would need human review, monitoring for drift as news changes, bias assessment and a
way to contest decisions. The dissertation covers these issues against the ACM and BCS codes of
conduct and the NIST AI Risk Management Framework.

## Academic context

*Automated Fake-News Detection: A Comparative Evaluation of a Conventional Machine-Learning Baseline
and a Transparent Multi-Agent Architecture*. MSc Computer Science Final Project, University of
Hertfordshire, 2026. Author: Ayodele Ayorinde.
