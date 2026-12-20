#!/usr/bin/env python3
from scapy.all import *
import sys
import argparse
# TODO: Maybe get fancy with "IPv4 address"

def parse_arguments():
    parser = argparse.ArgumentParser(
        prog='vpn-profiling',
        description='analyze pcap statistics'
    )
    parser.add_arguments('--dst', '-s',
        help='source IP address'
    )
    parser.add_arguments('--src', '-d',
        help='destination IP address'
    )
    parser.add_arguments('--prt', '-p',
        help='destination port'
    )
    args = parser.parse_args()
    return args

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
