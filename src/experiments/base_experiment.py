

from __future__ import annotations

import traceback

import time

from abc import ABC, abstractmethod

from pathlib import Path


class BaseExperiment(ABC):


    STAGES = (

        "load",

        "validate",

        "execute",

        "evaluate",

        "rank",

        "report",

        "export",

        "manifest"

    )

    def __init__(

            self,

            output_directory

    ):

        self.output_directory = Path(output_directory)

        self.output_directory.mkdir(

            parents=True,

            exist_ok=True

        )

        self.execution_time = 0.0

        self.stage_times = {}

    # ---------------------------------------------------------
    # Execute Experiment
    # ---------------------------------------------------------


    def run(self):

        print()

        print("=" * 70)

        print(self.__class__.__name__)

        print("=" * 70)

        self.status = "Running"

        experiment_start = time.perf_counter()

        try:

            for stage in self.STAGES:
                self._run_stage(stage)

            self.status = "Completed"

        except Exception as e:

            self.status = "Failed"

            self.error = str(e)

            print()

            print("=" * 70)

            print("EXPERIMENT FAILED")

            print("=" * 70)

            print()

            print(f"Stage : {self.current_stage}")

            print()

            print(str(e))

            print()

            traceback.print_exc()

        finally:

            self.execution_time = (

                    time.perf_counter()

                    - experiment_start

            )

            print()

            print("=" * 70)

            print(f"Status : {self.status}")

            print(f"Time   : {self.execution_time:.2f} sec")

            print("=" * 70)

    # ---------------------------------------------------------
    # Execute One Stage
    # ---------------------------------------------------------



    def _run_stage(

            self,

            stage

    ):

        self.current_stage = stage

        print()

        print("-" * 70)

        print(stage.upper())

        print("-" * 70)

        start = time.perf_counter()

        getattr(

            self,

            stage

        )()

        elapsed = (

                time.perf_counter()

                - start

        )

        self.stage_times[stage] = elapsed

        print(

            f"Completed in "

            f"{elapsed:.2f} seconds"

        )

    # ---------------------------------------------------------
    # Summary
    # ---------------------------------------------------------

    def summary(self):

        print()

        print("=" * 70)

        print("EXPERIMENT SUMMARY")

        print("=" * 70)

        print()

        print(f"Status : {self.status}")

        print()

        for stage, seconds in self.stage_times.items():
            print(

                f"{stage:<15}"

                f"{seconds:>10.2f} sec"

            )

        print()

        print(

            f"{'TOTAL':<15}"

            f"{self.execution_time:>10.2f} sec"

        )

        if self.error:
            print()

            print("Error")

            print(self.error)

    # =========================================================
    # Abstract Methods
    # =========================================================

    @abstractmethod
    def load(self):
        pass

    @abstractmethod
    def validate(self):
        pass

    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def evaluate(self):
        pass

    @abstractmethod
    def rank(self):
        pass

    @abstractmethod
    def report(self):
        pass

    @abstractmethod
    def export(self):
        pass

    @abstractmethod
    def manifest(self):
        pass