

import json
from datetime import datetime
from pathlib import Path


class ExperimentManifest:

    @staticmethod
    def create(

            experiment_id,

            experiment_type,

            outputs,

            configuration

    ):

        return {

            "experiment": {

                "id": experiment_id,

                "type": experiment_type,

                "created": datetime.now().isoformat()

            },

            "configuration": configuration,

            "outputs": outputs

        }

    @staticmethod
    def save(manifest, path):

        path = Path(path)

        path.parent.mkdir(

            parents=True,

            exist_ok=True

        )

        with open(

                path,

                "w",

                encoding="utf-8"

        ) as f:

            json.dump(

                manifest,

                f,

                indent=4,

                default=str

            )

        print(f"Manifest saved to {path}")

        