import random
from datetime import datetime

class MarketAwareness:

    def detect_session(self):
        hour = datetime.utcnow().hour

        if 0 <= hour < 7:
            return "ASIA"
        elif 7 <= hour < 13:
            return "LONDON"
        else:
            return "NEW_YORK"

    def detect_liquidity_sweep(self):
        # placeholder smart money concept signal
        return random.random() < 0.15

    def detect_volatility_forecast(self):
        # placeholder LSTM-ready output
        return random.choice(["LOW","NORMAL","HIGH"])

    def detect_correlation_shift(self):
        return random.random() < 0.2

    def news_risk(self):
        # placeholder news filter
        return random.random() < 0.1

    def build_market_context(self):

        return {
            "session": self.detect_session(),
            "liquidity_sweep": self.detect_liquidity_sweep(),
            "volatility": self.detect_volatility_forecast(),
            "correlation_shift": self.detect_correlation_shift(),
            "news_risk": self.news_risk()
        }
