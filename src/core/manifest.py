

from __future__ import annotations

import platform
from datetime import datetime

import pandas as pd
import numpy as np

try:
    import spacy
    SPACY_VERSION = spacy.__version__
except ImportError:
    SPACY_VERSION = "Not Installed"


from .exporter import Exporter


class ExperimentManifest:


    def __init__(self):

        self.manifest = {}

    # =====================================================
    # Create Manifest
    # =====================================================

    def create(
            self,
            dataset_name,
            dataset_records,
            train_records,
            test_records,
            best_pipeline,
            ranking_weights,
            outputs,
            version="1.0"
    ):

        self.manifest = {

            "experiment": "Preprocessing",

            "version": version,

            "timestamp": datetime.now().isoformat(),

            "dataset": {

                "name": dataset_name,

                "records": dataset_records,

                "train_records": train_records,

                "test_records": test_records

            },

            "selected_pipeline": {

                "name": best_pipeline.pipeline_name,

                "score": best_pipeline.score,

                "configuration":
                    best_pipeline.evaluation.configuration

            },

            "ranking": {

                "weights": ranking_weights

            },

            "environment": {

                "python": platform.python_version(),

                "pandas": pd.__version__,

                "numpy": np.__version__,

                "spacy": SPACY_VERSION

            },

            "outputs": outputs,

            "provenance": {

                "framework": "Single vs Multi-Agent Fake News Detection",

                "author": "MSc Project"

            }

        }

        return self.manifest

    # =====================================================
    # Save
    # =====================================================

    def save(
            self,
            path
    ):

        Exporter.save_json(

            self.manifest,

            path

        )

    # =====================================================
    # Load
    # =====================================================

    @staticmethod
    def load(path):

        return Exporter.load_json(path)

    # =====================================================
    # Update
    # =====================================================

    def update(
            self,
            key,
            value
    ):

        self.manifest[key] = value

    # =====================================================
    # Get
    # =====================================================

    def get(self):

        return self.manifest
    