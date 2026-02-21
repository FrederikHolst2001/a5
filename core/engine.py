import time
from .mt5_connector import MT5Connector
from .market_awareness import MarketAwareness
from .exit_brain import ExitBrain
from .strategy_selector import StrategySelector

class MarketAwarenessEngine:

    def __init__(self, config):
        self.config = config
        self.mt5 = MT5Connector()
        self.awareness = MarketAwareness()
        self.exit_brain = ExitBrain(config)
        self.selector = StrategySelector(config)

    def run(self):
        print("V11 Market Awareness AI Started")

        while True:

            context = self.awareness.build_market_context()
            print("Context:", context)

            positions = self.mt5.open_positions()

            # Exit decisions using context
            for p in positions:
                decision = self.exit_brain.evaluate_exit(p, context)
                if decision == "CLOSE":
                    self.mt5.close_position(p)

            # Entry decision aware of market state
            trade = self.selector.generate_trade(context)

            if trade:
                self.mt5.execute(trade)

            time.sleep(10)
