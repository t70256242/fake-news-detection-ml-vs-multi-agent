
import nltk
import spacy.cli


def download_nltk():
    resources = [
        "punkt",
        "punkt_tab",
        "stopwords",
        "wordnet",
        "omw-1.4"
    ]

    for resource in resources:
        nltk.download(resource)


def download_spacy():
    spacy.cli.download("en_core_web_sm")


if __name__ == "__main__":
    print("Downloading NLTK resources...")
    download_nltk()

    print("Downloading spaCy model...")
    download_spacy()

    print("Environment setup complete.")
    