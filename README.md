
# Wireless Sensor Network MAC Protocol Simulator

## Project Overview

The Wireless Sensor Network (WSN) MAC Protocol Simulator is a Python-based simulation project designed to compare the performance of two MAC protocols:

1. S-MAC (Sensor-MAC)
2. CSMA/CA (Carrier Sense Multiple Access with Collision Avoidance)

The simulator uses a discrete-event simulation approach with SimPy to model packet transmission between 20 wireless sensor nodes and a base station.

## Objectives

- Simulate wireless sensor network communication.
- Implement simplified duty-cycled S-MAC.
- Implement unslotted CSMA/CA.
- Analyze packet transmission and collisions.
- Compare network performance using graphs.

## Technologies Used

- Python
- SimPy
- NumPy
- Pandas
- Matplotlib

## Features

- Simulation of 20 sensor nodes.
- Discrete-event simulation.
- Duty-cycled S-MAC protocol with scheduled transmission slots.
- CSMA/CA protocol with random backoff.
- Packet transmission and collision modeling.
- Energy consumption tracking.
- Automatic performance graph generation.

## Performance Metrics

The simulator evaluates:

- Throughput (bps)
- Average Latency (seconds)
- Packet Delivery Ratio (PDR)
- Average Energy Consumption (Joules)

## Project Structure

```text
WSN_MAC_Simulator/
│
├── main.py
├── config.py
├── nodes.py
├── channel.py
│
├── protocols/
│   ├── __init__.py
│   ├── smac.py
│   └── csma_ca.py
│
├── simulation/
│   ├── __init__.py
│   └── simulator.py
│
├── metrics/
│   ├── __init__.py
│   └── performance.py
│
├── visualization/
│   ├── __init__.py
│   └── graphs.py
│
├── results/
├── requirements.txt
└── README.md
```

## Installation

Install the required libraries:

```bash
py -m pip install -r requirements.txt
```

## Run the Project

Execute the following command:

```bash
py main.py
```

The simulation will execute both protocols and generate comparison graphs inside the results folder.

## Sample Simulation Results

| Metric | S-MAC | CSMA/CA |
|---|---:|---:|
| Throughput | 23961.60 bps | 35594.24 bps |
| Latency | 0.9859 sec | 0.1312 sec |
| PDR | 86.03% | 91.96% |
| Energy Consumption | 1.5319 J | 2.2725 J |

*Note: These values are from one simulation run and may vary if the configuration changes.*

## Output Graphs

The results folder contains:

1. Throughput Comparison
2. Latency Comparison
3. PDR Comparison
4. Energy Consumption Comparison
5. S-MAC Node-wise Energy Graph
6. CSMA/CA Node-wise Energy Graph

## Conclusion

The simulation compares S-MAC and CSMA/CA based on throughput, latency, packet delivery ratio, and energy consumption.

In the current simulation run, CSMA/CA achieved higher throughput and packet delivery ratio with lower latency, while S-MAC consumed less energy.

## Author

Anshika Kandu
