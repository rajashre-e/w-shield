"""
SIMPLE DEMO: Shows how to run the WiFi MITM Detection System

This script explains how to use the detector for a project demonstration.
"""

print("""
╔════════════════════════════════════════════════════════════════╗
║     WiFi MITM Detection System - DEMO INSTRUCTIONS             ║
╚════════════════════════════════════════════════════════════════╝

PROJECT COMPONENTS:
───────────────────

1. arp_detector.py
   • Monitors ARP packets on your WiFi network
   • Implements 3 detection sensors:
     - ARP Table Change Detection (catches MAC spoofing)
     - Gateway Impersonation Detection (catches router spoofing)
     - ARP Flood Detection (catches ARP poisoning)
   • Calculates risk score and raises alerts

2. main.py
   • System entry point
   • Runs Diffie-Hellman demo (shows key exchange vulnerability)
   • Continuously monitors WiFi interface for ARP activity
   • Shows real-time detection results

3. dh_simulation.py
   • Educational component
   • Demonstrates MITM in key exchange process

4. alert_system.py
   • Triggers security alerts when attacks detected


HOW TO DEMONSTRATE:
───────────────────

STEP 1: Open PowerShell as Administrator
        Right-click PowerShell → "Run as administrator"

STEP 2: Navigate to project folder
        cd "C:\\Projects\\w shield"

STEP 3: Run the system
        python main.py

STEP 4: Generate network activity (in ANOTHER admin PowerShell)
        ping 192.168.29.1 -t
        
        This creates ARP requests that the system monitors.

STEP 5: Stop monitoring (Ctrl+C in main.py terminal)
        The system will show:
        • Total packets captured
        • Unique IPs detected
        • Any suspicious events found
        • Security alerts raised


WHAT GETS DISPLAYED:
────────────────────

✓ Real-time ARP packet monitoring
✓ IP addresses and MAC addresses seen on network
✓ Warnings for suspicious ARP activity
✓ Session statistics when you stop

Example output:
  [REQUEST] 192.168.29.250 → e8:aa:bb:cc:dd:ee
  [REPLY] 192.168.29.1 → f0:ff:aa:bb:cc:dd
  [WARNING] ARP Table Change for 192.168.29.1


WHY THIS MATTERS FOR MITM DETECTION:
────────────────────────────────────

• MITM attackers use ARP spoofing to intercept traffic
• Your system catches these attacks by:
  1. Tracking MAC addresses for each IP
  2. Detecting when MAC changes (sign of spoofing)
  3. Watching for gateway impersonation
  4. Detecting ARP flooding/poisoning

• Real-time monitoring = immediate threat detection
• Risk scoring = fewer false positives


TO SHOW YOUR PROJECT:
─────────────────────

1. Run main.py in admin PowerShell
2. Show how it monitors ARP traffic
3. Point out the 3 detection sensors in arp_detector.py
4. Explain how it calculates risk score
5. Show the statistics when stopped (Ctrl+C)

✓ This demonstrates real security concepts
✓ Shows actual network monitoring
✓ Proves the system works with live WiFi data

""")

print("\nReady? Start with: python main.py")
