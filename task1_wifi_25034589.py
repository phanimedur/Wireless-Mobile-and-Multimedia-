#!/usr/bin/env python
"""
Task 1 - Wi-Fi Networking emulation for the new UH department building.

Topology summary
----------------
Five lecture rooms (A, B, C, D, E) each host a single D-Link DI524 access point
operating in standalone WPA2 mode. The five access points are chained via a
linear wired backbone and five mobile stations (STA1-STA5) roam between the
entrance area and their target lecture rooms.

Run as:
    sudo python task1_wifi_25034589.py
"""

from mininet.log import setLogLevel, info
from mininet.node import Controller
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


# --- Student allocation ----------------------------------------------------
STUDENT_ID = "25034589"
WPA_PASSWORD = STUDENT_ID
SUBNET = "192.168.10"

# --- Room coordinates (metres on the 2D floor plan) ------------------------
POS_ENTRANCE = (10, 10, 0)
POS_ROOM_A = (30, 10, 0)
POS_ROOM_B = (30, 25, 0)
POS_ROOM_C = (30, 40, 0)
POS_ROOM_D = (60, 25, 0)
POS_ROOM_E = (60, 10, 0)


def topology():
    """Build and launch the five-AP Mininet-WiFi emulation."""

    net = Mininet_wifi(controller=Controller)

    info("*** Adding controller\n")
    net.addController("c0")

    info("*** Creating 5 access points (D-Link DI524, WPA2, standalone)\n")
    # Channels 1, 6, 11, 1, 6 give the maximum non-overlapping separation
    # achievable with 2.4 GHz for five APs in close proximity.
    ap_params = dict(
        mode="g",
        failMode="standalone",
        passwd=WPA_PASSWORD,
        encrypt="wpa2",
    )

    ap1 = net.addAccessPoint("ap1", ssid="UH-Room-A", channel="1",
                             position="%d,%d,%d" % POS_ROOM_A, **ap_params)
    ap2 = net.addAccessPoint("ap2", ssid="UH-Room-B", channel="6",
                             position="%d,%d,%d" % POS_ROOM_B, **ap_params)
    ap3 = net.addAccessPoint("ap3", ssid="UH-Room-C", channel="11",
                             position="%d,%d,%d" % POS_ROOM_C, **ap_params)
    ap4 = net.addAccessPoint("ap4", ssid="UH-Room-D", channel="1",
                             position="%d,%d,%d" % POS_ROOM_D, **ap_params)
    ap5 = net.addAccessPoint("ap5", ssid="UH-Room-E", channel="6",
                             position="%d,%d,%d" % POS_ROOM_E, **ap_params)

    info("*** Creating 5 stations with private Class C addresses\n")
    sta1 = net.addStation("sta1", ip="%s.11/24" % SUBNET,
                          position="%d,%d,%d" % POS_ENTRANCE,
                          min_v=1, max_v=5,
                          passwd=WPA_PASSWORD, encrypt="wpa2")
    sta2 = net.addStation("sta2", ip="%s.12/24" % SUBNET,
                          position="%d,%d,%d" % POS_ENTRANCE,
                          min_v=5, max_v=10,
                          passwd=WPA_PASSWORD, encrypt="wpa2")
    sta3 = net.addStation("sta3", ip="%s.13/24" % SUBNET,
                          position="%d,%d,%d" % POS_ENTRANCE,
                          min_v=2, max_v=7,
                          passwd=WPA_PASSWORD, encrypt="wpa2")
    sta4 = net.addStation("sta4", ip="%s.14/24" % SUBNET,
                          position="%d,%d,%d" % POS_ENTRANCE,
                          min_v=2, max_v=7,
                          passwd=WPA_PASSWORD, encrypt="wpa2")
    sta5 = net.addStation("sta5", ip="%s.15/24" % SUBNET,
                          position="%d,%d,%d" % POS_ROOM_E,
                          min_v=2, max_v=7,
                          passwd=WPA_PASSWORD, encrypt="wpa2")

    info("*** Configuring propagation model and node attributes\n")
    net.setPropagationModel(model="logDistance", exp=4)

    info("*** Configuring wifi nodes\n")
    net.configureWifiNodes()

    info("*** Creating linear wired backbone between the APs\n")
    net.addLink(ap1, ap2)
    net.addLink(ap2, ap3)
    net.addLink(ap3, ap4)
    net.addLink(ap4, ap5)

    info("*** Enabling mobility plotting\n")
    net.plotGraph(max_x=100, max_y=60)

    info("*** Starting mobility events\n")
    net.startMobility(time=0, mob_rep=1, reverse=False)

    # STA1: entrance -> room A, between seconds 10 and 20
    net.mobility(sta1, "start", time=10, position="%d,%d,%d" % POS_ENTRANCE)
    net.mobility(sta1, "stop", time=20, position="%d,%d,%d" % POS_ROOM_A)
    # STA2: entrance -> room B, between seconds 30 and 60
    net.mobility(sta2, "start", time=30, position="%d,%d,%d" % POS_ENTRANCE)
    net.mobility(sta2, "stop", time=60, position="%d,%d,%d" % POS_ROOM_B)
    # STA3: entrance -> room C, between seconds 25 and 60
    net.mobility(sta3, "start", time=25, position="%d,%d,%d" % POS_ENTRANCE)
    net.mobility(sta3, "stop", time=60, position="%d,%d,%d" % POS_ROOM_C)
    # STA4: entrance -> room D, between seconds 10 and 20
    net.mobility(sta4, "start", time=10, position="%d,%d,%d" % POS_ENTRANCE)
    net.mobility(sta4, "stop", time=20, position="%d,%d,%d" % POS_ROOM_D)
    # STA5: room E -> entrance, between seconds 10 and 20
    net.mobility(sta5, "start", time=10, position="%d,%d,%d" % POS_ROOM_E)
    net.mobility(sta5, "stop", time=20, position="%d,%d,%d" % POS_ENTRANCE)
    net.stopMobility(time=70)

    info("*** Starting network\n")
    net.build()
    for ap in [ap1, ap2, ap3, ap4, ap5]:
        ap.start([])

    info("*** Running CLI (type `pingall`, `sta1 ping sta2`, etc.)\n")
    CLI(net)

    info("*** Stopping network\n")
    net.stop()


if __name__ == "__main__":
    setLogLevel("info")
    topology()
