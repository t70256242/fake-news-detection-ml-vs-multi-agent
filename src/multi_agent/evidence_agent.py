import re


class EvidenceAgent:

    def analyze(self, text):

        urls = re.findall(
            r"https?://\S+|www\.\S+",
            text
        )

        words = text.split()

        suspicious_terms = [
            "breaking",
            "shocking",
            "urgent",
            "exclusive",
            "you won't believe",
            "must see"
        ]

        text_lower = text.lower()

        matched_terms = [
            term
            for term in suspicious_terms
            if term in text_lower
        ]

        return {
            "agent": "evidence",
            "url_count": len(urls),
            "has_url": len(urls) > 0,
            "suspicious_terms": matched_terms,
            "suspicious_term_count": len(matched_terms)
        }
    