class MultiAgentSystem:

    def __init__(
        self,
        linguistic_agent,
        statistical_agent,
        ml_agent,
        evidence_agent,
        adjudicator
    ):

        self.linguistic_agent = linguistic_agent
        self.statistical_agent = statistical_agent
        self.ml_agent = ml_agent
        self.evidence_agent = evidence_agent
        self.adjudicator = adjudicator

    def predict(self, text):

        linguistic = (
            self.linguistic_agent.analyze(text)
        )

        statistical = (
            self.statistical_agent.analyze(text)
        )

        ml = (
            self.ml_agent.predict(text)
        )

        evidence = (
            self.evidence_agent.analyze(text)
        )

        decision = self.adjudicator.decide(
            linguistic=linguistic,
            statistical=statistical,
            ml=ml,
            evidence=evidence
        )

        return {
            "agents": {
                "linguistic": linguistic,
                "statistical": statistical,
                "ml": ml,
                "evidence": evidence
            },
            "decision": decision
        }
    