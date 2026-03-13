# WiFi MITM Attack Detection System

## Project Overview
A **real-time Man-in-the-Middle (MITM) attack detector** that monitors WiFi networks for suspicious ARP activity.

## How It Works

### The Attack (What We're Protecting Against)
```
Normal WiFi:
   Your Device ←→ Router ←→ Internet

MITM Attack:
   Your Device ←→ Attacker ←→ Router ←→ Internet
   (Attacker intercepts all your traffic)
```

### How This Happens
Attackers use **ARP Spoofing** - tricking devices into thinking their device IS the router by sending fake ARP packets.

### How We Detect It
1. **Monitor all ARP packets** on WiFi
2. **Track IP-to-MAC mappings** (like a phonebook: "192.168.29.1 belongs to ABC123")
3. **Detect when MAC changes** (indicates spoofing attempt)
4. **Watch for flooding** (often used to poison ARP caches)
5. **Raise alerts** when suspicious patterns emerge

---

## The Three Detection Sensors

### Sensor 1: ARP Table Change Detection
- **What it does:** Tracks MAC address for each IP
- **What it catches:** When attacker tries to claim a different IP's MAC address
- **Example:** 
  ```
  Router IP 192.168.29.1 was MAC: AA:BB:CC:DD:EE:FF
  Now suddenly:  192.168.29.1 is MAC: XX:YY:ZZ:11:22:33  ⚠️ DETECTED!
  ```

### Sensor 2: Gateway Impersonation Detection  
- **What it does:** Specifically watches the router's MAC address
- **What it catches:** When attacker tries to become the router
- **Example:** If gateway MAC suddenly changes → ALERT (router spoofing detected)

### Sensor 3: ARP Flood Detection
- **What it does:** Counts ARP packets per 10 seconds
- **What it catches:** Abnormal ARP traffic patterns
- **Example:** If >30 ARP packets in 10 seconds → suspicious flooding detected

---

## Risk Scoring System

The system combines evidence from all 3 sensors:

```
Risk Score Calculation:
├─ ARP Table Change detected     = +3 points
├─ Gateway Impersonation         = +5 points  
├─ ARP Flooding detected         = +2 points
└─ ⚠️  ALERT if score ≥ 5 points
```

This prevents false alarms while catching real attacks.

---

## Files in This Project

| File | Purpose |
|------|---------|
| `main.py` | System entry point, WiFi interface monitor |
| `arp_detector.py` | Core detection engine (3 sensors) |
| `dh_simulation.py` | Educational: shows key exchange vulnerability |
| `alert_system.py` | Raises security alerts |

---

## How to Run

**Requirements:** 
- Windows with WiFi adapter
- Python 3.x with Scapy
- Administrator privileges (for packet capture)

**Steps:**
1. Open **PowerShell as Administrator**
2. Navigate to project folder
3. Run: `python main.py`
4. In another admin PowerShell, generate traffic: `ping 192.168.29.1 -t`
5. Watch real-time ARP monitoring (Ctrl+C to stop and see stats)

---

## Configuration: Finding Your Settings

### 1. Finding Your Gateway IP Address

Open **PowerShell** and run:
```powershell
ipconfig
```

Look for your WiFi adapter and find the **"Default Gateway"** value:
```
Wireless LAN adapter Wi-Fi:
   IPv4 Address. . . . . . . . . . : 192.168.1.100
   Subnet Mask . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . : 192.168.1.1  ← USE THIS
```

Update this in [arp_detector.py](arp_detector.py#L7):
```python
gateway_ip = "192.168.1.1"  # Change to your gateway IP
```

### 2. Finding Your WiFi Interface Device

Run this command in **Administrator PowerShell**:
```powershell
python find_active_interface.py
```

It will test each interface and show which one captures ARP packets:
```
Testing each interface for ARP packets (2 second capture)...

Testing: \Device\NPF_{XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX}
  ✗ No ARP packets

Testing: \Device\NPF_{YYYYYYYY-YYYY-YYYY-YYYY-YYYYYYYYYYYY}
  ✓ FOUND 6 ARP PACKETS on this interface!  ← USE THIS ONE
  --> This is your WiFi interface to use
```

Update this in [main.py](main.py#L6):
```python
INTERFACE = "\\Device\\NPF_{YYYYYYYY-YYYY-YYYY-YYYY-YYYYYYYYYYYY}"  # Change to your interface
```

---

## What This Demonstrates

✅ **Real network security concept** - ARP spoofing detection  
✅ **Live WiFi monitoring** - captures actual packets from your network  
✅ **Multi-sensor detection** - combines evidence for accuracy  
✅ **Risk scoring** - intelligent threat assessment  
✅ **Real-time alerts** - immediate threat notification  

---

## Educational Value

### Why ARP Monitoring?
- ARP is **fundamental to WiFi communication**
- MITM attackers **must use ARP spoofing** to work
- ARP has **no built-in security** (no authentication)
- Monitoring ARP = **catching attacks at the network layer**

### What This Teaches
- Network packet analysis
- Security threat detection
- Real-time system monitoring
- Risk assessment algorithms

---

## Project Significance

This system demonstrates:
- **Cybersecurity principles** in practice
- **Network analysis** at Layer 2 (ARP/MAC layer)
- **Intrusion detection** concepts
- **Real WiFi security threats** and defenses
