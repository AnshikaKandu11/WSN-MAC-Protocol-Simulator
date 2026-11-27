
"""
Configuration settings for WSN MAC Protocol Simulator.
"""

# Network Configuration
NUM_NODES = 20
SIMULATION_TIME = 100  # seconds

# Packet Configuration
PACKET_SIZE = 512  # bytes
PACKET_INTERVAL = 2  # seconds

# Network Configuration
TOPOLOGY = "star"

# Energy Configuration (Joules)
INITIAL_ENERGY = 10.0
TX_ENERGY = 0.05
RX_ENERGY = 0.02
IDLE_ENERGY = 0.001
SLEEP_ENERGY = 0.0001

# S-MAC Duty Cycling
DUTY_CYCLE = 0.2
SLEEP_INTERVAL = 0.8
LISTEN_INTERVAL = 0.2

# CSMA/CA Configuration
BACKOFF_MIN = 0.01
BACKOFF_MAX = 0.1
MAX_RETRIES = 4

# Simulation Settings
RANDOM_SEED = 42
