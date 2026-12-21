#!/usr/bin/env python3
from scapy.all import *
import sys
import argparse
from collections import Counter # For median, because there's only 2**8 different flag combos

def parse_arguments():
    parser = argparse.ArgumentParser(
        prog='vpn-profiling',
        description='analyze pcap statistics'
    )
    parser.add_argument('--dst', '-s',
        help='source IP address'
    )
    parser.add_argument('--src', '-d',
        help='destination IP address'
    )
    parser.add_argument('--dport', '-p',
        help='destination port'
    )
    args = parser.parse_args()
    return args

args = parse_arguments()

for pcap in "Capture-Speedtest-T1.pcap", "Capture-Speedtest-T3.pcap":
    matching_args = 0 # the deep nesting
    syn = 0 # 1<<1
    rst = 0 # 1<<2
    fin = 0 # 1<<0
    with_flags = 0 # flags != 0
    total_flags = 0 # counting flags function!
    flaq_freqs = dict() # Has an O(2**8 worst case)! getting median function (for fixed set of stuff)!


    for pkt in scapy.utils.PcapReader(pcap):
        if tcp_info := pkt.getlayer(scapy.layers.inet.TCP):
            print("yo")
            print(int(tcp_info.flags) & 1<<2)
            if ip_info := pkt.getlayer(scapy.layers.inet.IP):
                if (args.dst == ip_info.dst and args.src == ip_info.src and args.dport == tcp_info.dport):
                    matching_args += 1
    print(matching_args)


"""
TCP Flag and reserved possibilities
0
{<Flag 2 (S)>, <Flag 4 (R)>, <Flag 16 (A)>, <Flag 17 (FA)>, <Flag 18 (SA)>, <Flag 20 (RA)>, <Flag 24 (PA)>, <Flag 25 (FPA)>}
{0}
0
{<Flag 2 (S)>, <Flag 194 (SEC)>, <Flag 4 (R)>, <Flag 16 (A)>, <Flag 17 (FA)>, <Flag 18 (SA)>, <Flag 20 (RA)>, <Flag 24 (PA)>, <Flag 25 (FPA)>}
{0}
"""

"""
server_to_client, client_to_server = 0,0
client_addr,server_addr = "10.33.154.65", "129.74.152.86"
for pkt in scapy.utils.PcapReader("./Cap-HW5.pcap"):
    if tcp_info := pkt.getlayer(scapy.layers.inet.TCP):
        if type(tcp_info.payload) == scapy.packet.NoPayload: #(not type Raw)
            ip_info = pkt.getlayer(scapy.layers.inet.IP)
            server_to_client += ip_info.src == server_addr and ip_info.dst == client_addr
            client_to_server += ip_info.src == client_addr and ip_info.dst == server_addr
print("Pure ACKs:")
print(f"client->server: {client_to_server}")
print(f"server->client: {server_to_client}")
"""
