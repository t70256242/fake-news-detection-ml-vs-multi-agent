

from __future__ import annotations

import time

from dataclasses import dataclass
from typing import Dict, List

import pandas as pd

from config import (
    TEXT_COLUMN,
    LABEL_COLUMN
)

from .pipeline import (
    PreprocessingPipeline,
    ProcessingResult
)

from .metrics import (
    DatasetMetrics,
    MetricsCalculator
)


# ==========================================================
# Evaluation Result
# ==========================================================

@dataclass(slots=True)
class EvaluationResult:


    pipeline_name: str
    configuration: Dict
    metrics: DatasetMetrics
    total_processing_time: float
    document_count: int
    processed_dataset_path: str | None = None

    def to_dict(self):
        return {
            "pipeline": self.pipeline_name,
            "documents": self.document_count,
            "processing_time": self.total_processing_time,
            "configuration": self.configuration,
            "metrics": self.metrics.to_dict(),
            "processed_dataset_path": self.processed_dataset_path
        }

    def load_dataset(self):
        if self.processed_dataset_path is None:
            raise ValueError("No processed dataset was saved.")

        return pd.read_parquet(self.processed_dataset_path)


# ==========================================================
# Evaluator
# ==========================================================

class PreprocessingEvaluator:


    # ------------------------------------------------------
    # Process One Document
    # ------------------------------------------------------

    @staticmethod
    def process_document(
            pipeline: PreprocessingPipeline,
            text: str
    ) -> ProcessingResult:

        return pipeline.process(str(text))

    # ------------------------------------------------------
    # Process One Batch
    # ------------------------------------------------------



    @staticmethod
    def process_batch(
            pipeline: PreprocessingPipeline,
            texts: List[str]
    ) -> List[ProcessingResult]:

        return pipeline.process_many(texts)

    # ------------------------------------------------------
    # Process Entire Dataset
    # ------------------------------------------------------

    @staticmethod
    def process_dataset(
            dataframe: pd.DataFrame,
            pipeline: PreprocessingPipeline,
            batch_size: int = 500
    ):

        processing_results = []

        processed_texts = []

        labels = []

        total_documents = len(dataframe)

        for start in range(
                0,
                total_documents,
                batch_size
        ):

            end = min(
                start + batch_size,
                total_documents
            )

            batch = dataframe.iloc[start:end]

            batch_results = PreprocessingEvaluator.process_batch(

                pipeline,

                batch[TEXT_COLUMN].tolist()

            )

            processing_results.extend(batch_results)

            processed_texts.extend(

                [

                    result.processed_text

                    for result in batch_results

                ]

            )

            if LABEL_COLUMN in dataframe.columns:

                labels.extend(

                    batch[LABEL_COLUMN].tolist()

                )

            print(

                f"Processed {end:,}/{total_documents:,} documents"

            )

        processed_df = pd.DataFrame(

            {

                TEXT_COLUMN: processed_texts

            }

        )

        if len(labels):

            processed_df[LABEL_COLUMN] = labels

        return processing_results, processed_df

    # ------------------------------------------------------
    # Evaluate Pipeline
    # ------------------------------------------------------

    @staticmethod
    def evaluate(
            dataframe: pd.DataFrame,
            config,
            batch_size: int = 500
    ) -> EvaluationResult:

        if TEXT_COLUMN not in dataframe.columns:

            raise ValueError(

                f"'{TEXT_COLUMN}' column not found."

            )

        pipeline = PreprocessingPipeline(config)

        start = time.perf_counter()

        processing_results, processed_df = (

            PreprocessingEvaluator.process_dataset(

                dataframe,

                pipeline,

                batch_size=batch_size

            )

        )

        elapsed = time.perf_counter() - start

        metrics = MetricsCalculator.calculate(

            processing_results

        )

        return EvaluationResult(

            pipeline_name=config.name,

            configuration=config.__dict__,

            metrics=metrics,

            processed_dataset_path=None,

            total_processing_time=elapsed,

            document_count=len(processed_df)

        )

    # ------------------------------------------------------
    # Console Summary
    # ------------------------------------------------------

    @staticmethod
    def summary(
            evaluation: EvaluationResult
    ):

        print()

        print("=" * 70)

        print("PREPROCESSING EVALUATION")

        print("=" * 70)

        print()

        print(

            f"Pipeline : {evaluation.pipeline_name}"

        )

        print(

            f"Documents: {evaluation.document_count:,}"

        )

        print(

            f"Processing Time: "

            f"{evaluation.total_processing_time:.2f}s"

        )

        print()

        MetricsCalculator.summary(

            evaluation.metrics

        )

    # ------------------------------------------------------
    # Preview Processed Dataset
    # ------------------------------------------------------

    @staticmethod
    def preview(
            evaluation: EvaluationResult,
            rows: int = 5
    ):

        print()

        print("=" * 70)

        print("PROCESSED DATA PREVIEW")

        print("=" * 70)

        print()

        print(

            evaluation.processed_dataset.head(rows)

        )

    # ------------------------------------------------------
    # Export Evaluation Dictionary
    # ------------------------------------------------------

    @staticmethod
    def export(
            evaluation: EvaluationResult
    ) -> Dict:

        return evaluation.to_dict()
    