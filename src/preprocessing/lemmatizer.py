

from __future__ import annotations

import spacy

from config import LANGUAGE_MODEL


class Lemmatizer:


    _nlp = None

    @classmethod
    def _load_model(cls):


        if cls._nlp is None:

            try:

                cls._nlp = spacy.load(
                    LANGUAGE_MODEL,
                    disable=["parser", "ner"]
                )

            except OSError as e:

                raise RuntimeError(
                    f"spaCy model '{LANGUAGE_MODEL}' is not installed.\n"
                    "Run:\n"
                    "python -m spacy download en_core_web_sm"
                ) from e

        return cls._nlp

    @classmethod
    def lemmatize(cls, tokens):


        if not tokens:
            return []

        nlp = cls._load_model()

        doc = nlp(" ".join(tokens))

        return [

            token.lemma_

            for token in doc

        ]
    