

from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class ExperimentArtifact:

    experiment_id: str

    experiment_directory: Path

    manifest_path: Path

    metrics_path: Path

    ranking_path: Path

    report_path: Path

    processed_directory: Path

    figures_directory: Path
