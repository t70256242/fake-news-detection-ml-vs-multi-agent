class StatisticalAgent:

    def analyze(self, text):

        words = text.split()

        word_count = len(words)

        character_count = len(text)

        unique_words = len(
            set(word.lower() for word in words)
        )

        lexical_diversity = (
            unique_words / word_count
            if word_count else 0
        )

        average_word_length = (
            sum(len(word) for word in words) / word_count
            if word_count else 0
        )

        return {
            "agent": "statistical",
            "word_count": word_count,
            "character_count": character_count,
            "unique_words": unique_words,
            "lexical_diversity": lexical_diversity,
            "average_word_length": average_word_length
        }
    