# CodeAlpha Basic Network Sniffer

<!-- Observations
Most captured packets used TCP protocol
Many packets were going to destination port 443, indicating HTTPS traffic
Some packets showed No Payload, which is normal for certain control packets
Some payloads appeared as unreadable byte strings because HTTPS traffic is encrypted
Both incoming and outgoing packets were observed -->

## Objective
This project captures live network packets using Python and Scapy, and displays useful packet information for basic network traffic analysis.

## Task Description
The objective of this project is to understand how network packets travel through the network and how protocols work. The program captures packets and displays:
- Source IP
- Destination IP
- Protocol
- Source Port
- Destination Port
- Packet Length
- Payload Length

## Tools Used
- Python
- Scapy
- VS Code

## How to Run
1. Create and activate a virtual environment
2. Install dependencies using:
   python -m pip install scapy
3. Run the script using:
   python sniffer.py
4. Generate internet traffic by opening websites in browser

## Sample Output
The program successfully captured TCP packets and displayed IP addresses, ports, protocols, and packet metadata.

## Learning Outcomes
- Learned basic packet sniffing using Scapy
- Understood source and destination IP analysis
- Observed TCP traffic over HTTPS
- Explored packet and payload structure

## Conclusion
This project provided practical understanding of how network traffic can be captured and analyzed using Python.