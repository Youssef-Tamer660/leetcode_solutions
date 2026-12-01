# Port Scanner

A TCP port scanner built in Python using only the standard library (`socket`).
This is the first project in my cybersecurity portfolio — it applies networking
fundamentals (TCP connections, ports, and services) in a real, working tool.

**My goal:** building hands-on security tools to grow toward a career in
cybersecurity, CTF challenges, and freelance development work.

> ⚠️ **Disclaimer:** This tool is for authorized testing only — use it on your
> own devices or systems you have explicit permission to scan. Scanning systems
> without permission is illegal.

## Features

- ✅ Single TCP port check using `socket.connect_ex()`
- 🚧 Port range scanning (in progress)
- 🚧 Command-line interface with `argparse` (planned)
- 🚧 Multi-threaded scanning for speed (planned)
- 🚧 `python-nmap` integration for deeper scans (planned)

## How It Works

The scanner attempts a TCP connection to each target port.
If the connection succeeds (`connect_ex()` returns `0`), the port is **open**;
otherwise it is **closed** or filtered. A timeout of 0.5 seconds prevents
closed ports from hanging the scan.

## Installation

Requires Python 3.6+. No external dependencies.

```bash
git clone [https://github.com/Youssef-Tamer660/port-scanner.git](https://github.com/Youssef-Tamer660/port-scanner.git)
cd port-scanner
