# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from truefill import Bot, agree, direction, above, busy, supertrend, rsi


class SupertrendConfirmed(Bot):
    """Trade with Supertrend, only when momentum and volume agree."""

    market = "SOL"
    timeframe = "1h"
    stop = "2%"
    take = "4%"

    def signal(self):
        return agree(
            direction(supertrend(10, 3)),
            above(rsi(14), 50),
            busy(1.5),
        )
