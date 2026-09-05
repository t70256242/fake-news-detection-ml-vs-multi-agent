

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import List, Dict

import numpy as np

from .pipeline import ProcessingResult


# ==========================================================
# DATA CLASS
# ==========================================================

@dataclass
class DatasetMetrics:


    documents: int

    vocabulary_size: int

    average_tokens: float

    median_tokens: float

    minimum_tokens: int

    maximum_tokens: int

    std_tokens: float

    lexical_diversity: float

    compression_ratio: float

    total_processing_time: float

    average_processing_time: float

    total_original_words: int

    total_processed_words: int

    def to_dict(self) -> Dict:
        return asdict(self)


# ==========================================================
# METRICS CALCULATOR
# ==========================================================

class MetricsCalculator:


    @staticmethod
    def calculate(
        results: List[ProcessingResult]
    ) -> DatasetMetrics:

        if len(results) == 0:
            raise ValueError(
                "No ProcessingResult objects supplied."
            )

        token_counts = []

        processing_times = []

        vocabulary = set()

        total_original_words = 0

        total_processed_words = 0

        # ---------------------------------------------
        # Aggregate statistics
        # ---------------------------------------------

        for result in results:

            tokens = result.tokens

            token_counts.append(len(tokens))

            processing_times.append(
                result.processing_time
            )

            vocabulary.update(tokens)

            original_words = len(
                result.original_text.split()
            )

            processed_words = len(tokens)

            total_original_words += original_words

            total_processed_words += processed_words

        # ---------------------------------------------
        # Vocabulary
        # ---------------------------------------------

        vocabulary_size = len(vocabulary)

        # ---------------------------------------------
        # Token statistics
        # ---------------------------------------------

        average_tokens = float(
            np.mean(token_counts)
        )

        median_tokens = float(
            np.median(token_counts)
        )

        minimum_tokens = int(
            np.min(token_counts)
        )

        maximum_tokens = int(
            np.max(token_counts)
        )

        std_tokens = float(
            np.std(token_counts)
        )

        # ---------------------------------------------
        # Lexical diversity
        # ---------------------------------------------

        if total_processed_words == 0:

            lexical_diversity = 0

        else:

            lexical_diversity = (
                vocabulary_size
                / total_processed_words
            )

        # ---------------------------------------------
        # Compression Ratio
        # ---------------------------------------------

        if total_original_words == 0:

            compression_ratio = 0

        else:

            compression_ratio = (
                total_processed_words
                / total_original_words
            )

        # ---------------------------------------------
        # Processing time
        # ---------------------------------------------

        total_processing_time = float(
            np.sum(processing_times)
        )

        average_processing_time = float(
            np.mean(processing_times)
        )

        # ---------------------------------------------
        # Return metrics object
        # ---------------------------------------------

        return DatasetMetrics(

            documents=len(results),

            vocabulary_size=vocabulary_size,

            average_tokens=average_tokens,

            median_tokens=median_tokens,

            minimum_tokens=minimum_tokens,

            maximum_tokens=maximum_tokens,

            std_tokens=std_tokens,

            lexical_diversity=lexical_diversity,

            compression_ratio=compression_ratio,

            total_processing_time=total_processing_time,

            average_processing_time=average_processing_time,

            total_original_words=total_original_words,

            total_processed_words=total_processed_words

        )

    # ======================================================
    # Pretty Print
    # ======================================================

    @staticmethod
    def summary(
        metrics: DatasetMetrics
    ) -> None:

        print("=" * 60)
        print("PREPROCESSING METRICS")
        print("=" * 60)

        print(f"Documents              : {metrics.documents:,}")

        print(f"Vocabulary Size        : {metrics.vocabulary_size:,}")

        print(f"Average Tokens         : {metrics.average_tokens:.2f}")

        print(f"Median Tokens          : {metrics.median_tokens:.2f}")

        print(f"Minimum Tokens         : {metrics.minimum_tokens}")

        print(f"Maximum Tokens         : {metrics.maximum_tokens}")

        print(f"Std Tokens             : {metrics.std_tokens:.2f}")

        print(f"Lexical Diversity      : {metrics.lexical_diversity:.4f}")

        print(f"Compression Ratio      : {metrics.compression_ratio:.4f}")

        print(f"Total Processing Time  : {metrics.total_processing_time:.2f}s")

        print(f"Average Time / Article : {metrics.average_processing_time:.5f}s")

        print("=" * 60)

    # ======================================================
    # JSON Export
    # ======================================================

    @staticmethod
    def to_dict(
        metrics: DatasetMetrics
    ) -> Dict:

        return metrics.to_dict()