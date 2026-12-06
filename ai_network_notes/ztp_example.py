"""Bootstrap a fresh IOS XE lab switch from Guest Shell via DHCPv4 option 67."""

import sys

import cli

# Set this only in the private copy served on the provisioning network.
ADMIN_SECRET_HASH = "<INSERT_IOS_XE_TYPE_9_HASH>"


def configure_device():
    if not ADMIN_SECRET_HASH.startswith("$9$"):
        raise ValueError("Set ADMIN_SECRET_HASH to an IOS XE type 9 secret hash.")

    config_commands = [
        "hostname Switch-ZTP-01",
        "ip domain name example.local",
        "username admin privilege 15 secret 9 " + ADMIN_SECRET_HASH,
        "crypto key generate rsa general-keys modulus 2048",
        "ip ssh version 2",
        "line vty 0 15",
        "transport input ssh",
        "login local",
        "exit",
        "interface Vlan1",
        "ip address dhcp",
        "no shutdown",
        "exit",
    ]

    print("Applying baseline configuration...")
    cli.configure(config_commands)
    print("Saving configuration to startup-config...")
    save_output = cli.execute("write memory")
    if "[OK]" not in save_output:
        raise RuntimeError("Verify startup-config: write memory did not report [OK].")
    print("ZTP provisioning completed successfully!")


if __name__ == "__main__":
    try:
        configure_device()
    except Exception as exc:
        # CLI errors can include the command containing the secret hash.
        print("ZTP failed ({}). Check the switch console.".format(
            type(exc).__name__), file=sys.stderr)
        sys.exit(1)
