"""Simulate an uplink outage and verify restored spine choices."""

from argparse import ArgumentParser


def common_spines(uplinks, source_rail, destination_rail):
    return sorted(uplinks[source_rail] & uplinks[destination_rail])


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--rail", type=int, choices=range(1, 9), default=2)
    parser.add_argument("--spine", type=int, choices=range(1, 9), default=1)
    args = parser.parse_args()
    peer = 7 if args.rail != 7 else 2
    fabric = {rail: set(range(1, 9)) for rail in range(1, 9)}

    active = fabric[args.rail]
    expected = common_spines(fabric, args.rail, peer)
    active.remove(args.spine)
    degraded = common_spines(fabric, args.rail, peer)
    print(f"Rail {args.rail} to rail {peer} after outage: {degraded}")
    print(f"Affected rail uplink line rate: {len(active) * 0.8:.1f} Tb/s")

    active.add(args.spine)
    restored = common_spines(fabric, args.rail, peer)
    if restored != expected:
        raise SystemExit("Repair verification failed")
    print(f"Repair verified. Spine choices restored: {restored}")
