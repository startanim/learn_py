"""Calculate CRC and uncorrectable FEC rates between interface samples."""

from argparse import ArgumentParser
from dataclasses import dataclass


@dataclass(frozen=True)
class Sample:
    seconds: float
    crc: int
    uncorrectable_fec: int


def error_rates(before, after):
    interval = after.seconds - before.seconds
    if interval <= 0:
        raise ValueError("The second sample must be newer")
    deltas = (after.crc - before.crc,
              after.uncorrectable_fec - before.uncorrectable_fec)
    if min(deltas) < 0:
        return None
    return tuple(delta / interval for delta in deltas)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--reset", action="store_true", help="Simulate a counter reset")
    args = parser.parse_args()
    before = Sample(0, 100, 8)
    after = Sample(10, 4, 0) if args.reset else Sample(10, 125, 10)
    rates = error_rates(before, after)
    if rates is None:
        print("Counter discontinuity. Take a new baseline.")
    else:
        crc, fec = rates
        print(f"CRC: {crc:.2f}/s | Uncorrectable FEC: {fec:.2f}/s")
