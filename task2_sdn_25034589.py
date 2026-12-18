#!/usr/bin/env python
"""
Task 2 - Software-defined campus ring with ONOS and UDP transfer.

Topology summary
----------------
A closed ring of eight OpenFlow switches spans the new building (rooms A-E),
the old building (rooms F-G) and the server room. Seven PC hosts (H1-H5 in
the new building, H6-H7 in the old building) and two servers (Server at
20.0.0.1/8 and the UDP server at 40.0.0.1/8) connect to the ring. The
network is controlled remotely by ONOS on 127.0.0.1:6653. The script
prints the iperf UDP commands for the 120 s transfer between H6 (student
allocation) and the UDP server on port 5555.

Run as:
    sudo python task2_sdn_25034589.py
"""

from mininet.cli import CLI
from mininet.log import setLogLevel, info
from mininet.net import Mininet
from mininet.node import OVSSwitch, RemoteController
from mininet.link import TCLink


STUDENT_ID = "25034589"
UDP_PORT = 5555
UDP_DURATION = 120
ONOS_IP = "127.0.0.1"
ONOS_PORT = 6653


def build_ring():
    """Construct the eight-switch ring, attach hosts and servers, launch CLI."""

    net = Mininet(controller=RemoteController, switch=OVSSwitch,
                  link=TCLink, autoSetMacs=True)

    info("*** Adding remote controller (ONOS)\n")
    c0 = net.addController("c0", controller=RemoteController,
                           ip=ONOS_IP, port=ONOS_PORT)

    info("*** Adding eight ring switches (one per lecture room + server room)\n")
    s_a = net.addSwitch("s1", protocols="OpenFlow13")  # Room A
    s_b = net.addSwitch("s2", protocols="OpenFlow13")  # Room B
    s_c = net.addSwitch("s3", protocols="OpenFlow13")  # Room C
    s_d = net.addSwitch("s4", protocols="OpenFlow13")  # Room D
    s_e = net.addSwitch("s5", protocols="OpenFlow13")  # Room E
    s_f = net.addSwitch("s6", protocols="OpenFlow13")  # Room F (old building)
    s_g = net.addSwitch("s7", protocols="OpenFlow13")  # Room G (old building)
    s_sr = net.addSwitch("s8", protocols="OpenFlow13")  # Server room

    info("*** Adding seven PC hosts (H6 is the student allocation)\n")
    # Each host uses an on-link default route, so ONOS reactive forwarding can
    # deliver traffic between subnets across the shared layer-2 ring.
    # New building: Class C 192.168.1.0/24
    h1 = net.addHost("h1", ip="192.168.1.1/24", defaultRoute="dev h1-eth0")
    h2 = net.addHost("h2", ip="192.168.1.2/24", defaultRoute="dev h2-eth0")
    h3 = net.addHost("h3", ip="192.168.1.3/24", defaultRoute="dev h3-eth0")
    h4 = net.addHost("h4", ip="192.168.1.4/24", defaultRoute="dev h4-eth0")
    h5 = net.addHost("h5", ip="192.168.1.5/24", defaultRoute="dev h5-eth0")
    # Old building: Class C 192.168.2.0/24
    h6 = net.addHost("h6", ip="192.168.2.6/24", defaultRoute="dev h6-eth0")
    h7 = net.addHost("h7", ip="192.168.2.7/24", defaultRoute="dev h7-eth0")

    info("*** Adding two servers (Server 20.0.0.1/8 and UDP server 40.0.0.1/8)\n")
    server = net.addHost("server", ip="20.0.0.1/8", defaultRoute="dev server-eth0")
    udp = net.addHost("udp", ip="40.0.0.1/8", defaultRoute="dev udp-eth0")

    info("*** Linking hosts to lecture-room switches\n")
    net.addLink(h1, s_a)
    net.addLink(h2, s_b)
    net.addLink(h3, s_c)
    net.addLink(h4, s_d)
    net.addLink(h5, s_e)
    net.addLink(h6, s_f)
    net.addLink(h7, s_g)

    info("*** Linking servers to server-room switch\n")
    net.addLink(server, s_sr)
    net.addLink(udp, s_sr)

    info("*** Closing the ring (each switch has exactly two neighbours)\n")
    net.addLink(s_a, s_b)
    net.addLink(s_b, s_c)
    net.addLink(s_c, s_d)
    net.addLink(s_d, s_e)
    net.addLink(s_e, s_f)
    net.addLink(s_f, s_g)
    net.addLink(s_g, s_sr)
    net.addLink(s_sr, s_a)

    info("*** Building and starting the network\n")
    net.build()
    c0.start()
    for sw in [s_a, s_b, s_c, s_d, s_e, s_f, s_g, s_sr]:
        sw.start([c0])

    info("\n==============================================================\n")
    info(" UDP transfer commands for student %s (H6 -> 40.0.0.1 : %d)\n"
         % (STUDENT_ID, UDP_PORT))
    info("--------------------------------------------------------------\n")
    info(" On the UDP server (xterm udp):\n")
    info("     iperf -s -u -i 1 -p %d\n" % UDP_PORT)
    info(" On H6 (xterm h6):\n")
    info("     iperf -c 40.0.0.1 -u -b 10M -t %d -i 1 -p %d\n"
         % (UDP_DURATION, UDP_PORT))
    info("==============================================================\n\n")

    info("*** Running CLI. Use `xterm h6 udp` and paste the commands above.\n")
    CLI(net)

    info("*** Stopping network\n")
    net.stop()


if __name__ == "__main__":
    setLogLevel("info")
    build_ring()
