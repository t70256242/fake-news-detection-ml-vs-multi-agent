from pathlib import Path


class DatasetSaver:

    @staticmethod
    def save_csv(df, path):

        path = Path(path)

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        df.to_csv(
            path,
            index=False
        )

        print(f"Saved to {path}")
