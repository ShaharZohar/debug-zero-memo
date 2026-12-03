# 🛠️ Debug Zero Memo

**Debug Zero Memo** is a remote post-mortem and real-time debugging toolkit designed specifically for the **CardputerZero** (and other Linux-based handhelds). It allows developers to capture critical system state "memos" from a remote device when crashes, memory overflows, or interrupts occur, without needing to manually log into the device after every crash.

---

## 🚀 Core Features

- **Remote Snapshots**: Capture a comprehensive "memo" of the system state via SSH.
- **Real-time Monitoring**: A background observer that auto-captures memos when crash keywords appear in system logs.
- **Automated Analysis**: A regex-based scanner that parses saved memos for common kernel and memory failure patterns.
- **Device-Side Trigger**: A lightweight shell script to manually signal the remote PC to take a snapshot.

---

## 📋 Prerequisites

- **Host PC**: Python 3.x installed.
- **Target Device**: CardputerZero (or similar Linux handheld) with SSH enabled.
- **Connectivity**: SSH key-based authentication is highly recommended to avoid password prompts during automated captures.

---

## ⚙️ Installation & Setup

### 1. Clone or Create the Project
Ensure the project structure is as follows:
```text
debug-zero-memo/
├── config.json          # Device configuration
├── memos/               # Directory for saved snapshots
└── src/                 # Source code
    ├── main.py          # Capture logic
    ├── monitor.py       # Real-time observer
    ├── analyze.py       # Analysis tool
    └── device_trigger.sh # Script for the CardputerZero
```

### 2. Configure the Connection
Edit `config.json` to match your device's network identity:
```json
{
  "device_ip": "192.168.x.x",
  "device_user": "your_username",
  "ssh_key_path": "~/.ssh/id_rsa",
  "log_paths": [
    "/var/log/syslog",
    "/var/log/messages"
  ]
}
```

### 3. Setup Device Trigger (Optional)
To enable manual triggering from the CardputerZero:
1. Copy `src/device_trigger.sh` to the device.
2. Make it executable: `chmod +x device_trigger.sh`.

---

## 📖 Usage Instructions

### 📸 Manual Capture
To take a one-time snapshot of the device's current state:
```bash
python3 src/main.py
```
*This creates a timestamped file in the `memos/` directory containing `dmesg`, system logs, and memory/interrupt stats.*

### 👁️ Real-time Monitoring
To start the observer that watches for crashes in the background:
```bash
python3 src/monitor.py
```
*The monitor will stay active and automatically trigger `main.py` whenever it detects keywords like `Kernel panic`, `Out of memory`, or `Segmentation fault` in the device's logs.*

### 🔍 Analyzing Memos
To scan all saved memos for known failure patterns:
```bash
python3 src/analyze.py
```
*This tool searches for: Memory Leaks/OOM, Segmentation Faults, Interrupt Conflicts, and Kernel Panics.*

### 🚨 Triggering from Device
While `src/monitor.py` is running on your PC, execute the trigger script on the CardputerZero:
```bash
./device_trigger.sh
```
*This sends a `TRIGGER_MEMO` signal to the syslog, which the PC observer detects to immediately save a snapshot.*

---

## 📂 Data Architecture

Each **Memo** is a text file saved as `memos/memo_YYYYMMDD_HHMMSS.txt`. It consists of three main sections:

1. **DMESG**: The kernel ring buffer (`dmesg -T`), providing low-level hardware and driver logs.
2. **SYSLOG**: The last 100 lines of the system logs, providing process-level error messages.
3. **MEM/INTERRUPTS**: A snapshot of `free -m` (memory) and `/proc/interrupts`, crucial for debugging hardware hangs or memory exhaustion.

---

## 🛠️ Troubleshooting

- **SSH Permission Denied**: Ensure your public key is in the device's `~/.ssh/authorized_keys`.
- **Logs not found**: Check `config.json` and ensure the `log_paths` match the actual paths on your device's OS distribution.
- **Monitor not triggering**: Ensure the user defined in `config.json` has permission to read `/var/log/syslog`.

---

## ⚠️ Disclaimer

This software is provided for debugging, educational, and diagnostic purposes only. Use it only on devices and networks you own or have explicit authorization to access. Captured system memos (`dmesg`, `syslog`, memory/interrupts) may contain sensitive system or environment information—handle and store generated files responsibly. The author is not responsible for any data loss, device instability, or misuse resulting from the use of this toolkit.

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

