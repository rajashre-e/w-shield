from scapy.all import sniff, get_if_list

interfaces = get_if_list()

print("Testing each interface for ARP packets (2 second capture)...\n")

for iface in interfaces:
    print(f"Testing: {iface}")
    packets = []
    
    try:
        sniff(
            iface=iface,
            filter="arp",
            prn=lambda pkt: packets.append(pkt),
            store=False,
            timeout=2
        )
        
        if packets:
            print(f"  ✓ FOUND {len(packets)} ARP PACKETS on this interface!")
            print(f"  --> This is your WiFi interface to use\n")
        else:
            print(f"  ✗ No ARP packets\n")
            
    except Exception as e:
        print(f"  ✗ Error: {str(e)[:60]}\n")

print("Done testing all interfaces.")
