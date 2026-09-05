

from __future__ import annotations

import nltk
from nltk.tokenize import word_tokenize


class Tokenizer:

    _punkt_ready = False

    @classmethod
    def _ensure_punkt(cls):

        if cls._punkt_ready:
            return

        try:
            nltk.data.find("tokenizers/punkt")

        except LookupError:

            nltk.download("punkt")

            # Required for newer NLTK versions
            try:
                nltk.download("punkt_tab")
            except Exception:
                pass

        cls._punkt_ready = True

    @classmethod
    def tokenize(
        cls,
        text: str,
        method: str = "nltk"
    ):


        if not text:
            return []

        method = method.lower()

        if method == "whitespace":
            return text.split()

        if method == "nltk":

            cls._ensure_punkt()

            return word_tokenize(text)

        raise ValueError(
            f"Unsupported tokenizer: '{method}'"
        )