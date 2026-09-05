

from datetime import datetime


class ExperimentRegistry:

    counter = 0

    @classmethod
    def next_id(

            cls,

            prefix="EXP"

    ):

        cls.counter += 1

        return (

            f"{prefix}_"

            f"{datetime.now():%Y%m%d}_"

            f"{cls.counter:03d}"

        )

    