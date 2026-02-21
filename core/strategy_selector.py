import random

class StrategySelector:

    def __init__(self, config):
        self.symbols = config["symbols"]
        self.base_lot = config["base_lot"]

    def generate_trade(self, context):

        # avoid trading during news risk
        if context["news_risk"]:
            print("Skipping entry due to news risk")
            return None

        if context["volatility"] == "LOW":
            return None

        action = "BUY" if random.random() > 0.5 else "SELL"

        return {
            "symbol": random.choice(self.symbols),
            "action": action,
            "lot": self.base_lot
        }
