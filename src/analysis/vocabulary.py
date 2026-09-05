from collections import Counter


class VocabularyAnalyzer:

    @staticmethod
    def vocabulary_size(df, text_column="text"):

        vocabulary = set()

        for article in df[text_column].astype(str):

            vocabulary.update(article.lower().split())

        return len(vocabulary)

    @staticmethod
    def most_common_words(df,
                          text_column="text",
                          top_n=20):

        counter = Counter()

        for article in df[text_column].astype(str):

            counter.update(article.lower().split())

        return counter.most_common(top_n)

    @staticmethod
    def lexical_diversity(df,
                          text_column="text"):

        total_words = 0

        unique_words = set()

        for article in df[text_column].astype(str):

            words = article.lower().split()

            total_words += len(words)

            unique_words.update(words)

        return round(
            len(unique_words) / total_words,
            4
        )
