# Dataset Selection Report

## Dataset Comparison

| Dataset              |   Records | Fake Articles   | Real Articles   |   Average Words |   Missing Values |   Duplicate Rows | Text Type            |
|:---------------------|----------:|:----------------|:----------------|----------------:|-----------------:|-----------------:|:---------------------|
| Kaggle (ISOT Mirror) |     44898 | 23481           | 21417           |        405.282  |                0 |             6251 | Full News Articles   |
| LIAR                 |     12791 | Converted       | Converted       |         18.0406 |                0 |               22 | Political Statements |

## Dataset Ranking

| Dataset              |   Records | Fake Articles   | Real Articles   |   Average Words |   Missing Values |   Duplicate Rows | Text Type            |   Dataset Size Score |   Class Balance Score |   Text Richness Score |   Data Quality Score |   NLP Suitability Score |   Final Score |
|:---------------------|----------:|:----------------|:----------------|----------------:|-----------------:|-----------------:|:---------------------|---------------------:|----------------------:|----------------------:|---------------------:|------------------------:|--------------:|
| Kaggle (ISOT Mirror) |     44898 | 23481           | 21417           |        405.282  |                0 |             6251 | Full News Articles   |                  100 |                  95.4 |                    80 |                    0 |                     100 |         79.08 |
| LIAR                 |     12791 | Converted       | Converted       |         18.0406 |                0 |               22 | Political Statements |                   60 |                  70   |                    40 |                   89 |                      60 |         61.35 |

### Selected Dataset

**Kaggle (ISOT Mirror)** obtained the highest score and is selected for the remaining experiments.