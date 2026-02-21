from core.engine import MarketAwarenessEngine
from core.config import load_config

if __name__ == "__main__":
    config = load_config()
    engine = MarketAwarenessEngine(config)
    engine.run()
