from dataclasses import dataclass


@dataclass(frozen=True)
class PipelineConfig:


    name: str

    lowercase: bool = False

    remove_html: bool = False

    remove_urls: bool = False

    remove_emails: bool = False

    remove_numbers: bool = False

    remove_punctuation: bool = False

    remove_extra_whitespace: bool = False

    remove_stopwords: bool = False

    stemming: bool = False

    lemmatization: bool = False

    def to_dict(self):
        return {

            "name": self.name,

            "lowercase": self.lowercase,

            "remove_html": self.remove_html,

            "remove_urls": self.remove_urls,

            "remove_emails": self.remove_emails,

            "remove_numbers": self.remove_numbers,

            "remove_punctuation": self.remove_punctuation,

            "remove_extra_whitespace": self.remove_extra_whitespace,

            "remove_stopwords": self.remove_stopwords,

            "stemming": self.stemming,

            "lemmatization": self.lemmatization

        }


RAW_PIPELINE = PipelineConfig(
    name="Raw Text"
)

LOWERCASE_PIPELINE = PipelineConfig(
    name="Lowercase",
    lowercase=True
)

BASIC_PIPELINE = PipelineConfig(
    name="Basic Cleaning",
    lowercase=True,
    remove_html=True,
    remove_urls=True,
    remove_punctuation=True,
    remove_extra_whitespace=True
)

STOPWORD_PIPELINE = PipelineConfig(
    name="Stopword Removal",
    lowercase=True,
    remove_html=True,
    remove_urls=True,
    remove_punctuation=True,
    remove_extra_whitespace=True,
    remove_stopwords=True
)

LEMMA_PIPELINE = PipelineConfig(
    name="Lemmatization",
    lowercase=True,
    remove_html=True,
    remove_urls=True,
    remove_punctuation=True,
    remove_extra_whitespace=True,
    remove_stopwords=True,
    lemmatization=True
)

STEM_PIPELINE = PipelineConfig(
    name="Stemming",
    lowercase=True,
    remove_html=True,
    remove_urls=True,
    remove_punctuation=True,
    remove_extra_whitespace=True,
    remove_stopwords=True,
    stemming=True
)


PIPELINES = [

    RAW_PIPELINE,

    LOWERCASE_PIPELINE,

    BASIC_PIPELINE,

    STOPWORD_PIPELINE,

    LEMMA_PIPELINE,

    STEM_PIPELINE

]

PIPELINE_REGISTRY = {

    pipeline.name: pipeline

    for pipeline in [

        RAW_PIPELINE,

        LOWERCASE_PIPELINE,

        BASIC_PIPELINE,

        STOPWORD_PIPELINE,

        LEMMA_PIPELINE,

        STEM_PIPELINE

    ]

}
