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

MAX_CHARS = 240
OUT_NAME = "entry.txt"
HEDGE_WORDS = ("roughly", "around", "about", "maybe", "perhaps", "or so")

# Levels read off Binance US daily candles, 4-5 Dec 2026.
LEVELS = {
    "flush_high": 53628,   # 4 Dec daily high, start of the flush
    "flush_low": 40843,    # 5 Dec daily low, end of the flush
    "shelf_high": 41501,   # 4 Dec daily low, top of the shelf
}
RATIO = 0.382              # Fibonacci retracement of the flush


def derive_target(levels, ratio):
    """38.2% retracement of the flush, rounded to the dollar."""
    span = levels["flush_high"] - levels["flush_low"]
    return round(levels["flush_low"] + ratio * span)


def build_entry():
    """Assemble the one-price, one-reason call from the levels."""
    price = derive_target(LEVELS, RATIO)
    call = "Bitcoin closes 7 December at ${:,}.".format(price)
    reason = (
        "The ${:,}-to-${:,} flush retraces {:.1f}% after the "
        "${:,}-${:,} shelf held two days straight."
    ).format(
        LEVELS["flush_high"], LEVELS["flush_low"], RATIO * 100,
        LEVELS["flush_low"], LEVELS["shelf_high"],
    )
    return call + " " + reason


def validate(text):
    """Gate the entry the way the bounty gate does, plus judge hygiene."""
    if not text.strip():
        raise ValueError("entry tidak boleh hanya spasi")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry harus 1-%d karakter" % MAX_CHARS)
    first, _, _ = text.partition(". ")
    if len(re.findall(r"\$[\d,]+", first)) != 1:
        raise ValueError("kalimat call harus memuat tepat satu harga eksak")
    lowered = text.lower()
    for word in HEDGE_WORDS:
        if word in lowered:
            raise ValueError("entry memakai kata ragu: %s" % word)
    return text


def write_entry(text):
    """Write directly (no temp file) and prove the bytes landed."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("entry.txt hasil tulis tidak sama dengan teks")
    return path


def main():
    write_entry(validate(build_entry()))


if __name__ == "__main__":
    main()
