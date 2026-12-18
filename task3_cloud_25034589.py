#!/usr/bin/env python3
"""
Task 3 - Cloud emulation: Mininet linear topology accessing a render.com site.

Topology summary
----------------
H1 - S3 - S2 - S1 - H2 (three OpenFlow switches, two hosts). A NAT node
provides H1 with access to the public internet so that the student's
render.com static site can be fetched with curl or lynx from an xterm on
H1. The script opens the xterm automatically and prints the two commands
targeting the site URL.

Run as:
    sudo python task3_cloud_25034589.py
"""

from mininet.cli import CLI
from mininet.log import setLogLevel, info
from mininet.net import Mininet
from mininet.node import OVSSwitch, Controller
from mininet.link import TCLink
from mininet.nodelib import NAT
from mininet.term import makeTerm


STUDENT_ID = "25034589"
SITE_URL = "https://uh-7com1076-25034589.onrender.com"


def build_cloud():
    """Build H1-S3-S2-S1-H2 with NAT and launch H1's xterm."""

    net = Mininet(controller=None, switch=OVSSwitch,
                  link=TCLink, autoSetMacs=True)

    info("*** Adding three OpenFlow switches (standalone L2 learning)\n")
    s1 = net.addSwitch("s1", failMode="standalone")
    s2 = net.addSwitch("s2", failMode="standalone")
    s3 = net.addSwitch("s3", failMode="standalone")

    info("*** Adding two hosts\n")
    h1 = net.addHost("h1", ip="10.0.0.1/24",
                     defaultRoute="via 10.0.0.254")
    h2 = net.addHost("h2", ip="10.0.0.2/24",
                     defaultRoute="via 10.0.0.254")

    info("*** Adding NAT for H1 internet access\n")
    # addNAT links nat0 to the first switch (s1) automatically
    nat = net.addNAT("nat0", ip="10.0.0.254", inNamespace=False)
    nat.configDefault()

    info("*** Creating the linear topology H1-S3-S2-S1-H2\n")
    net.addLink(h1, s3)
    net.addLink(s3, s2)
    net.addLink(s2, s1)
    net.addLink(s1, h2)

    info("*** Starting network\n")
    net.start()

    info("\n==============================================================\n")
    info(" Commands to fetch the student's render.com site from H1:\n")
    info("--------------------------------------------------------------\n")
    info("     curl -I %s\n" % SITE_URL)
    info("     lynx %s\n" % SITE_URL)
    info("==============================================================\n\n")

    info("*** Opening xterm on H1\n")
    makeTerm(h1, title="H1 xterm - student %s" % STUDENT_ID)

    info("*** Running CLI (type `h1 curl -I %s`)\n" % SITE_URL)
    CLI(net)

    info("*** Stopping network\n")
    net.stop()


if __name__ == "__main__":
    setLogLevel("info")
    build_cloud()
