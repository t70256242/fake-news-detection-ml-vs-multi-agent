

from __future__ import annotations

import json
import pickle

from pathlib import Path
from datetime import datetime

import numpy as np
import pandas as pd


class Exporter:

    # ======================================================
    # Directories
    # ======================================================

    @staticmethod
    def create_directory(path):

        path = Path(path)

        path.mkdir(

            parents=True,

            exist_ok=True

        )

        return path

    # ======================================================
    # Timestamp
    # ======================================================

    @staticmethod
    def timestamp():

        return datetime.now().strftime(

            "%Y-%m-%d %H:%M:%S"

        )

    # ======================================================
    # JSON
    # ======================================================

    @staticmethod
    def save_json(

            data,

            path

    ):

        path = Path(path)

        Exporter.create_directory(

            path.parent

        )

        with open(

                path,

                "w",

                encoding="utf8"

        ) as f:

            json.dump(

                data,

                f,

                indent=4,

                default=str

            )

        print(f"Saved {path}")

    @staticmethod
    def load_json(path):

        path = Path(path)

        with open(

                path,

                "r",

                encoding="utf8"

        ) as f:

            return json.load(f)

    # ======================================================
    # CSV
    # ======================================================

    @staticmethod
    def save_csv(

            dataframe,

            path,

            index=False

    ):

        path = Path(path)

        Exporter.create_directory(

            path.parent

        )

        dataframe.to_csv(

            path,

            index=index

        )

        print(f"Saved {path}")

    # ======================================================
    # DataFrame Alias
    # ======================================================

    @staticmethod
    def save_dataframe(

            dataframe,

            path,

            index=False

    ):

        Exporter.save_csv(

            dataframe,

            path,

            index

        )

    # ======================================================
    # Markdown
    # ======================================================

    @staticmethod
    def save_markdown(

            text,

            path

    ):

        path = Path(path)

        Exporter.create_directory(

            path.parent

        )

        with open(

                path,

                "w",

                encoding="utf8"

        ) as f:

            f.write(text)

        print(f"Saved {path}")

    # ======================================================
    # Plain Text
    # ======================================================

    @staticmethod
    def save_text(

            text,

            path

    ):

        path = Path(path)

        Exporter.create_directory(

            path.parent

        )

        with open(

                path,

                "w",

                encoding="utf8"

        ) as f:

            f.write(text)

        print(f"Saved {path}")

    # ======================================================
    # Pickle
    # ======================================================

    @staticmethod
    def save_pickle(

            obj,

            path

    ):

        path = Path(path)

        Exporter.create_directory(

            path.parent

        )

        with open(

                path,

                "wb"

        ) as f:

            pickle.dump(

                obj,

                f

            )

        print(f"Saved {path}")

    @staticmethod
    def load_pickle(path):

        path = Path(path)

        with open(

                path,

                "rb"

        ) as f:

            return pickle.load(f)

    # ======================================================
    # NumPy
    # ======================================================

    @staticmethod
    def save_numpy(

            array,

            path

    ):

        path = Path(path)

        Exporter.create_directory(

            path.parent

        )

        np.save(

            path,

            array

        )

        print(f"Saved {path}")

    @staticmethod
    def load_numpy(path):

        return np.load(

            path,

            allow_pickle=True

        )

    # ======================================================
    # Figure
    # ======================================================

    @staticmethod
    def save_figure(

            figure,

            path,

            dpi=300

    ):

        path = Path(path)

        Exporter.create_directory(

            path.parent

        )

        figure.tight_layout()

        figure.savefig(

            path,

            dpi=dpi,

            bbox_inches="tight"

        )

        print(f"Saved {path}")

    # ======================================================
    # YAML (optional)
    # ======================================================

    @staticmethod
    def save_yaml(

            data,

            path

    ):

        try:

            import yaml

        except ImportError:

            raise ImportError(

                "Install PyYAML first:\n"

                "pip install pyyaml"

            )

        path = Path(path)

        Exporter.create_directory(

            path.parent

        )

        with open(

                path,

                "w",

                encoding="utf8"

        ) as f:

            yaml.dump(

                data,

                f,

                sort_keys=False

            )

        print(f"Saved {path}")
        