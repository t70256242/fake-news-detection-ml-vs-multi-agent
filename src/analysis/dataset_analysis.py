from src.analysis.vocabulary import VocabularyAnalyzer
from src.analysis.text_statistics import TextStatistics
from src.analysis.missing_values import MissingValueAnalyzer
from src.analysis.duplicates import DuplicateAnalyzer



class DatasetAnalysis:

    @staticmethod
    def analyse(df, name):

        stats = {}

        stats["Dataset"] = name
        stats["Records"] = len(df)

        stats["Vocabulary"] = VocabularyAnalyzer.vocabulary_size(df)

        stats["Lexical Diversity"] = VocabularyAnalyzer.lexical_diversity(df)

        stats.update(
            TextStatistics.summary(df)
        )

        stats["Reading Time (mins)"] = TextStatistics.reading_time(df)

        stats["Missing Values"] = MissingValueAnalyzer.total(df)

        stats["Duplicate Rows"] = DuplicateAnalyzer.count(df)

        return stats
