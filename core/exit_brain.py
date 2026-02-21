class ExitBrain:

    def __init__(self, config):
        self.tp = config["take_profit_usd"]
        self.sl = config["stop_loss_usd"]

    def evaluate_exit(self, position, context):

        if position.profit >= self.tp:
            print("TP reached")
            return "CLOSE"

        if position.profit <= self.sl:
            print("SL reached")
            return "CLOSE"

        if context["news_risk"]:
            print("News risk exit")
            return "CLOSE"

        if context["volatility"] == "HIGH":
            print("High volatility exit")
            return "CLOSE"

        return "HOLD"
