"""Bitcoin Closing Price on 7 December - Akun 1 (@walta-exchange).

Writes one exact BTC/USD call for the Binance BTC/USDT daily close
on 7 December 2026 to /output/entry.txt: one price plus one sentence
of concrete reasoning. Stdlib only.

Market read, 5 Dec 2026 ~20:50 UTC (Binance US):
  - BTC $43,208, 24h -10.4%; day range $40,843-$45,900.
  - Crash leg: 2 Dec close $58,936 -> 5 Dec low $40,843.
  - The $40,843-$41,501 shelf held on two straight days
    (4 Dec low $41,501, 5 Dec low $40,843).
  - Flush high $53,628 (4 Dec) to flush low $40,843 (5 Dec):
    a 38.2% retracement of that $12,785 flush is $45,727.

The call: $45,727, the 38.2% retracement, because the shelf held.
"""

import os
import re

HIGH = 53628          # 4 Dec daily high, start of the flush
LOW = 40843            # 5 Dec daily low, end of the flush
SHELF_HIGH = 41501     # 4 Dec daily low, top of the shelf
RATIO = 0.382          # Fibonacci retracement of the flush
MAX_CHARS = 240


def build_entry():
    """Return the one-price, one-reason call as a single text."""
    price = round(LOW + RATIO * (HIGH - LOW))
    return (
        "Bitcoin closes 7 December at ${price:,}. "
        "The ${high:,}-to-${low:,} flush retraces {pct:.1f}% "
        "after the ${low:,}-${shelf:,} shelf held two days straight."
    ).format(price=price, high=HIGH, low=LOW, pct=RATIO * 100, shelf=SHELF_HIGH)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = build_entry()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry harus 1-%d karakter" % MAX_CHARS)
    if len(re.findall(r"\$[\d,]+", text)) < 1:
        raise ValueError("entry harus memuat satu harga eksak")
    if not text.strip():
        raise ValueError("entry tidak boleh hanya spasi")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
