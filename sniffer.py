from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw
from datetime import datetime

def process_packet(packet):
    if IP not in packet:
        return

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    src_ip = packet[IP].src
    dst_ip = packet[IP].dst
    protocol = "OTHER"
    src_port = "-"
    dst_port = "-"
    payload_len = 0
    packet_len = len(packet)

    if TCP in packet:
        protocol = "TCP"
        src_port = packet[TCP].sport
        dst_port = packet[TCP].dport
    elif UDP in packet:
        protocol = "UDP"
        src_port = packet[UDP].sport
        dst_port = packet[UDP].dport
    elif ICMP in packet:
        protocol = "ICMP"

    if Raw in packet:
        try:
            payload_len = len(packet[Raw].load)
        except:
            payload_len = 0

    print("=" * 70)
    print(f"Time            : {timestamp}")
    print(f"Source IP       : {src_ip}")
    print(f"Destination IP  : {dst_ip}")
    print(f"Protocol        : {protocol}")
    print(f"Source Port     : {src_port}")
    print(f"Destination Port: {dst_port}")
    print(f"Packet Length   : {packet_len}")
    print(f"Payload Length  : {payload_len}")

print("Starting packet capture...")
print("Generating some internet traffic may help.")
sniff(prn=process_packet, store=False, count=15)
print("Packet sniffing finished.")