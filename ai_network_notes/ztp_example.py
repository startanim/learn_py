"""Model the controller step after a switch discovers its bootstrap URL via DHCP."""

import json

INVENTORY = {
    "LAB-A01": {"hostname": "pod-a-leaf-01", "role": "leaf", "pod": "A"},
    "LAB-B01": {"hostname": "pod-b-leaf-01", "role": "leaf", "pod": "B"},
}


def provision(serial, running):
    """Apply the inventory profile to a simulated device and report the change."""
    profile = INVENTORY.get(serial)
    if profile is None:
        return "Unknown serial: provisioning stopped"
    if all(running.get(key) == value for key, value in profile.items()):
        return "Already provisioned"
    running.update(profile)
    return "Profile applied"


if __name__ == "__main__":
    device = {}
    for serial in ("LAB-A01", "LAB-A01", "UNLISTED"):
        print(serial, provision(serial, device))
    print(json.dumps(device, indent=2))
