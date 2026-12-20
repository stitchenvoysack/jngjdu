# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from truefill import Bot, Param


class FundingFade(Bot):
    limit = Param("0.01%")
    hold = Param(8, 1, 48)

    def on_bar(self, bar):
        rate = bar.funding_rate
        if rate > self.limit:
            self.sell(self.cash, stop="3%")
