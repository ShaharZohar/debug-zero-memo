import json
import subprocess
import os
from datetime import datetime
from src.main import load_config, capture_memo

# Keywords that indicate a crash or serious memory issue
CRASH_KEYWORDS = [
    "Out of memory",
    "Kernel panic",
    "Segmentation fault",
    "stack overflow",
    "divide by zero",
    "oom-killer",
    "TRIGGER_MEMO"
]

def monitor_logs(config):
    print(f"Monitoring {config['device_ip']} for crashes...")

    # We use SSH to tail the syslog in real-time
    # -f tails the file, and we filter for our keywords
    log_path = config['log_paths'][0]
    cmd = f"ssh {config['device_user']}@{config['device_ip']} 'tail -f {log_path}'"

    process = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)

    try:
        for line in process.stdout:
            print(f"Log: {line.strip()}")
            if any(keyword.lower() in line.lower() for keyword in CRASH_KEYWORDS):
                print("\n!!! CRASH DETECTED !!!")
                capture_memo(config)
                print("Memo captured. Continuing monitor...\n")
    except KeyboardInterrupt:
        process.terminate()
        print("Monitoring stopped.")

if __name__ == "__main__":
    try:
        config = load_config()
        monitor_logs(config)
    except Exception as e:
        print(f"Monitor error: {e}")
