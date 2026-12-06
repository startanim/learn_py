# Akira Yamato AI Network Notes

Runnable examples for the [portfolio projects](https://akira-yamato-network-engineering.violetyak513.chatgpt.site/#projects). Use Python 3.10 or later. Each example uses the standard library and runs locally with simulated device data.

Run from this directory:

| Project | Command | What it demonstrates |
| --- | --- | --- |
| 00 · Zero-touch provisioning | `python3 ztp_example.py` | Select a profile by serial and handle repeat boots and unknown serials. |
| 01 · Configuration automation | `python3 configuration_plan.py --current 1500 --intended 9000` | Render, validate, and diff interface configuration in both directions. |
| 02 · Fleet diagnostics | `python3 fleet_diagnostics.py` | Collect simulated device status with bounded concurrency and timeouts. |
| 03 · Link testing | `python3 link_counters.py` | Compare CRC and FEC rates. Use `--reset` to simulate a counter discontinuity. |
| 04 · AI fabric diagnostics | `python3 roce_queue_analysis.py incast` | Correlate queue, ECN, PFC, and RDMA telemetry. |
| 05 · Root-cause analysis | `python3 root_cause_triage.py readiness` | Rank hypotheses against reported evidence. |
| 06 · Repair visualization | `python3 repair_verification.py --rail 2 --spine 1` | Simulate a fault and compare reachable spine choices before and after repair. |
