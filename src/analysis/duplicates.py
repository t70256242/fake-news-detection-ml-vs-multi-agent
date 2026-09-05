class DuplicateAnalyzer:

    @staticmethod
    def count(df):

        return int(df.duplicated().sum())

    @staticmethod
    def percentage(df):

        return round(

            df.duplicated().sum()

            /

            len(df)

            *

            100,

            2

        )
    