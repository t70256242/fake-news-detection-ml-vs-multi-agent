

import pandas as pd


class DatasetRanking:

    # Weighting scheme
    WEIGHTS = {
        "dataset_size": 0.25,
        "class_balance": 0.20,
        "text_richness": 0.25,
        "data_quality": 0.15,
        "nlp_suitability": 0.15
    }

    @staticmethod
    def score_dataset(row):

        # -----------------------------
        # Dataset Size
        # -----------------------------
        if row["Records"] >= 40000:
            dataset_size = 100
        elif row["Records"] >= 20000:
            dataset_size = 80
        elif row["Records"] >= 10000:
            dataset_size = 60
        else:
            dataset_size = 40

        # -----------------------------
        # Class Balance
        # -----------------------------
        fake = row["Fake Articles"]
        real = row["Real Articles"]

        if isinstance(fake, str):
            class_balance = 70
        else:
            difference = abs(fake - real)
            balance_ratio = 1 - difference / (fake + real)
            class_balance = balance_ratio * 100

        # -----------------------------
        # Text Richness
        # -----------------------------
        avg_words = row["Average Words"]

        if avg_words >= 500:
            text_richness = 100
        elif avg_words >= 300:
            text_richness = 80
        elif avg_words >= 150:
            text_richness = 60
        else:
            text_richness = 40

        # -----------------------------
        # Data Quality
        # -----------------------------
        missing_penalty = row["Missing Values"] * 2
        duplicate_penalty = row["Duplicate Rows"] * 0.5

        data_quality = max(
            0,
            100 - missing_penalty - duplicate_penalty
        )

        # -----------------------------
        # NLP Suitability
        # -----------------------------
        if row["Text Type"] == "Full News Articles":
            nlp_score = 100
        else:
            nlp_score = 60

        # -----------------------------
        # Final Weighted Score
        # -----------------------------
        final_score = (

            dataset_size *
            DatasetRanking.WEIGHTS["dataset_size"]

            +

            class_balance *
            DatasetRanking.WEIGHTS["class_balance"]

            +

            text_richness *
            DatasetRanking.WEIGHTS["text_richness"]

            +

            data_quality *
            DatasetRanking.WEIGHTS["data_quality"]

            +

            nlp_score *
            DatasetRanking.WEIGHTS["nlp_suitability"]

        )

        return pd.Series({

            "Dataset Size Score": dataset_size,
            "Class Balance Score": round(class_balance,2),
            "Text Richness Score": text_richness,
            "Data Quality Score": round(data_quality,2),
            "NLP Suitability Score": nlp_score,
            "Final Score": round(final_score,2)

        })

    @staticmethod
    def rank(df):

        scores = df.apply(
            DatasetRanking.score_dataset,
            axis=1
        )

        ranked = pd.concat(
            [df, scores],
            axis=1
        )

        ranked = ranked.sort_values(
            "Final Score",
            ascending=False
        )

        return ranked
