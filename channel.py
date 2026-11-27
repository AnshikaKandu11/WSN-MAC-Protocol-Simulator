
class WirelessChannel:
    """
    Discrete-event wireless channel with
    overlapping transmission and collision detection.
    """

    def __init__(self, env, tx_duration=0.05):
        self.env = env
        self.tx_duration = tx_duration

        self.active_transmissions = []

        self.total_transmissions = 0
        self.total_collisions = 0
        self.successful_transmissions = 0

    @property
    def is_busy(self):
        return len(self.active_transmissions) > 0

    def transmit(self, node_id):
        """
        Simulate packet transmission as a SimPy event.
        """

        # Allow simultaneous contenders to be evaluated
        yield self.env.timeout(0)

        transmission = {
            "node_id": node_id,
            "collided": False
        }

        # Detect overlapping transmissions
        if self.is_busy:
            transmission["collided"] = True

            for active in self.active_transmissions:
                active["collided"] = True

        self.active_transmissions.append(transmission)
        self.total_transmissions += 1

        yield self.env.timeout(self.tx_duration)

        self.active_transmissions.remove(transmission)

        if transmission["collided"]:
            self.total_collisions += 1
            return False

        self.successful_transmissions += 1
        return True

    def get_channel_stats(self):
        return {
            "total_transmissions": self.total_transmissions,
            "successful_transmissions": self.successful_transmissions,
            "collisions": self.total_collisions
        }
