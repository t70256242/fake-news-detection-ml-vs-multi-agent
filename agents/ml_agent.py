class MLAgent:

    def __init__(self, model, vectorizer):

        self.model = model
        self.vectorizer = vectorizer

    def predict(self, text):

        X = self.vectorizer.transform([text])

        prediction = self.model.predict(X)[0]

        probabilities = self.model.predict_proba(X)[0]

        confidence = max(probabilities)

        return {
            "agent": "ml_classifier",
            "prediction": prediction,
            "confidence": float(confidence),
            "probabilities": probabilities.tolist()
        }
    