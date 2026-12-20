# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from truefill import Bot


class BuyAndHold(Bot):
    """Buy on the first bar and never sell. The line every other bot has to beat."""

    market = "SOL"
    timeframe = "1h"

    def on_bar(self, bar):
        if self.position == 0:
            self.buy(self.cash)
