from pathlib import Path
import pandas as pd


class DatasetAnalyzer:

    def __init__(self, dataframe: pd.DataFrame, dataset_name: str):

        self.df = dataframe
        self.dataset_name = dataset_name

    def basic_statistics(self):

        stats = {}

        stats["Dataset"] = self.dataset_name

        stats["Rows"] = len(self.df)

        stats["Columns"] = len(self.df.columns)

        stats["Missing Values"] = int(self.df.isnull().sum().sum())

        stats["Duplicate Rows"] = int(self.df.duplicated().sum())

        return stats

    def class_distribution(self, label_column):

        counts = self.df[label_column].value_counts()

        return counts.to_dict()

    def average_article_length(self, text_column):

        lengths = self.df[text_column].astype(str).apply(len)

        return round(lengths.mean(), 2)

    def vocabulary_size(self, text_column):

        vocab = set()

        for article in self.df[text_column]:

            vocab.update(str(article).lower().split())

        return len(vocab)
    