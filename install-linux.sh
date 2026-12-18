#!/usr/bin/env bash
set -e
sudo apt update
sudo apt install -y python3 python3-venv iputils-ping traceroute
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt
echo "[+] KUBER IP INTELLIGENCE X installed."
echo "[+] Run: .venv/bin/python main.py"
