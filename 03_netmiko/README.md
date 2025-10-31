# Netmiko helpers

This small package provides a helper script to fetch a Cisco device running
configuration using Netmiko.

Quickstart

1. Create a virtual environment and install requirements:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Set environment variables and run the helper:

```bash
export NETMIKO_HOST=192.0.2.1
export NETMIKO_USERNAME=admin
export NETMIKO_PASSWORD=secret
# optional
export NETMIKO_SECRET=enable_secret
python get_running_config.py
```

The script saves the full running-config to `running-config.txt` and prints a
preview to stdout.

Security note: don't store credentials in source. Use a secrets manager or
environment variables as shown.
