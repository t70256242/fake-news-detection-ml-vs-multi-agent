class EvidenceAgent:

    def analyze(self, text):

        words = text.split()

        word_count = len(words)

        has_url = "http://" in text.lower() or \
                  "https://" in text.lower()

        has_exclamation = "!" in text

        has_question = "?" in text

        has_numbers = any(
            character.isdigit()
            for character in text
        )

        evidence_score = 0.0

        if has_url:
            evidence_score += 0.25

        if word_count >= 100:
            evidence_score += 0.25

        if has_numbers:
            evidence_score += 0.25

        if not has_exclamation:
            evidence_score += 0.25

        return {
            "agent": "evidence",
            "word_count": word_count,
            "has_url": has_url,
            "has_exclamation": has_exclamation,
            "has_question": has_question,
            "has_numbers": has_numbers,
            "evidence_score": evidence_score
        }
    