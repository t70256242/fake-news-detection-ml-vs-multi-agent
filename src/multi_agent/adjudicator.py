class Adjudicator:

    def decide(
        self,
        linguistic,
        statistical,
        ml,
        evidence
    ):

        prediction = ml["prediction"]
        confidence = ml["confidence"]

        suspicion_score = 0.0

        # --------------------------------------------------
        # Evidence signals
        # --------------------------------------------------

        if evidence["has_url"]:
            suspicion_score += 0.05

        if evidence["suspicious_term_count"] > 0:
            suspicion_score += 0.10

        # --------------------------------------------------
        # Linguistic signals
        # --------------------------------------------------

        if linguistic["exclamation_count"] >= 3:
            suspicion_score += 0.10

        if linguistic["uppercase_ratio"] > 0.20:
            suspicion_score += 0.10

        # --------------------------------------------------
        # Statistical signals
        # --------------------------------------------------

        if statistical["average_word_length"] < 3:
            suspicion_score += 0.05

        # --------------------------------------------------
        # ML confidence
        # --------------------------------------------------

        if confidence >= 0.90:
            ml_weight = 0.70
        elif confidence >= 0.70:
            ml_weight = 0.60
        else:
            ml_weight = 0.50

        # --------------------------------------------------
        # Final score
        # --------------------------------------------------

        final_score = (
            ml_weight * confidence
            + (1 - ml_weight) * suspicion_score
        )

        if prediction == "fake":

            final_prediction = "fake"

        else:

            final_prediction = "real"

        return {
            "prediction": final_prediction,
            "confidence": float(confidence),
            "suspicion_score": float(suspicion_score),
            "final_score": float(final_score),
            "ml_prediction": prediction
        }
    