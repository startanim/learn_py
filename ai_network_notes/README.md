# Akira Yamato AI Network Notes

Runnable examples for the [portfolio projects](https://akira-yamato-network-engineering.violetyak513.chatgpt.site/#projects). Use Python 3.10 or later. The core examples for projects 01–06 run locally with the standard library and simulated device data. Project 00 runs in IOS XE Guest Shell.

Run from this directory:

| Project | Command | What it demonstrates |
| --- | --- | --- |
| 00 · Zero-touch provisioning | `ztp_example.py` (IOS XE Guest Shell) | Apply and save a management baseline after DHCP option 67 discovers the script. |
| 01 · Configuration automation | `python3 configuration_plan.py --current 1500 --intended 9000` | Render, validate, and diff interface configuration in both directions. |
| 02 · Fleet diagnostics | `python3 fleet_diagnostics.py` | Collect simulated device status with bounded concurrency and timeouts. |
| 03 · Link testing | `python3 link_counters.py` | Compare CRC and FEC rates. Use `--reset` to simulate a counter discontinuity. |
| 04 · AI fabric diagnostics | `python3 roce_queue_analysis.py incast` | Correlate queue, ECN, PFC, and RDMA telemetry. |
| 05 · Root-cause analysis | `python3 root_cause_triage.py readiness` | Rank hypotheses against reported evidence. |
| 06 · Repair visualization | `python3 repair_verification.py --rail 2 --spine 1` | Simulate a fault and compare reachable spine choices before and after repair. |

## Project 00 · DHCPv4 option 67

For a fresh IOS XE lab switch with an empty startup configuration, serve a private copy of the bootstrap script over HTTP on an isolated provisioning network. Configure the ISC DHCP lab subnet with the bootfile URL, using your provisioning server IP in place of the documentation address.

```conf
option bootfile-name "http://192.0.2.10/ztp_example.py";
```

Set `ADMIN_SECRET_HASH` to a unique IOS XE type 9 secret hash in the private copy. Confirm that VLAN 1 is the intended lab management interface. Check the DHCP reply and HTTP access log, then verify the completed configuration with `show ip ssh`, `show ip interface brief`, and `show startup-config`.

[Cisco IOS XE ZTP example](https://developer.cisco.com/codeexchange/github/repo/jeremycohoe/IOSXE-Zero-Touch-Provisioning/)

Compare the [SONiC and Cumulus Linux ZTP workflows](ztp_platforms.md), DHCP settings and completion checks.

## Project 01 · Render spine and leaf configs with Jinja2

From this directory, render the IOS XE example for a spine and leaf connected by an eBGP /31 link.

```sh
cd spine_leaf
python3 -m pip install -r requirements.txt
python3 generate.py --out rendered
```

Open `rendered/spine-01.cfg` and `rendered/leaf-01.cfg`. Adjust the interface names in `inventory.json` for your lab hardware. The generator writes local files for review.
