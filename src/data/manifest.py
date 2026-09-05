import json
from pathlib import Path
from datetime import datetime


class DatasetManifest:

    @staticmethod
    def create(
        dataset_name,
        version,
        train_size,
        test_size,
        random_state,
        statistics,
        files,
        notebook,
        stage="",

        lowercase=False,
        remove_html=False,
        remove_stopwords=False,
        stemming=False,
        lemmatization=False,
    ):

        return {

            "dataset": dataset_name,

            "version": version,

            "generated_at": datetime.now().isoformat(),

            "split": {

                "train_size": train_size,
                "test_size": test_size,
                "random_state": random_state

            },

            "experiment": {

                # "stage": "Dataset Exploration",
                #
                # "notebook": "02_dataset_exploration.ipynb"

                "stage": stage,

                "notebook": notebook,

            },

            "preprocessing": {
                "lowercase": lowercase,
                "remove_html": remove_html,
                "remove_stopwords": remove_stopwords,
                "stemming": stemming,
                "lemmatization": lemmatization
            },

            "statistics": statistics,

            "files": files

        }

    @staticmethod
    def save(manifest, path):

        path = Path(path)

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(path, "w", encoding="utf-8") as f:

            json.dump(
                manifest,
                f,
                indent=4,
                default=str
            )

        print(f"Manifest saved to {path}")

    @staticmethod
    def load(path):

        path = Path(path)

        with open(path, "r", encoding="utf-8") as f:

            return json.load(f)
