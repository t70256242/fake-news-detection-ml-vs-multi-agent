class MissingValueAnalyzer:

    @staticmethod
    def summary(df):

        return df.isnull().sum()

    @staticmethod
    def total(df):

        return int(df.isnull().sum().sum())

    @staticmethod
    def percentage(df):

        return round(
            (df.isnull().sum()/len(df))*100,
            2
        )
    