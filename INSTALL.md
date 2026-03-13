# Installation & Setup Guide

## Prerequisites
- Windows OS with WiFi adapter
- Python 3.7+
- Administrator privileges (required for packet capture)

## Installation Steps

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/w-shield.git
cd w-shield
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

**Optional: Use Virtual Environment**
If you prefer to keep dependencies isolated:
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

If you didn't use venv (like most simple setups), just run `pip install -r requirements.txt` on your system Python.

### 3. Configure Environment Variables
Copy the example .env file:
```bash
copy .env.example .env
```

Edit `.env` with your WiFi settings:
```
INTERFACE=\\Device\\NPF_{XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX}
GATEWAY_IP=192.168.1.1
```

**To find your WiFi interface:**
```bash
python find_active_interface.py
```

**To find your gateway IP:**
```bash
ipconfig
```
Look for "Default Gateway" under your WiFi adapter.

## Running the System

### Important: Run as Administrator
WiFi packet sniffing requires elevated privileges.

**Option 1: PowerShell as Admin**
```powershell
# Right-click PowerShell → "Run as administrator"
cd "C:\Projects\w shield"
python main.py
```

**Option 2: Command Prompt as Admin**
```cmd
# Right-click Command Prompt → "Run as administrator"
cd C:\Projects\w shield
python main.py
```

## Generating Test Traffic

Open a **second Administrator PowerShell** and run:
```powershell
ping <YOUR_GATEWAY_IP> -t
```

Replace `<YOUR_GATEWAY_IP>` with the gateway IP from your configuration (e.g., `192.168.1.1`).

This generates ARP packets for the system to monitor.

## Expected Output

```
============================================================
  WIFI MITM ATTACK DETECTION SYSTEM
============================================================

[1] Running Diffie-Hellman Key Exchange Demo...
Normal Key Exchange
Alice Shared Key: 2
Bob Shared Key: 2

MITM Scenario
Alice thinks key is: 18
Bob thinks key is: 7

[2] Starting Network Monitoring...
    Interface: WiFi
    Filter: ARP packets
    Status: LISTENING

============================================================
  REAL-TIME ARP MONITORING
============================================================

  [REQUEST] 192.168.1.100 → e8:aa:bb:cc:dd:ee
  [REPLY] 192.168.1.1 → f0:ff:aa:bb:cc:dd
  ...
```

## Troubleshooting

### "No ARP packets captured"
1. Ensure running as **Administrator**
2. Ensure WiFi is active and connected
3. Generate network traffic (ping command)

### "Cannot set filter"
- Scapy may need Npcap installed on Windows
- Download from: https://npcap.com/

## Configuration

Edit `main.py` to change your WiFi interface if needed:
```python
INTERFACE = "\\Device\\NPF_{XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX}"
```

Edit `arp_detector.py` to change gateway IP:
```python
gateway_ip = "192.168.1.1"  # Change to your router's IP
```

## Project Files

- `main.py` - Main entry point
- `arp_detector.py` - Detection engine
- `dh_simulation.py` - Diffie-Hellman demo
- `alert_system.py` - Alert system
- `README.md` - Project documentation
- `requirements.txt` - Python dependencies
- `.gitignore` - Git ignore rules

## Questions?

See README.md for detailed project information.
