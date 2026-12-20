# Observations

Filenames:
+ `Capture-Claude.pcap`
+ `Capture-Speedtest-T1.pcap`
+ `Capture-Speedtest-T2.pcap`
+ `Capture-Speedtest-T3.pcap`

## Top 2 IP addresses from Statistics --> IPv4 Statistics --> Source and Destination Addresses on WireShark

Generated with `https://www.tablesgenerator.com/markdown_tables`

`Capture-Speedtest-T1.pcap`

| Source IPv4 Address | Count  | Share of all packets this is the source for |
|---------------------|--------|---------------------------------------------|
| 192.168.68.77       | 125229 | 46.94%                                      |
| 199.27.249.234      | 52036  | 19.51%                                      |

| Destination IPv4 Address | Count  | Share of all packets this is the source for |
|--------------------------|--------|---------------------------------------------|
| 192.168.68.77            | 141510 | 53.05%                                      |
| 199.27.249.234           | 104106 | 39.03%                                      |

`Capture-Speedtest-T2.pcap`

| Source IPv4 Address | Count  | Share of all packets this is the source for |
|---------------------|--------|---------------------------------------------|
| 187.14.235.45       | 161413 | 51.73%                                      |
| 192.168.68.77       | 150422 | 48.21%                                      |

| Destination IPv4 Address | Count   | Share of all packets this is the source for |
|--------------------------|---------|---------------------------------------------|
| 192.168.68.77            | 161540  | 51.77%                                      |
| 187.14.235.45            | 150323  | 48.18%                                      |

`Capture-Speedtest-T3.pcap`

| Source IPv4 Address | Count  | Share of all packets this is the source for |
|---------------------|--------|---------------------------------------------|
| 192.168.68.67       | 121051 | 53.84%                                      |
| 199.27.249.234      | 44323  | 19.71%                                      |

| Source IPv4 Address | Count  | Share of all packets this is the source for |
|---------------------|--------|---------------------------------------------|
| 192.168.68.67       | 103271 | 46.13%                                      |
| 199.27.249.234      | 92473  | 41.13%                                      |


# Question 1: What is the likely IP address of the laptop for each trace?
+ What evidence leads you to believe that? For instance, if you know that a Speedtest was being run, is it likely to move significant amounts of data or only a little bit of data. What is the menu item in Wireshark that lets you look from a flow-wise perspective?


# Question 2: Which of the two files do not use a VPN and which file uses a VPN?
+ What evidence leads you to believe that?
+ Think about what is encrypted versus what is visible.


# Question 3: Are there any ARP packets present?
+ Pick one trace that has at least three ARP packets that is not Professor Striegel's laptop. Identify three MAC addresses and the likely IP address for that device if possible.



ARP RFC Scratch Work:

Packet Format:
    Ethernet transmission layer (not necessarily accessible to
         the user):
        48.bit: Ethernet address of destination
        48.bit: Ethernet address of sender
        16.bit: Protocol type = ether_type$ADDRESS_RESOLUTION
    Ethernet packet data:
        16.bit: (ar$hrd) Hardware address space (e.g., Ethernet,
                         Packet Radio Net.)
        16.bit: (ar$pro) Protocol address space.  For Ethernet
                         hardware, this is from the set of type
                         fields ether_typ$<protocol>.
         8.bit: (ar$hln) byte length of each hardware address
         8.bit: (ar$pln) byte length of each protocol address
        16.bit: (ar$op)  opcode (ares_op$REQUEST | ares_op$REPLY)
        nbytes: (ar$sha) Hardware address of sender of this
                         packet, n from the ar$hln field.
        mbytes: (ar$spa) Protocol address of sender of this
                         packet, m from the ar$pln field.
        nbytes: (ar$tha) Hardware address of target of this
                         packet (if known).
        mbytes: (ar$tpa) Protocol address of target.

Pseudocode:

?Do I have the hardware type in ar$hrd?
Yes: (almost definitely)
  [optionally check the hardware length ar$hln]
  ?Do I speak the protocol in ar$pro?
  Yes:
    [optionally check the protocol length ar$pln]
    Merge_flag := false
    If the pair <protocol type, sender protocol address> is
        already in my translation table, update the sender
        hardware address field of the entry with the new
        information in the packet and set Merge_flag to true.
    ?Am I the target protocol address?
    Yes:
      If Merge_flag is false, add the triplet <protocol type,
          sender protocol address, sender hardware address> to
          the translation table.
      ?Is the opcode ares_op$REQUEST?  (NOW look at the opcode!!)
      Yes:
        Swap hardware and protocol fields, putting the local
            hardware and protocol addresses in the sender fields.
        Set the ar$op field to ares_op$REPLY
        Send the packet to the (new) target hardware address on
            the same hardware on which the request was received.


# Question 4: Can you identify the IP address of the router?
+ Pick one trace and try to figure out the router. Hint: Use ARP and the MAC identifiers to help you out.

# Question 5: Are there any DNS packets present?
+ Pick one trace and identify five different host names requested by DNS.
+ What is the primary DNS server being queried? Is it the AP / router? How do you know?

`Capture-Speedtest-T1.pcap`
+ Queries an `A` record from "..."

# Question 6: Identify which trace is which (6 GHz, 2.4 GHz, VPN).
+ Is it possible to directly know from the Wireshark trace if a Wi-Fi link is 6 GHz or 2.4 GHz)? What might you expect for the 6 GHz link versus the 2.4 GHz link in terms of speed? Your answer could be that it is hard to know but you should justify it.

With RTT it's hard to konw. Maybe we can look at like, max burst rate and see if there's a correlation? This is like, teh mast times it's send a second or any spike
