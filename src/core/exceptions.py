

class FrameworkError(Exception):

    def __init__(self, message="Framework error occurred"):

        super().__init__(message)


# ==========================================================
# Configuration
# ==========================================================

class ConfigurationError(FrameworkError):
    """Configuration is invalid."""


# ==========================================================
# Dataset
# ==========================================================

class DatasetError(FrameworkError):
    """Dataset loading or validation failed."""


class DatasetValidationError(DatasetError):
    """Dataset failed validation."""


class DatasetSplitError(DatasetError):
    """Dataset splitting failed."""


# ==========================================================
# Preprocessing
# ==========================================================

class PipelineError(FrameworkError):
    """Pipeline execution failed."""


class CleaningError(PipelineError):
    """Cleaning failed."""


class TokenizationError(PipelineError):
    """Tokenization failed."""


class LemmatizationError(PipelineError):
    """Lemmatization failed."""


# ==========================================================
# Feature Engineering
# ==========================================================

class FeatureError(FrameworkError):
    """Feature engineering failed."""


class VectorizationError(FeatureError):
    """Vectorization failed."""


class EmbeddingError(FeatureError):
    """Embedding generation failed."""


# ==========================================================
# Models
# ==========================================================

class ModelError(FrameworkError):
    """Model training failed."""


class TrainingError(ModelError):
    """Training failed."""


class PredictionError(ModelError):
    """Prediction failed."""


# ==========================================================
# Evaluation
# ==========================================================

class EvaluationError(FrameworkError):
    """Evaluation failed."""


class RankingError(EvaluationError):
    """Ranking failed."""


class MetricsError(EvaluationError):
    """Metric calculation failed."""


# ==========================================================
# Reporting
# ==========================================================

class ReportError(FrameworkError):
    """Report generation failed."""


class PlotError(FrameworkError):
    """Figure generation failed."""


class ManifestError(FrameworkError):
    """Manifest generation failed."""


class ExportError(FrameworkError):
    """Export failed."""


# ==========================================================
# Experiment Lifecycle
# ==========================================================

class ExperimentError(FrameworkError):
    """Experiment execution failed."""


class StageExecutionError(ExperimentError):
    """A lifecycle stage failed."""