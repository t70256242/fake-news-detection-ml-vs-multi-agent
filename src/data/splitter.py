from sklearn.model_selection import train_test_split


class DatasetSplitter:

    @staticmethod
    def split(
        df,
        text_column,
        label_column,
        test_size=0.2,
        random_state=42
    ):

        X = df[text_column]

        y = df[label_column]

        return train_test_split(
            X,
            y,
            test_size=test_size,
            random_state=random_state,
            stratify=y
        )
