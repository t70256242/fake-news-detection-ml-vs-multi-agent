
import json
from pathlib import Path
import numpy as np


class DatasetStatistics:

    @staticmethod
    def _json_converter(obj):

        if isinstance(obj, np.integer):
            return int(obj)

        if isinstance(obj, np.floating):
            return float(obj)

        if isinstance(obj, np.bool_):
            return bool(obj)

        raise TypeError(f"{type(obj)} is not JSON serializable")

    @staticmethod
    def save(statistics, path):

        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, "w", encoding="utf-8") as f:

            json.dump(
                statistics,
                f,
                indent=4,
                default=DatasetStatistics._json_converter
            )

        print(f"Statistics saved to {path}")