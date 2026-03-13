from scapy.all import sniff
from arp_detector import detect_arp, print_statistics
from dh_simulation import diffie_hellman_demo
import signal

INTERFACE = "ADD YOUR OWN INTERFACE NAME HERE"  

print("="*60)
print("  WIFI MITM ATTACK DETECTION SYSTEM")
print("="*60)

print("\n[1] Running Diffie-Hellman Key Exchange Demo...")
diffie_hellman_demo()

print("\n[2] Starting Network Monitoring...")
print(f"    Interface: WiFi")
print(f"    Filter: ARP packets")
print(f"    Status: LISTENING\n")
print("="*60)
print("  REAL-TIME ARP MONITORING")
print("="*60 + "\n")

def signal_handler(sig, frame):
    print("\n\n" + "="*60)
    print("  MONITORING STOPPED - SESSION REPORT")
    print("="*60)
    print_statistics()
    exit(0)

signal.signal(signal.SIGINT, signal_handler)

sniff(
    iface=INTERFACE,
    filter="arp",
    prn=detect_arp,
    store=False
)






# from scapy.all import sniff, get_if_list

# interfaces = get_if_list()

# for i in interfaces:
#     print("Testing:", i)
#     sniff(iface=i, count=5)
#     print("----")

# print("Done testing interfaces.")

# Testing: \Device\NPF_{75FE7696-2727-4323-94D3-635573E37C0B}