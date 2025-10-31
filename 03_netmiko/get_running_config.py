"""Simple helper to fetch a Cisco running-config using Netmiko.

Usage:
    Edit the DEVICE dict below or import this module and call
    get_running_config(device) with a dict containing connection details.

This script intentionally does not hard-code credentials. Use environment
variables or a secrets manager in production.
"""
from __future__ import annotations

import os
from typing import Dict, Optional

from netmiko import ConnectHandler


def get_running_config(device: Dict[str, str], save_to: Optional[str] = None) -> str:
    """Connect to a Cisco device and return the running configuration.

    device: dict with keys: device_type, host, username, password, optional secret
    save_to: optional path to save the running-config
    """
    conn = None
    try:
        conn = ConnectHandler(**device)
        # Enter enable mode if secret provided
        if device.get("secret"):
            conn.enable()
        output = conn.send_command("show running-config")
        if save_to:
            with open(save_to, "w", encoding="utf-8") as fh:
                fh.write(output)
        return output
    finally:
        if conn:
            conn.disconnect()


if __name__ == "__main__":
    # Simple local runner that reads credentials from environment variables.
    DEVICE = {
        "device_type": os.environ.get("NETMIKO_DEVICE_TYPE", "cisco_ios"),
        "host": os.environ.get("NETMIKO_HOST", ""),
        "username": os.environ.get("NETMIKO_USERNAME", ""),
        "password": os.environ.get("NETMIKO_PASSWORD", ""),
        # Optional enable secret
        "secret": os.environ.get("NETMIKO_SECRET"),
    }

    if not DEVICE["host"] or not DEVICE["username"] or not DEVICE["password"]:
        print("Please set NETMIKO_HOST, NETMIKO_USERNAME and NETMIKO_PASSWORD environment variables.")
    else:
        cfg = get_running_config(DEVICE, save_to="running-config.txt")
        print(cfg[:1000])  # print first 1000 chars as a preview
