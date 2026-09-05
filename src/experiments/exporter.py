

from __future__ import annotations

from pathlib import Path

import pandas as pd


class ExperimentExporter:

    def __init__(self, output_directory):

        self.output_directory = Path(output_directory)

        self.output_directory.mkdir(
            parents=True,
            exist_ok=True
        )

    # --------------------------------------------------

    def save_dataframe(

            self,

            dataframe,

            filename

    ):

        path = self.output_directory / filename

        dataframe.to_csv(

            path,

            index=False

        )

        print(f"Saved {path}")

        return path

    # --------------------------------------------------

    def save_markdown(

            self,

            text,

            filename

    ):

        path = self.output_directory / filename

        path.write_text(

            text,

            encoding="utf-8"

        )

        print(f"Saved {path}")

        return path

    # --------------------------------------------------

    def save_json(

            self,

            dictionary,

            filename

    ):

        import json

        path = self.output_directory / filename

        with open(

                path,

                "w",

                encoding="utf-8"

        ) as f:

            json.dump(

                dictionary,

                f,

                indent=4,

                default=str

            )

        print(f"Saved {path}")

        return path

    # --------------------------------------------------

    def save_dataset(

            self,

            dataframe,

            filename

    ):

        path = self.output_directory / filename

        dataframe.to_parquet(

            path,

            index=False

        )

        print(f"Saved {path}")

        return path

    # --------------------------------------------------

    def figure_directory(self):

        directory = self.output_directory / "figures"

        directory.mkdir(

            exist_ok=True

        )

        return directory
    