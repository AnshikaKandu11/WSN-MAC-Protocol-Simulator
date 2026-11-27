import config

from simulation.simulator import NetworkSimulator
from metrics.performance import PerformanceMetrics
from visualization.graphs import plot_comparison, plot_energy


def run_protocol(protocol_name):
    print(f"\nRunning {protocol_name} simulation...")

    simulator = NetworkSimulator(protocol_name)
    results = simulator.run()

    metrics = PerformanceMetrics(
        results,
        config.SIMULATION_TIME,
        config.PACKET_SIZE
    )

    performance = metrics.get_all_metrics()

    print(f"\n{protocol_name} Results:")
    print(f"Throughput: {performance['throughput']:.2f} bps")
    print(f"Latency: {performance['latency']:.4f} seconds")
    print(f"PDR: {performance['pdr']:.2f}%")
    print(f"Average Energy Consumed: {performance['energy']:.4f} Joules")

    plot_energy(results, protocol_name)

    return results, performance


def main():
    print("Wireless Sensor Network MAC Protocol Simulator")
    print("Number of Nodes:", config.NUM_NODES)

    smac_results, smac_metrics = run_protocol("SMAC")
    csma_results, csma_metrics = run_protocol("CSMA_CA")

    plot_comparison(smac_metrics, csma_metrics)

    print("\nSimulation completed!")
    print("Check the results folder for graphs.")


if __name__ == "__main__":
    main()