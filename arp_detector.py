from scapy.all import ARP
import time
from alert_system import raise_alert

arp_table = {}
gateway_ip = "ADD YOUR GATEWAY IP HERE"  

packet_count = 0
start_time = time.time()

# Statistics tracking
stats = {
    "total_packets": 0,
    "alerts_raised": 0,
    "unique_ips": set(),
    "suspicious_events": []
}

def detect_arp(packet):

    global packet_count, start_time

    arp_change = False
    gateway_change = False
    arp_flood = False

    if packet.haslayer(ARP):
        stats["total_packets"] += 1
        
        # DEBUG: Print all ARP packets
        op_type = "REQUEST" if packet[ARP].op == 1 else "REPLY" if packet[ARP].op == 2 else f"OTHER({packet[ARP].op})"
        src_ip = packet[ARP].psrc
        src_mac = packet[ARP].hwsrc
        
        stats["unique_ips"].add(src_ip)
        
        print(f"  [{op_type}] {src_ip} → {src_mac}")
        
        # Process both requests and replies
        if packet[ARP].op in [1, 2]:

            ip = packet[ARP].psrc
            mac = packet[ARP].hwsrc

            # SENSOR 1: ARP TABLE CHANGE
            if ip in arp_table:
                if arp_table[ip] != mac:
                    arp_change = True
                    event = f"ARP Table Change for {ip}"
                    stats["suspicious_events"].append(event)
                    print(f"\n  ⚠️  [WARNING] {event}")
                    print(f"      Old MAC: {arp_table[ip]}")
                    print(f"      New MAC: {mac}\n")

            # SENSOR 2: GATEWAY IMPERSONATION
            if ip == gateway_ip and ip in arp_table and arp_table[ip] != mac:
                gateway_change = True
                event = "GATEWAY IMPERSONATION DETECTED"
                stats["suspicious_events"].append(event)
                print(f"\n  🚨 [HIGH RISK] {event}")
                print(f"      Gateway IP: {ip}")
                print(f"      Spoofed MAC: {mac}\n")

            arp_table[ip] = mac

            # SENSOR 3: ARP FLOOD
            packet_count += 1

            if time.time() - start_time > 10:

                if packet_count > 30:
                    arp_flood = True
                    event = f"ARP Flood (30+ packets in 10s)"
                    stats["suspicious_events"].append(event)
                    print(f"\n  ⚠️  [WARNING] {event}\n")

                packet_count = 0
                start_time = time.time()

            # RISK SCORE
            risk_score = 0

            if arp_change:
                risk_score += 3

            if gateway_change:
                risk_score += 5

            if arp_flood:
                risk_score += 2

            if risk_score >= 5:
                stats["alerts_raised"] += 1
                raise_alert("MITM ATTACK LIKELY DETECTED")


def print_statistics():
    """Print session statistics at the end"""
    print(f"  Total ARP Packets Captured: {stats['total_packets']}")
    print(f"  Unique IP Addresses Seen: {len(stats['unique_ips'])}")
    print(f"  Suspicious Events: {len(stats['suspicious_events'])}")
    print(f"  Security Alerts Raised: {stats['alerts_raised']}")
    
    if stats['suspicious_events']:
        print(f"\n  Events Detected:")
        for event in stats['suspicious_events']:
            print(f"    • {event}")
    
    print("="*60)