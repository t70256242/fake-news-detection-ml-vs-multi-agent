import pandas as pd


class TextStatistics:

    @staticmethod
    def article_lengths(df,
                        text_column="text"):

        return df[text_column].astype(str).str.split().apply(len)

    @staticmethod
    def summary(df,
                text_column="text"):

        lengths = TextStatistics.article_lengths(
            df,
            text_column
        )

        return {

            "Minimum": lengths.min(),

            "Maximum": lengths.max(),

            "Average": round(lengths.mean(),2),

            "Median": round(lengths.median(),2),

            "Std": round(lengths.std(),2)

        }

    @staticmethod
    def reading_time(df,
                     text_column="text"):

        lengths = TextStatistics.article_lengths(
            df,
            text_column
        )

        return round(lengths.mean()/200, 2)
    