import pandas as pd


class DataLoader:

    @staticmethod
    def load_csv(path):

        try:
            df = pd.read_csv(path)

            print(f"Dataset loaded successfully.")

            print(f"Shape: {df.shape}")

            return df

        except FileNotFoundError:

            raise FileNotFoundError(f"Dataset not found: {path}")

        except Exception as e:

            raise Exception(e)
        