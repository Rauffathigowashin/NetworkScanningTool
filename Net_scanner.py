import scapy.all as scapy
import optparse

# 1.arp request
# 2.broadcast
# 3.response

#for help scapy.ls(ARP())
def user_inpput_func():
    parse_object = optparse.OptionParser()
    parse_object.add_option("--ip", dest="ipaddress", help="IP range (e.g. 10.0.2.1/24)")
    options, args = parse_object.parse_args()
    if not options.ipaddress:
        parse_object.error("[-] Please specify an IP range with --ip (e.g. --ip 10.0.2.1/24)")
    return options.ipaddress

def arp_broadcast_package(ipaddress):
    arp_request_package = scapy.ARP(pdst=ipaddress)
    broadcast_packet = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    combined_packet = broadcast_packet/arp_request_package
    return combined_packet

ip_range = user_inpput_func()
packet = arp_broadcast_package(ip_range)
answered_list, unanswered_list = scapy.srp(packet, timeout=1)
answered_list.summary()