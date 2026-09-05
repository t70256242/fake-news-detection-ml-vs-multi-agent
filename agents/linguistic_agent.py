class LinguisticAgent:

    def analyze(self, text):

        words = text.split()

        word_count = len(words)

        uppercase = sum(
            1 for c in text if c.isupper()
        )

        letters = sum(
            1 for c in text if c.isalpha()
        )

        uppercase_ratio = (
            uppercase / letters
            if letters else 0
        )

        exclamation_count = text.count("!")

        return {
            "agent": "linguistic",
            "word_count": word_count,
            "uppercase_ratio": uppercase_ratio,
            "exclamation_count": exclamation_count
        }
    