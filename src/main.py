import json
import subprocess
import os
from datetime import datetime

def load_config():
    with open('config.json', 'r') as f:
        return json.load(f)

def run_remote_command(config, command):
    user = config['device_user']
    ip = config['device_ip']
    full_command = f"ssh {user}@{ip} '{command}'"
    try:
        result = subprocess.run(full_command, shell=True, capture_output=True, text=True, check=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"Error executing command: {e.stderr}"

def capture_memo(config):
    print(f"Capturing debug memo from {config['device_ip']}...")

    # 1. Capture dmesg (kernel logs)
    dmesg = run_remote_command(config, "dmesg -T")

    # 2. Capture tail of syslog
    syslog = ""
    for path in config['log_paths']:
        syslog += f"\n--- {path} ---\n"
        syslog += run_remote_command(config, f"tail -n 100 {path}")

    # 3. Capture memory usage / interrupts if possible
    mem_info = run_remote_command(config, "free -m && cat /proc/interrupts")

    # Save to local memo file
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"memos/memo_{timestamp}.txt"

    with open(filename, 'w') as f:
        f.write(f"Debug Memo - {timestamp}\n")
        f.write(f"Device: {config['device_ip']}\n")
        f.write("="*40 + "\n\n")
        f.write("DMESG:\n" + dmesg + "\n\n")
        f.write("SYSLOG:\n" + syslog + "\n\n")
        f.write("MEM/INTERRUPTS:\n" + mem_info + "\n")

    print(f"Memo saved to {filename}")

if __name__ == "__main__":
    try:
        config = load_config()
        capture_memo(config)
    except Exception as e:
        print(f"Failed to capture memo: {e}")
