import pandas as pd


class DatasetComparison:

    def __init__(self):

        self.results = []

    def add_result(self, result):

        self.results.append(result)

    def dataframe(self):

        return pd.DataFrame(self.results)

    def save(self, path):

        df = self.dataframe()

        df.to_csv(path, index=False)

        print(f"Comparison saved to {path}")
        