

from __future__ import annotations

import nltk
from nltk.corpus import stopwords


class StopwordRemover:


    _stopwords = None

    @classmethod
    def _load_stopwords(cls):


        if cls._stopwords is None:

            try:

                cls._stopwords = set(
                    stopwords.words("english")
                )

            except LookupError:

                nltk.download("stopwords")

                cls._stopwords = set(
                    stopwords.words("english")
                )

        return cls._stopwords

    @classmethod
    def remove(
        cls,
        tokens,
        additional_stopwords=None,
        keep_words=None
    ):


        if not tokens:
            return []

        stopword_set = cls._load_stopwords().copy()

        if additional_stopwords:

            stopword_set.update(additional_stopwords)

        if keep_words:

            stopword_set.difference_update(keep_words)

        return [

            token

            for token in tokens

            if token.lower() not in stopword_set

        ]

    @classmethod
    def size(cls):


        return len(cls._load_stopwords())
