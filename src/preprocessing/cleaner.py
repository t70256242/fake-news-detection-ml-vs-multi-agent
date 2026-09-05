

import html
import re


class Cleaner:

    HTML_PATTERN = re.compile(r"<.*?>")

    URL_PATTERN = re.compile(
        r"https?://\S+|www\.\S+"
    )

    EMAIL_PATTERN = re.compile(
        r"\S+@\S+"
    )

    NUMBER_PATTERN = re.compile(
        r"\d+"
    )

    PUNCTUATION_PATTERN = re.compile(
        r"[^\w\s]"
    )

    WHITESPACE_PATTERN = re.compile(
        r"\s+"
    )

    @staticmethod
    def lowercase(text: str) -> str:

        return text.lower()

    @staticmethod
    def remove_html(text: str) -> str:

        text = html.unescape(text)

        return Cleaner.HTML_PATTERN.sub("", text)

    @staticmethod
    def remove_urls(text: str) -> str:

        return Cleaner.URL_PATTERN.sub("", text)

    @staticmethod
    def remove_emails(text: str) -> str:

        return Cleaner.EMAIL_PATTERN.sub("", text)

    @staticmethod
    def remove_numbers(text: str) -> str:

        return Cleaner.NUMBER_PATTERN.sub("", text)

    @staticmethod
    def remove_punctuation(text: str) -> str:

        return Cleaner.PUNCTUATION_PATTERN.sub(" ", text)

    @staticmethod
    def normalize_whitespace(text: str) -> str:

        text = Cleaner.WHITESPACE_PATTERN.sub(
            " ",
            text
        )

        return text.strip()
    