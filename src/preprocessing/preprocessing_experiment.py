

from pathlib import Path

import pandas as pd

from src.core.base_experiment import BaseExperiment

from src.preprocessing.registry import PipelineRegistry
from src.preprocessing.evaluator import PreprocessingEvaluator

from src.core.ranking import RankingEngine
from src.core.report import PreprocessingReport
from src.core.manifest import ExperimentManifest
from src.core.exporter import Exporter
from src.core.plots import PreprocessingPlots


class PreprocessingExperiment(BaseExperiment):

    def __init__(
            self,
            configuration,
            manifest_path,
            output_directory
    ):

        super().__init__(configuration)

        self.manifest_path = Path(manifest_path)

        self.output_directory = Path(output_directory)

        self.registry = PipelineRegistry()

        self.evaluator = PreprocessingEvaluator()

        self.manifest = None

        self.train = None

        self.test = None

        self.train_labels = None

        self.test_labels = None

        self.pipeline_results = []

        self.best_pipeline = None

        self.ranking = None



    def prepare(self):

        self.logger.info(
            "Preparing preprocessing experiment..."
        )

        self.output_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        (
            self.output_directory /
            "figures"
        ).mkdir(
            exist_ok=True
        )

        (
            self.output_directory /
            "processed"
        ).mkdir(
            exist_ok=True
        )



    def load(self):

        self.logger.info(
            "Loading manifest..."
        )

        self.manifest = DatasetManifest.load(
            self.manifest_path
        )

        files = self.manifest["files"]

        self.logger.info(
            "Loading processed datasets..."
        )

        self.train = pd.read_csv(
            files["train"]
        )

        self.test = pd.read_csv(
            files["test"]
        )

        self.train_labels = pd.read_csv(
            files["train_labels"]
        )

        self.test_labels = pd.read_csv(
            files["test_labels"]
        )

        self.logger.info(
            f"Training samples : {len(self.train)}"
        )

        self.logger.info(
            f"Testing samples : {len(self.test)}"
        )

        self.logger.info(
            f"Dataset : {self.manifest['dataset']}"
        )

    def run(self):

        self.logger.info(
            "Executing preprocessing pipelines..."
        )

        pipelines = self.registry.get_all()

        for pipeline in pipelines:

            self.logger.info(

                f"Running {pipeline.name}"

            )

            train_processed = pipeline.run(

                self.train.copy()

            )

            test_processed = pipeline.run(

                self.test.copy()

            )

            result = {

                "name": pipeline.name,

                "train": train_processed,

                "test": test_processed

            }

            self.pipeline_results.append(

                result

            )

    def evaluate(self):

        self.logger.info(

            "Evaluating preprocessing pipelines..."

        )

        for result in self.pipeline_results:

            metrics = self.evaluator.evaluate(

                result["train"],

                result["test"],

                pipeline_name=result["name"]

            )

            result["metrics"] = metrics

    def rank(self):

        self.logger.info(

            "Ranking pipelines..."

        )

        ranking = ExperimentRanking()

        self.ranking = ranking.rank(

            self.pipeline_results

        )

        self.best_pipeline = self.ranking.iloc[0]

    def visualise(self):

        self.logger.info(

            "Generating plots..."

        )

        ExperimentPlots.preprocessing_ranking(

            self.ranking,

            self.output_directory /
            "figures" /
            "pipeline_ranking.png"

        )

    def generate_report(self):

        self.logger.info(

            "Generating report..."

        )

        report = ExperimentReport()

        report.generate(

            self.ranking,

            self.output_directory /
            "preprocessing_report.md"

        )

    def generate_manifest(self):

        self.logger.info(

            "Generating manifest..."

        )

        manifest = DatasetManifest.create(

            dataset_name="Kaggle",

            version="1.0",

            train_size=len(self.train),

            test_size=len(self.test),

            random_state=self.configuration.random_state,

            statistics={

                "pipelines": len(

                    self.pipeline_results

                ),

                "selected_pipeline":

                self.best_pipeline["Pipeline"]

            },

            files={

                "ranking":

                "pipeline_ranking.csv",

                "report":

                "preprocessing_report.md"

            }

        )

        DatasetManifest.save(

            manifest,

            self.output_directory /
            "manifest.json"

        )

    def export(self):

        self.logger.info(

            "Exporting results..."

        )

        exporter = ExperimentExporter()

        exporter.export_pipeline_results(

            self.pipeline_results,

            self.output_directory /
            "processed"

        )

        exporter.export_ranking(

            self.ranking,

            self.output_directory /
            "pipeline_ranking.csv"

        )

