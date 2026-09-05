import json
from pathlib import Path
from datetime import datetime


class Metadata:

    @staticmethod
    def create():

        return {

            "dataset": "Kaggle (ISOT Mirror)",

            "generated": datetime.now().isoformat(),

            "train_size": 0.80,

            "test_size": 0.20,

            "random_state": 42,

            "text_column": "text",

            "label_column": "label"

        }

    @staticmethod
    def save(metadata, path):

        path = Path(path)

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(path, "w", encoding="utf-8") as f:

            json.dump(
                metadata,
                f,
                indent=4
            )

        print(f"Metadata saved to {path}")
        