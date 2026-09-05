

from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.experiments.base_experiment import BaseExperiment
from src.preprocessing.evaluator import PreprocessingEvaluator
from src.core.ranking import RankingEngine
from src.core.report import ExperimentReport
from src.core.plots import ExperimentPlots
from src.experiments.exporter import ExperimentExporter
from src.experiments.manifest import ExperimentManifest
from src.experiments.artifact import ExperimentArtifact


class PreprocessingExperiment(BaseExperiment):


    def __init__(
        self,
        train: pd.DataFrame,
        pipelines,
        output_directory
    ):

        super().__init__("Preprocessing Experiment")

        self.train = train

        self.pipelines = pipelines

        self.output_directory = Path(output_directory)

        self.evaluator = PreprocessingEvaluator()

        self.ranking_engine = RankingEngine()

        self.report_generator = ExperimentReport()

        self.exporter = ExperimentExporter(
            self.output_directory
        )

        self.plots = ExperimentPlots(
            self.output_directory / "figures"
        )

        self.results = []

        self.metrics_table = None

        self.ranking_table = None

        self.best_pipeline = None

        self.report = None

        self.manifest = None

        self.artifact = None

    def execute(self):

        self.results = []

        for pipeline in self.pipelines:

            print()

            print(f"Running {pipeline.name}")

            evaluation = self.evaluator.evaluate(

                dataframe=self.train,

                config=pipeline,

                save_processed=True,

                output_directory=self.output_directory / "processed"

            )

            self.results.append(evaluation)


    def evaluate(self):

        rows = []

        for result in self.results:

            row = result.metrics.to_dict()

            row["Pipeline"] = result.pipeline_name

            rows.append(row)

        self.metrics_table = pd.DataFrame(rows)


    def rank(self):

        ranked = self.ranking_engine.rank(
            self.results
        )

        self.ranking_table = self.ranking_engine.to_dataframe(
            ranked
        )

        self.best_pipeline = ranked[0]


    def report(self):

        self.report = self.report_generator.generate(

            experiment_name=self.name,

            ranking_table=self.ranking_table,

            metrics_table=self.metrics_table,

            best_pipeline=self.best_pipeline.pipeline_name

        )


    def export(self):

        self.exporter.save_dataframe(

            self.metrics_table,

            "metrics.csv"

        )

        self.exporter.save_dataframe(

            self.ranking_table,

            "ranking.csv"

        )

        self.exporter.save_markdown(

            self.report,

            "report.md"

        )

    def plot(self):

        self.plots.plot_pipeline_scores(
            self.ranking_table
        )

        self.plots.plot_processing_time(
            self.metrics_table
        )

        self.plots.plot_vocabulary_size(
            self.metrics_table
        )

        self.plots.plot_lexical_diversity(
            self.metrics_table
        )

    def manifest(self):

        self.manifest = ExperimentManifest.create(

            experiment=self.name,

            best_pipeline=self.best_pipeline.pipeline_name,

            pipeline_count=len(self.results),

            metrics_file="metrics.csv",

            ranking_file="ranking.csv",

            report_file="report.md"

        )

        self.exporter.save_json(

            self.manifest,

            "manifest.json"

        )

    def build_artifact(self):

        self.artifact = ExperimentArtifact(

            directory=self.output_directory,

            manifest=self.manifest,

            ranking=self.ranking_table,

            metrics=self.metrics_table,

            report=self.report,

            best_pipeline=self.best_pipeline

        )

    def result(self):

        return self.artifact
    