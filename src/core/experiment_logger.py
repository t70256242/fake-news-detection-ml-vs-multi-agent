
from __future__ import annotations


from pathlib import Path
from datetime import datetime

import logging


class ExperimentLogger:

    def __init__(
        self,
        experiment_name: str,
        log_directory="logs",
        level=logging.INFO
    ):

        self.experiment_name = experiment_name

        self.log_directory = Path(log_directory)

        self.log_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        log_file = (
            self.log_directory /
            f"{experiment_name.lower().replace(' ', '_')}.log"
        )

        logger_name = f"Framework.{experiment_name}"

        self.logger = logging.getLogger(logger_name)

        self.logger.setLevel(level)

        # Prevent duplicate handlers
        if not self.logger.handlers:

            formatter = logging.Formatter(

                "[%(asctime)s] "

                "[%(levelname)s] "

                "%(message)s",

                "%Y-%m-%d %H:%M:%S"

            )

            # Console Handler
            console_handler = logging.StreamHandler()

            console_handler.setFormatter(formatter)

            self.logger.addHandler(console_handler)

            # File Handler
            file_handler = logging.FileHandler(
                log_file,
                encoding="utf-8"
            )

            file_handler.setFormatter(formatter)

            self.logger.addHandler(file_handler)

    # ======================================================
    # Standard Logging
    # ======================================================

    def info(self, message):

        self.logger.info(message)

    def warning(self, message):

        self.logger.warning(message)

    def error(self, message):

        self.logger.error(message)

    def debug(self, message):

        self.logger.debug(message)

    def critical(self, message):

        self.logger.critical(message)

    # ======================================================
    # Experiment Lifecycle
    # ======================================================

    def experiment_started(self, experiment):

        self.info("=" * 70)

        self.info(f"Experiment Started : {experiment}")

        self.info(f"Timestamp          : {datetime.now()}")

        self.info("=" * 70)

    def experiment_completed(
        self,
        experiment,
        duration
    ):

        self.info("=" * 70)

        self.info(f"Experiment Completed : {experiment}")

        self.info(f"Duration             : {duration:.2f} seconds")

        self.info("=" * 70)

    # ======================================================
    # Stage Logging
    # ======================================================

    def stage_started(self, stage):

        self.info(f"Starting Stage -> {stage}")

    def stage_completed(
        self,
        stage,
        duration
    ):

        self.info(

            f"Completed Stage -> "

            f"{stage} "

            f"({duration:.2f} sec)"

        )

    # ======================================================
    # Exception Logging
    # ======================================================

    def exception(
        self,
        stage,
        exception
    ):

        self.logger.exception(

            f"Exception during "

            f"{stage}: "

            f"{exception}"

        )

    # ======================================================
    # Separator
    # ======================================================

    def separator(self):

        self.info("-" * 70)

    # ======================================================
    # Blank Line
    # ======================================================

    def blank(self):

        self.info("")
