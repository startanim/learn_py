"""Preview a storage-interface MTU change and its rollback as unified diffs."""

from argparse import ArgumentParser
from difflib import unified_diff


def render(interface, mtu):
    if not 576 <= mtu <= 9216:
        raise ValueError("MTU must be between 576 and 9216 bytes in this lab")
    return [f"interface {interface}\n", f" mtu {mtu}\n"]


def diff(before, after):
    return "".join(unified_diff(before, after, "running", "candidate"))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--current", type=int, default=1500)
    parser.add_argument("--intended", type=int, default=9000)
    args = parser.parse_args()
    try:
        running = render("Ethernet1", args.current)
        candidate = render("Ethernet1", args.intended)
    except ValueError as error:
        parser.error(str(error))
    print("Proposed diff")
    print(diff(running, candidate) or "No change needed.")
    if running != candidate:
        print("Rollback diff")
        print(diff(candidate, running))
