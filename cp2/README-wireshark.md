# Question 1: What is the likely IP address of the laptop for each trace?
+ What evidence leads you to believe that? For instance, if you know that a Speedtest was being run, is it likely to move significant amounts of data or only a little bit of data. What is the menu item in Wireshark that lets you look from a flow-wise perspective?


# Question 2: Which of the two files do not use a VPN and which file uses a VPN?
+ What evidence leads you to believe that?
+ Think about what is encrypted versus what is visible.

# Question 3: Are there any ARP packets present?
+ Pick one trace that has at least three ARP packets that is not Professor Striegel's laptop. Identify three MAC addresses and the likely IP address for that device if possible.

# Question 4: Can you identify the IP address of the router?
+ Pick one trace and try to figure out the router. Hint: Use ARP and the MAC identifiers to help you out.

# Question 5: Are there any DNS packets present?
+ Pick one trace and identify five different host names requested by DNS.
+ What is the primary DNS server being queried? Is it the AP / router? How do you know?

# Question 6: Identify which trace is which (6 GHz, 2.4 GHz, VPN).
+ Is it possible to directly know from the Wireshark trace if a Wi-Fi link is 6 GHz or 2.4 GHz)? What might you expect for the 6 GHz link versus the 2.4 GHz link in terms of speed? Your answer could be that it is hard to know but you should justify it.

