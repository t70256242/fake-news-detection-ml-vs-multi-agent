

from __future__ import annotations

import time
from dataclasses import dataclass
from typing import List

from .cleaner import Cleaner
from .tokenizer import Tokenizer
from .stopwords import StopwordRemover
from .stemmer import Stemmer
from .lemmatizer import Lemmatizer


# ==========================================================
# Processing Result
# ==========================================================

@dataclass(slots=True)
class ProcessingResult:
    """
    Result produced by one preprocessing pipeline.
    """

    pipeline: str

    original_text: str

    processed_text: str

    tokens: List[str]

    token_count: int

    processing_time: float


# ==========================================================
# Preprocessing Pipeline
# ==========================================================

class PreprocessingPipeline:

    def __init__(self, configuration):

        self.configuration = configuration

    # ------------------------------------------------------

    def process(
        self,
        text: str
    ) -> ProcessingResult:

        start = time.perf_counter()

        original_text = text

        # --------------------------
        # Cleaning
        # --------------------------

        if self.configuration.lowercase:
            text = Cleaner.lowercase(text)

        if self.configuration.remove_html:
            text = Cleaner.remove_html(text)

        if self.configuration.remove_urls:
            text = Cleaner.remove_urls(text)

        if self.configuration.remove_emails:
            text = Cleaner.remove_emails(text)

        if self.configuration.remove_numbers:
            text = Cleaner.remove_numbers(text)

        if self.configuration.remove_punctuation:
            text = Cleaner.remove_punctuation(text)

        if self.configuration.remove_extra_whitespace:
            text = Cleaner.normalize_whitespace(text)

        # --------------------------
        # Tokenisation
        # --------------------------

        tokens = Tokenizer.tokenize(text)

        # --------------------------
        # Stopwords
        # --------------------------

        if self.configuration.remove_stopwords:

            tokens = StopwordRemover.remove(

                tokens,

                keep_words=getattr(
                    self.configuration,
                    "keep_words",
                    None
                )

            )

        # --------------------------
        # Stemming
        # --------------------------

        if self.configuration.stemming:

            tokens = Stemmer.stem(tokens)

        # --------------------------
        # Lemmatization
        # --------------------------

        if self.configuration.lemmatization:

            tokens = Lemmatizer.lemmatize(tokens)

        processed_text = " ".join(tokens)

        elapsed = time.perf_counter() - start

        return ProcessingResult(

            pipeline=self.configuration.name,

            original_text=original_text,

            processed_text=processed_text,

            tokens=tokens,

            token_count=len(tokens),

            processing_time=elapsed

        )

    def process_many(self, texts):

        batch_start = time.perf_counter()

        # Clean and tokenize first
        cleaned_texts = []
        token_lists = []

        for text in texts:

            # Start with the original text
            cleaned = str(text)

            # Apply cleaning steps
            if self.configuration.lowercase:
                cleaned = Cleaner.lowercase(cleaned)

            if self.configuration.remove_html:
                cleaned = Cleaner.remove_html(cleaned)

            if self.configuration.remove_urls:
                cleaned = Cleaner.remove_urls(cleaned)

            if self.configuration.remove_emails:
                cleaned = Cleaner.remove_emails(cleaned)

            if self.configuration.remove_numbers:
                cleaned = Cleaner.remove_numbers(cleaned)

            if self.configuration.remove_punctuation:
                cleaned = Cleaner.remove_punctuation(cleaned)

            if self.configuration.remove_extra_whitespace:
                cleaned = Cleaner.normalize_whitespace(cleaned)

            tokens = Tokenizer.tokenize(
                cleaned,
                # method=self.configuration.tokenizer
            )

            if self.configuration.remove_stopwords:
                tokens = StopwordRemover.remove(tokens)

            token_lists.append(tokens)
            cleaned_texts.append(cleaned)

        # Lemmatization
        if self.configuration.lemmatization:
            token_lists = [
                Lemmatizer.lemmatize(tokens)
                for tokens in token_lists
            ]

        # Stemming
        if self.configuration.stemming:
            token_lists = [
                Stemmer.stem(tokens)
                for tokens in token_lists
            ]

        # Calculate elapsed batch time
        batch_elapsed = time.perf_counter() - batch_start

        # Avoid division by zero
        per_document_time = (
            batch_elapsed / len(texts)
            if len(texts) > 0
            else 0.0
        )

        results = []

        for original, tokens in zip(texts, token_lists):
            results.append(
                ProcessingResult(

                    pipeline=self.configuration.name,

                    original_text=str(original),

                    processed_text=" ".join(tokens),

                    tokens=tokens,

                    token_count=len(tokens),

                    processing_time=per_document_time

                )
            )

        return results
