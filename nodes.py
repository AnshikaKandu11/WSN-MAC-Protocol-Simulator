
class SensorNode:
    """
    Represents a wireless sensor network node.
    """

    def __init__(self, node_id, initial_energy):

        self.node_id = node_id

        self.initial_energy = initial_energy
        self.energy = initial_energy

        self.packets_sent = 0
        self.packets_received = 0
        self.packets_dropped = 0
        self.generated_packets = 0

        self.total_latency = 0.0

        self.is_alive = True
        self.is_sleeping = False

    def consume_energy(self, amount):
        """Consume battery energy."""

        if not self.is_alive:
            return False

        self.energy -= amount

        if self.energy <= 0:
            self.energy = 0
            self.is_alive = False

        return True

    def send_packet(self, tx_energy):
        """Record a packet transmission."""

        if not self.is_alive:
            return False

        self.packets_sent += 1

        self.consume_energy(tx_energy)

        return True

    def record_delivery(self, latency):
        """Record successful packet delivery and latency."""

        self.packets_received += 1
        self.total_latency += latency

    def receive_packet(self, rx_energy):
        """Record packet reception energy."""

        if not self.is_alive:
            return False

        self.consume_energy(rx_energy)

        if self.is_alive:
            self.packets_received += 1
            return True

        return False

    def get_remaining_energy(self):
        return self.energy

    def get_status(self):

        return {
            "node_id": self.node_id,
            "energy": round(self.energy, 4),
            "packets_sent": self.packets_sent,
            "packets_received": self.packets_received,
            "packets_dropped": self.packets_dropped,
            "alive": self.is_alive
        }
