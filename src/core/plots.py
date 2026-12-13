

from __future__ import annotations

from pathlib import Path

import numpy as np

import matplotlib.pyplot as plt

from .ranking import RankingEngine

from IPython.display import display

from PIL import Image


class PreprocessingPlots:

    def __init__(self, output_directory):

        self.output_directory = Path(output_directory)

        self.figure_directory = (
            self.output_directory / "figures"
        )

        self.figure_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        self.engine = RankingEngine()

    # ======================================================
    # Public Interface
    # ======================================================

    def generate_all(self, ranked_results):

        dataframe = self.engine.to_dataframe(
            ranked_results
        )

        self.pipeline_scores(dataframe)

        self.vocabulary_size(dataframe)

        self.lexical_diversity(dataframe)

        self.compression_ratio(dataframe)

        self.average_tokens(dataframe)

        self.processing_time(dataframe)

        self.radar_chart(dataframe)

        self.correlation_heatmap(dataframe)

        self.summary_dashboard(dataframe)

        print()

        print("All preprocessing figures generated.")

    # ======================================================
    # Generic Save Helper
    # ======================================================

    def _save(self, fig, filename):

        path = self.figure_directory / filename

        fig.tight_layout()

        fig.savefig(
            path,
            dpi=300,
            bbox_inches="tight"
        )

        plt.close(fig)

        print(f"Saved {path}")

        display(Image.open(path))

        # img = Image.open(path)
        #
        # plt.figure(figsize=(12, 8))
        # plt.imshow(img)
        # plt.axis("off")
        # plt.show()

    # ======================================================
    # Pipeline Score
    # ======================================================

    def pipeline_scores(self, df):

        fig, ax = plt.subplots(figsize=(8,5))

        ax.bar(df["Pipeline"], df["Score"])

        ax.set_title("Pipeline Ranking")

        ax.set_ylabel("Weighted Score")

        ax.tick_params(axis="x", rotation=30)

        self._save(fig, "pipeline_scores.png")

    # ======================================================
    # Vocabulary
    # ======================================================

    def vocabulary_size(self, df):

        fig, ax = plt.subplots(figsize=(8,5))

        ax.bar(df["Pipeline"], df["Vocabulary"])

        ax.set_title("Vocabulary Size")

        ax.tick_params(axis="x", rotation=30)

        self._save(fig, "vocabulary_size.png")

    # ======================================================
    # Lexical Diversity
    # ======================================================

    def lexical_diversity(self, df):

        fig, ax = plt.subplots(figsize=(8,5))

        ax.bar(

            df["Pipeline"],

            df["Lexical Diversity"]

        )

        ax.set_title("Lexical Diversity")

        ax.tick_params(axis="x", rotation=30)

        self._save(fig, "lexical_diversity.png")

    # ======================================================
    # Compression
    # ======================================================

    def compression_ratio(self, df):

        fig, ax = plt.subplots(figsize=(8,5))

        ax.bar(

            df["Pipeline"],

            df["Compression"]

        )

        ax.set_title("Compression Ratio")

        ax.tick_params(axis="x", rotation=30)

        self._save(fig, "compression_ratio.png")

    # ======================================================
    # Average Tokens
    # ======================================================

    def average_tokens(self, df):

        fig, ax = plt.subplots(figsize=(8,5))

        ax.bar(

            df["Pipeline"],

            df["Average Tokens"]

        )

        ax.set_title("Average Tokens")

        ax.tick_params(axis="x", rotation=30)

        self._save(fig, "average_tokens.png")

    # ======================================================
    # Processing Time
    # ======================================================

    def processing_time(self, df):

        fig, ax = plt.subplots(figsize=(8,5))

        ax.bar(

            df["Pipeline"],

            df["Processing Time"]

        )

        ax.set_title("Processing Time")

        ax.tick_params(axis="x", rotation=30)

        self._save(fig, "processing_time.png")

    # ======================================================
    # Radar Chart
    # ======================================================

    def radar_chart(self, df):

        metrics = [

            "Score",

            "Vocabulary",

            "Lexical Diversity",

            "Compression",

            "Average Tokens"

        ]

        values = df.loc[0, metrics].astype(float).values

        values = values / values.max()

        labels = np.array(metrics)

        angles = np.linspace(
            0,
            2*np.pi,
            len(labels),
            endpoint=False
        )

        values = np.concatenate(
            [values, [values[0]]]
        )

        angles = np.concatenate(
            [angles, [angles[0]]]
        )

        fig = plt.figure(figsize=(7,7))

        ax = plt.subplot(111, polar=True)

        ax.plot(angles, values)

        ax.fill(angles, values, alpha=0.25)

        ax.set_xticks(angles[:-1])

        ax.set_xticklabels(labels)

        self._save(fig, "radar_chart.png")

    # ======================================================
    # Correlation Heatmap
    # ======================================================

    def correlation_heatmap(self, df):

        numeric = df.select_dtypes(include="number")

        corr = numeric.corr()

        fig, ax = plt.subplots(figsize=(8,6))

        image = ax.imshow(corr)

        ax.set_xticks(range(len(corr.columns)))

        ax.set_xticklabels(
            corr.columns,
            rotation=90
        )

        ax.set_yticks(range(len(corr.columns)))

        ax.set_yticklabels(corr.columns)

        fig.colorbar(image)

        self._save(fig, "correlation_heatmap.png")

    # ======================================================
    # Summary Dashboard
    # ======================================================

    def summary_dashboard(self, df):

        fig, ax = plt.subplots(figsize=(10,6))

        ax.axis("off")

        table = ax.table(

            cellText=df.round(3).values,

            colLabels=df.columns,

            loc="center"

        )

        table.auto_set_font_size(False)

        table.set_fontsize(8)

        table.scale(1.2, 1.4)

        self._save(fig, "summary_dashboard.png")
