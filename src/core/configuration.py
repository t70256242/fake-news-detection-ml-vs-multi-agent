

from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Optional

from src.core.exceptions import ConfigurationError


# ==========================================================
# Base Configuration
# ==========================================================

@dataclass
class BaseConfiguration:

    experiment_name: str

    random_state: int = 42

    output_directory: str = "reports"

    overwrite: bool = False

    verbose: bool = True

    def validate(self):

        if self.random_state < 0:

            raise ConfigurationError(
                "random_state must be >= 0."
            )

    def to_dict(self):

        return asdict(self)

    def save(self, path):

        path = Path(path)

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(path, "w", encoding="utf-8") as f:

            json.dump(
                self.to_dict(),
                f,
                indent=4
            )

    @classmethod
    def load(cls, path):

        path = Path(path)

        if not path.exists():

            raise ConfigurationError(
                f"Configuration file not found: {path}"
            )

        with open(path, "r", encoding="utf-8") as f:

            data = json.load(f)

        return cls(**data)


# ==========================================================
# Dataset Configuration
# ==========================================================

@dataclass
class DatasetConfiguration(BaseConfiguration):

    dataset_path: str = ""

    text_column: str = "text"

    label_column: str = "label"

    train_size: float = 0.8

    test_size: float = 0.2

    def validate(self):

        super().validate()

        if not Path(self.dataset_path).exists():

            raise ConfigurationError(
                f"Dataset not found: {self.dataset_path}"
            )

        if abs(
            self.train_size +
            self.test_size - 1.0
        ) > 1e-6:

            raise ConfigurationError(
                "Train size + test size must equal 1."
            )


# ==========================================================
# Preprocessing Configuration
# ==========================================================

@dataclass
class PreprocessingConfiguration(BaseConfiguration):

    lowercase: bool = True

    remove_html: bool = True

    remove_urls: bool = True

    remove_punctuation: bool = True

    remove_numbers: bool = False

    remove_stopwords: bool = True

    stemming: bool = False

    lemmatization: bool = True

    minimum_length: int = 2

    def validate(self):

        super().validate()

        if self.minimum_length < 1:

            raise ConfigurationError(
                "minimum_length must be positive."
            )

        if self.stemming and self.lemmatization:

            raise ConfigurationError(
                "Choose either stemming OR lemmatization."
            )


# ==========================================================
# Feature Engineering Configuration
# ==========================================================

@dataclass
class FeatureConfiguration(BaseConfiguration):

    method: str = "tfidf"

    max_features: int = 5000

    ngram_min: int = 1

    ngram_max: int = 2

    embedding_model: Optional[str] = None

    def validate(self):

        super().validate()

        if self.max_features <= 0:

            raise ConfigurationError(
                "max_features must be greater than zero."
            )

        if self.ngram_min > self.ngram_max:

            raise ConfigurationError(
                "Invalid n-gram range."
            )


# ==========================================================
# Model Configuration
# ==========================================================

@dataclass
class ModelConfiguration(BaseConfiguration):

    model_name: str = "Logistic Regression"

    cross_validation_folds: int = 5

    probability: bool = True

    def validate(self):

        super().validate()

        if self.cross_validation_folds < 2:

            raise ConfigurationError(
                "Cross-validation requires at least 2 folds."
            )


# ==========================================================
# Multi-Agent Configuration
# ==========================================================

@dataclass
class AgentConfiguration(BaseConfiguration):

    number_of_agents: int = 5

    coordinator_agent: str = "Coordinator"

    reasoning_agent: str = "Reasoning"

    verification_agent: str = "Verification"

    enable_memory: bool = True

    enable_rag: bool = True

    def validate(self):

        super().validate()

        if self.number_of_agents < 2:

            raise ConfigurationError(
                "At least two agents are required."
            )


# ==========================================================
# Evaluation Configuration
# ==========================================================

@dataclass
class EvaluationConfiguration(BaseConfiguration):

    calculate_auc: bool = True

    calculate_mcc: bool = True

    save_confusion_matrix: bool = True

    save_roc_curve: bool = True

    save_precision_recall_curve: bool = True

    def validate(self):

        super().validate()
        