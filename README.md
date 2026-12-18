# KUBER IP INTELLIGENCE X

A defensive network-intelligence CLI inspired by the workflow of IP-Tracer. Built in Python using the standard library, with optional public-data lookups.

## Features
- Public IP discovery
- IPv4/IPv6 validation and private/public classification
- IP geolocation via ip-api.com (public IPs only)
- Domain DNS resolution and reverse DNS
- DNS record lookups (A, AAAA, MX, NS, TXT) via `dnspython` when installed
- RDAP network-registration lookup
- Ping and traceroute diagnostics
- JSON and CSV report export
- Interactive menu and command-line interface
- Timeouts, input validation, and graceful error handling

> Geolocation is approximate network metadata. It does not reveal a person's exact address, device location, identity, or live movements. Use public-IP lookups only for systems you own or are authorized to assess. Do not use this tool for stalking or harassment.

## Install — Termux
```bash
pkg update -y
pkg install python git -y
git clone https://github.com/YOUR_USERNAME/kuber-ip-intelligence-x.git
cd kuber-ip-intelligence-x
bash install-termux.sh
python main.py
```

## Install — Kali Linux / Debian / Ubuntu
```bash
sudo apt update
sudo apt install -y python3 python3-pip git iputils-ping traceroute
git clone https://github.com/YOUR_USERNAME/kuber-ip-intelligence-x.git
cd kuber-ip-intelligence-x
bash install-linux.sh
python3 main.py
```

Optional DNS record support:
```bash
python -m pip install -r requirements.txt
```

## Usage
```bash
python main.py                         # interactive menu
python main.py my-ip
python main.py ip 8.8.8.8
python main.py domain example.com
python main.py dns example.com
python main.py rdap 8.8.8.8
python main.py trace example.com
python main.py ping 1.1.1.1
python main.py ip 8.8.8.8 --json report.json
python main.py domain example.com --csv report.csv
```

On Kali, use `python3` if `python` is not mapped to Python 3.

## Data sources and limitations
- `ip-api.com`: approximate public-IP geolocation and network metadata; free endpoint has usage limits and is not suitable for commercial use. The service may be unavailable in some regions/networks.
- `rdap.org`: RDAP bootstrap/lookup service; registry responses vary.
- DNS: uses the system resolver; optional `dnspython` enables additional record types.
- Ping/traceroute: uses operating-system utilities. Some networks block ICMP or traceroute probes.

No API keys are required for the core features. Network lookups require internet access.

## Tests
```bash
python -m unittest discover -s tests -v
```

## Project structure
```text
kuber-ip-intelligence-x/
├── main.py
├── kuber_ip/
│   ├── __init__.py
│   ├── core.py
│   └── reports.py
├── tests/
│   └── test_core.py
├── requirements.txt
├── install-termux.sh
├── install-linux.sh
└── LICENSE
```

## License
MIT. See LICENSE.
