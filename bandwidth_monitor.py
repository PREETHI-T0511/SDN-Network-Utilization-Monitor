from pox.core import core
import pox.openflow.libopenflow_01 as of
from pox.lib.util import dpid_to_str

# Logger for printing controller messages
log = core.getLogger()

class BandwidthMonitor(object):
    """
    Controller module that monitors bandwidth usage
    by reading port statistics from switches.
    """

    def __init__(self, connection):
        # Store connection to switch
        self.connection = connection
        connection.addListeners(self)

    def _handle_PortStatsReceived(self, event):
        """
        Triggered when switch sends port statistics.
        Displays transmitted and received bytes.
        """
        for stat in event.stats:
            log.info("Switch %s Port %s TxBytes=%s RxBytes=%s",
                     dpid_to_str(event.connection.dpid),
                     stat.port_no,
                     stat.tx_bytes,
                     stat.rx_bytes)

    def _handle_ConnectionUp(self, event):
        """
        Triggered when a switch connects to the controller.
        Requests port statistics.
        """
        log.info("Switch %s connected", dpid_to_str(event.connection.dpid))
        event.connection.send(of.ofp_stats_request(body=of.ofp_port_stats_request()))

def launch():
    """
    Launch function called by POX when module starts.
    """
    def start_switch(event):
        BandwidthMonitor(event.connection)

    core.openflow.addListenerByName("ConnectionUp", start_switch)
