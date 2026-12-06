"""Rank likely inference incident causes from correlated evidence."""

from argparse import ArgumentParser


HYPOTHESES = {
    "Unavailable inference pool": {"http_503", "no_ready_backends"},
    "Worker saturation": {"slow_response", "worker_queue_high", "fabric_rtt_stable"},
    "Storage reachability": {"checkpoint_stall", "both_storage_paths_down"},
}
SCENARIOS = {
    "readiness": {"http_503", "no_ready_backends"},
    "slow": {"slow_response", "worker_queue_high", "fabric_rtt_stable"},
    "storage": {"checkpoint_stall", "both_storage_paths_down"},
}


def rank(evidence):
    matches = [(cause, expected & evidence, len(expected))
               for cause, expected in HYPOTHESES.items()]
    return sorted(matches, key=lambda match: len(match[1]) / match[2], reverse=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("scenario", choices=SCENARIOS, default="readiness", nargs="?")
    args = parser.parse_args()
    for cause, matched, total in rank(SCENARIOS[args.scenario]):
        print(f"{len(matched)}/{total} signals · {cause}: {', '.join(sorted(matched)) or 'none'}")
