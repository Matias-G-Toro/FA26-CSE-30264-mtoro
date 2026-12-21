#!/usr/bin/env python3
from scapy.all import *
import sys
import argparse
import scipy # efficient median instead of doing a freq array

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
    parser.add_argument('--prt', '-p',
        help='destination port'
    )
    args = parser.parse_args()
    return args

def count_flags(flags: int) -> int:
    # We found that 194 is the highest integer "flags" value from testing", so we
    # go from 1<<0 to 1<<0
    count = 0
    for i in range(8):
        count += (flags&(1<<i)) != 0
    return count 

args = parse_arguments()

for pcap in "Capture-Speedtest-T1.pcap", "Capture-Speedtest-T3.pcap":
    matching_args = 0 # the deep nesting
    syn = 0 # 1<<1
    rst = 0 # 1<<2
    fin = 0 # 1<<0
    with_flags = 0 # flags != 0
    total_flags = 0 # counting flags function!
    flag_hist = [] # for median
    total_packets = 0 

    for pkt in scapy.utils.PcapReader(pcap):
        total_packets += 1       
        if tcp_info := pkt.getlayer(scapy.layers.inet.TCP):
            syn += (int(tcp_info.flags)&1<<1) != 0
            rst += (int(tcp_info.flags)&1<<2) != 0
            fin += (int(tcp_info.flags)&1<<0) != 0
            with_flags += tcp_info.flags != 0
            total_flags += count_flags(int(tcp_info.flags))
            if ip_info := pkt.getlayer(scapy.layers.inet.IP):
                if (args.dst == ip_info.dst and args.src == ip_info.src and args.prt == tcp_info.dport):
                    matching_args += 1

    print(f"file: {pcap}")
    print(f"matching args to (src ip, dst ip, dst port) = (args.src, args.dst, args.prt): {matching_args}")
    print(f"syn: {syn}")
    print(f"rst: {rst}")
    print(f"fin: {fin}")
    print(f"with_flags: {with_flags}")
    print(f"total_flags: {total_flags}")
    print(f"total packets: {total_packets}")
    print(f"{with_flags / total_packets}% of packets have flags:")
    print(scipy.stats.describe(flag_hist))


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
