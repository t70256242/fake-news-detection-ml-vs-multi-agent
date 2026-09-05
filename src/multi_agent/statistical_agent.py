import re


class StatisticalAgent:

    def analyze(self, text):

        words = text.split()

        word_count = len(words)

        character_count = len(text)

        unique_words = len(
            set(
                word.lower()
                for word in words
            )
        )

        average_word_length = (
            sum(
                len(word)
                for word in words
            ) / word_count
            if word_count
            else 0
        )

        digit_count = sum(
            1 for c in text
            if c.isdigit()
        )

        punctuation_count = sum(
            1 for c in text
            if not c.isalnum() and not c.isspace()
        )

        return {
            "agent": "statistical",
            "word_count": word_count,
            "character_count": character_count,
            "unique_words": unique_words,
            "average_word_length": average_word_length,
            "digit_count": digit_count,
            "punctuation_count": punctuation_count
        }
    