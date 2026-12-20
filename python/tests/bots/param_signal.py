# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from truefill import Bot, Param


class Clash(Bot):
    signal = Param(9, 3, 20)

    def on_bar(self, bar):
        pass
