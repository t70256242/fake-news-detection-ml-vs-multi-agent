
from __future__ import annotations

import pandas as pd


DEFAULT_WEIGHTS = {
    "vocabulary": 0.25,
    "lexical_diversity": 0.20,
    "compression": 0.20,
    "average_tokens": 0.15,
    "speed": 0.20
}


class RankingEngine:

    def __init__(self, weights=None):
        self.weights = weights or DEFAULT_WEIGHTS
        self.best_pipeline = None

    def rank(self, results):

        # Build lightweight dataframe directly
        rows = []

        for result in results:

            m = result.metrics

            rows.append({
                "Pipeline": result.pipeline_name,
                "Vocabulary": m.vocabulary_size,
                "Lexical Diversity": m.lexical_diversity,
                "Compression": m.compression_ratio,
                "Average Tokens": m.average_tokens,
                "Processing Time": m.total_processing_time,
                "_result": result
            })

        df = pd.DataFrame(rows)

        # Normalize metrics
        df["vocabulary_score"] = (
            df["Vocabulary"] / df["Vocabulary"].max()
        )

        df["lexical_score"] = (
            df["Lexical Diversity"] / df["Lexical Diversity"].max()
        )

        # Lower compression is better
        comp = df["Compression"]
        df["compression_score"] = 1 - (
            (comp - comp.min()) / (comp.max() - comp.min() + 1e-9)
        )

        # Higher average tokens is better
        df["token_score"] = (
            df["Average Tokens"] / df["Average Tokens"].max()
        )

        # Lower processing time is better
        speed = df["Processing Time"]
        df["speed_score"] = 1 - (
            (speed - speed.min()) / (speed.max() - speed.min() + 1e-9)
        )

        # Final weighted score
        df["Score"] = (
            df["vocabulary_score"] * self.weights["vocabulary"] +
            df["lexical_score"] * self.weights["lexical_diversity"] +
            df["compression_score"] * self.weights["compression"] +
            df["token_score"] * self.weights["average_tokens"] +
            df["speed_score"] * self.weights["speed"]
        )

        # Sort and rank
        df = df.sort_values("Score", ascending=False).reset_index(drop=True)
        df.insert(0, "Rank", range(1, len(df) + 1))

        # Store best pipeline
        self.best_pipeline = df.loc[0, "_result"]

        # Return display-safe table
        return df[[
            "Rank",
            "Pipeline",
            "Score",
            "Vocabulary",
            "Lexical Diversity",
            "Compression",
            "Average Tokens",
            "Processing Time"
        ]]
    