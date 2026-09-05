
from __future__ import annotations

import time

import pandas as pd

from sklearn.feature_extraction.text import (
    TfidfVectorizer,
    CountVectorizer
)


class FeatureEngineeringExperiment:


    def __init__(
        self,
        train: pd.DataFrame,
        test: pd.DataFrame,
        text_column: str,
        label_column: str,
        output_directory
    ):

        self.train = train
        self.test = test

        self.text_column = text_column
        self.label_column = label_column

        self.output_directory = output_directory

        self.results = {}
        self.statistics = []

    # =====================================================
    # Validation
    # =====================================================

    def validate(self):

        if self.text_column not in self.train.columns:
            raise ValueError(
                f"'{self.text_column}' not found in training data."
            )

        if self.text_column not in self.test.columns:
            raise ValueError(
                f"'{self.text_column}' not found in testing data."
            )

        if self.label_column not in self.train.columns:
            raise ValueError(
                f"'{self.label_column}' not found in training data."
            )

        if self.label_column not in self.test.columns:
            raise ValueError(
                f"'{self.label_column}' not found in testing data."
            )

        return True

    # =====================================================
    # Prepare Text
    # =====================================================

    def prepare_text(self):

        self.X_train_text = (
            self.train[self.text_column]
            .fillna("")
            .astype(str)
        )

        self.X_test_text = (
            self.test[self.text_column]
            .fillna("")
            .astype(str)
        )

        self.y_train = self.train[
            self.label_column
        ]

        self.y_test = self.test[
            self.label_column
        ]

    # =====================================================
    # TF-IDF
    # =====================================================

    def run_tfidf(
        self,
        max_features=10000,
        ngram_range=(1, 2),
        min_df=2
    ):

        start = time.perf_counter()

        vectorizer = TfidfVectorizer(
            max_features=max_features,
            ngram_range=ngram_range,
            min_df=min_df
        )

        X_train = vectorizer.fit_transform(
            self.X_train_text
        )

        X_test = vectorizer.transform(
            self.X_test_text
        )

        elapsed = time.perf_counter() - start

        result = {
            "name": "TF-IDF",
            "vectorizer": vectorizer,
            "X_train": X_train,
            "X_test": X_test,
            "y_train": self.y_train,
            "y_test": self.y_test,
            "processing_time": elapsed
        }

        self.results["TF-IDF"] = result

        self.statistics.append({
            "Representation": "TF-IDF",
            "Training Documents": X_train.shape[0],
            "Testing Documents": X_test.shape[0],
            "Features": X_train.shape[1],
            "Training Non-Zero Values": X_train.nnz,
            "Testing Non-Zero Values": X_test.nnz,
            "Processing Time": elapsed
        })

        return result

    # =====================================================
    # Bag-of-Words
    # =====================================================

    def run_bow(
        self,
        max_features=10000,
        ngram_range=(1, 2),
        min_df=2
    ):

        start = time.perf_counter()

        vectorizer = CountVectorizer(
            max_features=max_features,
            ngram_range=ngram_range,
            min_df=min_df
        )

        X_train = vectorizer.fit_transform(
            self.X_train_text
        )

        X_test = vectorizer.transform(
            self.X_test_text
        )

        elapsed = time.perf_counter() - start

        result = {
            "name": "Bag-of-Words",
            "vectorizer": vectorizer,
            "X_train": X_train,
            "X_test": X_test,
            "y_train": self.y_train,
            "y_test": self.y_test,
            "processing_time": elapsed
        }

        self.results["Bag-of-Words"] = result

        self.statistics.append({
            "Representation": "Bag-of-Words",
            "Training Documents": X_train.shape[0],
            "Testing Documents": X_test.shape[0],
            "Features": X_train.shape[1],
            "Training Non-Zero Values": X_train.nnz,
            "Testing Non-Zero Values": X_test.nnz,
            "Processing Time": elapsed
        })

        return result

    # =====================================================
    # Run All
    # =====================================================

    def run(self):

        self.validate()

        self.prepare_text()

        self.run_tfidf()

        self.run_bow()

        return self.results

    # =====================================================
    # Statistics
    # =====================================================

    def get_statistics(self):

        return pd.DataFrame(
            self.statistics
        )

    # =====================================================
    # Get Result
    # =====================================================

    def get_result(
        self,
        representation
    ):

        if representation not in self.results:
            raise KeyError(
                f"Representation '{representation}' "
                f"has not been executed."
            )

        return self.results[representation]
    