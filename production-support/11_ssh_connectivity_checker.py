# Script 11 – SSH Server Connectivity Checker

# Real-world scenario: You have 20 Linux servers. You need to verify whether SSH connectivity is working before performing maintenance.

import paramiko
import os

SERVERS = [
    "192.168.1.10",
    "192.168.1.11",
    "192.168.1.12"
]

USERNAME = os.getenv("SSH_USERNAME")
KEY_FILE = os.getenv("SSH_KEY_FILE")

def check_ssh(server):

    client = paramiko.SSHClient()

    # Use trusted host keys in production.
    client.load_system_host_keys()

    try: 
        client.connect(
            hostname=server,
            username=USERNAME,
            key_filename=KEYFILE,
            timeout=5,
            banner_timeout=5,
            auth_timeout=5
        )
          

        print(f"[SUCCESS] SSH connected: {server}")

    except Exxception as error:
        print(f"[FAILED] SSH connection: {server} - {error}")

    finally:
        client.close()

if not USERNAME or not KEY_FILE:
    raise SystemExit("Set SSH_USERNAME and SSH_KEY_FILE first.") 

for server in SERVERs:
    check_ssh(server)       
