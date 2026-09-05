

from __future__ import annotations

import traceback
from abc import ABC, abstractmethod
from datetime import datetime
from pathlib import Path
from uuid import uuid4

from src.core.enums import (
    ExperimentStatus,
    StageStatus
)

from src.core.configuration import BaseConfiguration
from src.core.experiment_logger import ExperimentLogger
from src.core.exceptions import (
    ExperimentError,
    StageExecutionError,
)


class BaseExperiment(ABC):

    STAGES = [

        "prepare",

        "load",

        "run",

        "evaluate",

        "rank",

        "visualise",

        "generate_report",

        "generate_manifest",

        "export"

    ]

    # =====================================================

    def __init__(
        self,
        configuration: BaseConfiguration,
    ):

        configuration.validate()

        self.configuration = configuration

        self.name = configuration.experiment_name

        self.id = f"EXP-{uuid4().hex[:8].upper()}"

        self.status = ExperimentStatus.INITIALIZED

        self.started = None

        self.finished = None

        self.history = []

        self.results = None

        self.ranked_results = None

        self.report = None

        self.manifest = None

        self.error = None

        self.logger = ExperimentLogger(
            self.name
        )

        self.output_directory = Path(
            configuration.output_directory
        )

        self.output_directory.mkdir(
            parents=True,
            exist_ok=True
        )

    # =====================================================
    # Template Method
    # =====================================================

    def execute(self):

        self.started = datetime.now()

        self.status = ExperimentStatus.RUNNING

        self.logger.experiment_started(
            self.name
        )

        try:

            for stage in self.STAGES:

                self._execute_stage(stage)

            self.status = ExperimentStatus.COMPLETED

        except Exception as e:

            self.status = ExperimentStatus.FAILED

            self.error = {

                "stage": stage,

                "exception": type(e).__name__,

                "message": str(e),

                "traceback": traceback.format_exc()

            }

            self.logger.exception(
                stage,
                e
            )

            raise StageExecutionError(

                f"Experiment '{self.name}' "

                f"failed during '{stage}'."

            ) from e

        finally:

            self.finished = datetime.now()

            self.logger.experiment_completed(

                self.name,

                self.duration()

            )

        return self.results

    # =====================================================

    def _execute_stage(self, stage):

        self.logger.stage_started(stage)

        start = datetime.now()

        getattr(
            self,
            stage
        )()

        end = datetime.now()

        duration = (

            end -

            start

        ).total_seconds()

        self.history.append({

            "stage": stage,

            "status": StageStatus.COMPLETED.name,

            "started": start.isoformat(),

            "finished": end.isoformat(),

            "duration": duration

        })

        self.logger.stage_completed(

            stage,

            duration

        )

    # =====================================================
    # Hooks
    # =====================================================

    def prepare(self):
        """
        Optional.
        """
        pass

    def load(self):
        """
        Optional.
        """
        pass

    @abstractmethod
    def run(self):
        """
        Must be implemented.
        """
        raise NotImplementedError

    @abstractmethod
    def evaluate(self):
        """
        Must be implemented.
        """
        raise NotImplementedError

    @abstractmethod
    def rank(self):
        """
        Must be implemented.
        """
        raise NotImplementedError

    def visualise(self):
        """
        Optional.
        """
        pass

    def generate_report(self):
        """
        Optional.
        """
        pass

    def generate_manifest(self):
        """
        Optional.
        """
        pass

    def export(self):
        """
        Optional.
        """
        pass

    # =====================================================
    # Utilities
    # =====================================================

    def duration(self):

        if self.started is None:

            return 0

        if self.finished is None:

            return (

                datetime.now()

                - self.started

            ).total_seconds()

        return (

            self.finished

            - self.started

        ).total_seconds()

    def summary(self):

        return {

            "experiment_id": self.id,

            "experiment_name": self.name,

            "status": self.status.name,

            "started": (

                self.started.isoformat()

                if self.started

                else None

            ),

            "finished": (

                self.finished.isoformat()

                if self.finished

                else None

            ),

            "duration": self.duration(),

            "history": self.history,

            "error": self.error

        }

    # =====================================================
    # Convenience Properties
    # =====================================================

    @property
    def succeeded(self):

        return self.status == ExperimentStatus.COMPLETED

    @property
    def failed(self):

        return self.status == ExperimentStatus.FAILED
