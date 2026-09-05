class Adjudicator:

    def decide(
        self,
        linguistic,
        statistical,
        ml,
        evidence
    ):

        ml_prediction = ml["prediction"]
        ml_confidence = ml["confidence"]

        score_fake = 0.0
        score_real = 0.0

        # -------------------------------------------------
        # ML classifier
        # -------------------------------------------------

        if ml_prediction == "fake":
            score_fake += ml_confidence
        else:
            score_real += ml_confidence

        # -------------------------------------------------
        # Linguistic signals
        # -------------------------------------------------

        if linguistic["exclamation_count"] > 0:
            score_fake += 0.10

        if linguistic["uppercase_ratio"] > 0.10:
            score_fake += 0.10

        # -------------------------------------------------
        # Statistical signals
        # -------------------------------------------------

        if statistical["lexical_diversity"] > 0.20:
            score_real += 0.10
        else:
            score_fake += 0.10

        # -------------------------------------------------
        # Evidence signals
        # -------------------------------------------------

        if evidence["evidence_score"] >= 0.50:
            score_real += 0.10
        else:
            score_fake += 0.10

        # -------------------------------------------------
        # Final decision
        # -------------------------------------------------

        if score_fake > score_real:

            prediction = "fake"

        else:

            prediction = "real"

        total = score_fake + score_real

        confidence = (
            max(score_fake, score_real) / total
            if total > 0
            else 0.0
        )

        return {

            "prediction": prediction,

            "confidence": float(confidence),

            "fake_score": float(score_fake),

            "real_score": float(score_real),

            "ml_prediction": ml_prediction,

            "ml_confidence": float(ml_confidence)

        }
    