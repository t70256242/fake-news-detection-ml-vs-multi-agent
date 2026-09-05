

from __future__ import annotations

import json
from pathlib import Path
from datetime import datetime

from .ranking import RankingEngine


class PreprocessingReport:

    def __init__(self, output_directory):

        self.output_directory = Path(output_directory)

        self.output_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        self.engine = RankingEngine()

    # ======================================================
    # Main Report
    # ======================================================

    def generate(
            self,
            evaluation_results
    ):

        ranked = self.engine.rank(
            evaluation_results
        )

        dataframe = self.engine.to_dataframe(
            ranked
        )

        self.save_csv(dataframe)

        self.save_json(ranked)

        self.save_markdown(ranked)

        self.save_best_pipeline(ranked[0])

        return dataframe

    # ======================================================
    # CSV
    # ======================================================

    def save_csv(
            self,
            dataframe
    ):

        path = self.output_directory / "preprocessing_comparison.csv"

        dataframe.to_csv(
            path,
            index=False
        )

        print(f"Saved {path}")

    # ======================================================
    # JSON
    # ======================================================

    def save_json(
            self,
            ranked_results
    ):

        data = []

        for item in ranked_results:

            data.append({

                "rank": item.rank,

                "pipeline": item.pipeline_name,

                "score": item.score,

                "metrics": item.evaluation.metrics.to_dict()

            })

        path = self.output_directory / "preprocessing_results.json"

        with open(
                path,
                "w",
                encoding="utf8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4,
                default=str
            )

        print(f"Saved {path}")

    # ======================================================
    # Markdown Report
    # ======================================================

    def save_markdown(
            self,
            ranked_results
    ):

        best = ranked_results[0]

        path = self.output_directory / "preprocessing_report.md"

        lines = []

        lines.append("# Preprocessing Experiment Report\n")

        lines.append(
            f"Generated: {datetime.now()}\n"
        )

        lines.append("## Selected Pipeline\n")

        lines.append(
            f"**{best.pipeline_name}**\n"
        )

        lines.append(
            f"Weighted Score: **{best.score:.4f}**\n"
        )

        lines.append("\n")

        lines.append("|Rank|Pipeline|Score|\n")

        lines.append("|---|---|---|\n")

        for item in ranked_results:

            lines.append(

                f"|{item.rank}|"

                f"{item.pipeline_name}|"

                f"{item.score:.4f}|\n"

            )

        lines.append("\n")

        lines.append("## Evaluation Criteria\n")

        lines.append(
            "- Vocabulary Preservation\n"
        )

        lines.append(
            "- Lexical Diversity\n"
        )

        lines.append(
            "- Compression Ratio\n"
        )

        lines.append(
            "- Average Token Count\n"
        )

        lines.append(
            "- Processing Speed\n"
        )

        with open(
                path,
                "w",
                encoding="utf8"
        ) as f:

            f.writelines(lines)

        print(f"Saved {path}")

    # ======================================================
    # Selected Pipeline
    # ======================================================

    def save_best_pipeline(
            self,
            best
    ):

        path = self.output_directory / "chosen_pipeline.json"

        data = {

            "pipeline":

                best.pipeline_name,

            "score":

                best.score,

            "configuration":

                best.evaluation.configuration,

            "metrics":

                best.evaluation.metrics.to_dict(),

            "generated":

                datetime.now().isoformat()

        }

        with open(
                path,
                "w",
                encoding="utf8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4,
                default=str
            )

        print(f"Saved {path}")

    # ======================================================
    # Manifest Update Helper
    # ======================================================

    @staticmethod
    def update_manifest(
            manifest,
            best_pipeline
    ):

        manifest["preprocessing"] = {

            "selected_pipeline":

                best_pipeline.pipeline_name,

            "score":

                best_pipeline.score,

            "configuration":

                best_pipeline.evaluation.configuration,

            "metrics":

                best_pipeline.evaluation.metrics.to_dict()

        }

        return manifest
