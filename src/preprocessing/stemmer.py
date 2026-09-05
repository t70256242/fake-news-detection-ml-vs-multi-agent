

from nltk.stem import PorterStemmer


class Stemmer:

    STEMMER = PorterStemmer()

    @staticmethod
    def stem(tokens):

        return [

            Stemmer.STEMMER.stem(token)

            for token in tokens

        ]
