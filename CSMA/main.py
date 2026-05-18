from simulator import (
    CSMACDSimulator,
)

from visualizer import (
    show_timeline,
    compare_efficiency,
)


def run_test(name, probability):

    print(
        f"\n\n===== {name.upper()} LOAD ====="
    )

    sim = CSMACDSimulator(
        node_count=4,
        total_time=100,
        packet_probability=probability,
    )

    result = sim.run()

    print("\n=== RESULT ===")

    print(
        f"Success: {result['success']}"
    )

    print(
        f"Collision: {result['collisions']}"
    )

    print(
        f"Idle: {result['idle']}"
    )

    print(
        f"Efficiency: "
        f"{result['efficiency']:.2f}"
    )

    show_timeline(
        result["timeline"],
        f"{name} Load Timeline",
    )

    return result


if __name__ == "__main__":

    results = {}

    # tải nhẹ
    results["Light"] = run_test(
        "Light",
        0.05,
    )

    # tải vừa
    results["Medium"] = run_test(
        "Medium",
        0.2,
    )

    # tải cao
    results["High"] = run_test(
        "High",
        0.5,
    )

    compare_efficiency(results)