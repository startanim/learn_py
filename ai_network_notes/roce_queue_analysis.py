"""Triage a same-window RoCE queue, ECN, PFC and retransmission sample."""

from argparse import ArgumentParser
from dataclasses import dataclass


@dataclass(frozen=True)
class Window:
    peak_queue_kib: int
    ecn_marks: int
    pfc_pause_us: int
    rdma_retransmits: int


def diagnose(window, queue_threshold_kib):
    if window.peak_queue_kib < queue_threshold_kib:
        return "Queue stayed below the example threshold. Check other hops if impact continues."
    if window.pfc_pause_us > 0 and window.rdma_retransmits > 0:
        return "Queue pressure, pause and retransmits coincided. Trace the affected egress and NIC."
    if window.ecn_marks > 0:
        return "Congestion marking observed. Compare sender rate response and queue drain."
    return "Queue pressure observed. Check traffic class and ECN configuration."


if __name__ == "__main__":
    samples = {
        "baseline": Window(32, 0, 0, 0),
        "ecn": Window(480, 260, 0, 0),
        "incast": Window(2458, 1800, 7000, 92),
    }
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("scenario", choices=samples, default="incast", nargs="?")
    args = parser.parse_args()
    sample = samples[args.scenario]
    print(sample)
    print(diagnose(sample, queue_threshold_kib=256))
