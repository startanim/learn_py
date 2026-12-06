"""Render one IOS XE configuration per device from the lab inventory."""

import argparse
import json
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("rendered"))
    args = parser.parse_args()

    devices = json.loads((ROOT / "inventory.json").read_text())["devices"]
    environment = Environment(
        loader=FileSystemLoader(ROOT),
        undefined=StrictUndefined,
        keep_trailing_newline=True,
        trim_blocks=True,
        lstrip_blocks=True,
    )
    template = environment.get_template("iosxe.j2")
    configs = {device["hostname"]: template.render(**device) for device in devices}
    args.out.mkdir(parents=True, exist_ok=True)
    for hostname, config in configs.items():
        path = args.out / f"{hostname}.cfg"
        path.write_text(config)
        print(path)


if __name__ == "__main__":
    main()
