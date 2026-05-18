import matplotlib.pyplot as plt


def show_timeline(timeline, title):
    """
    Minh họa BUS state
    """

    mapping = {
        "idle": 0,
        "success": 1,
        "collision": 2,
    }

    y = [
        mapping[state]
        for state in timeline
    ]

    plt.figure(figsize=(12, 4))

    plt.plot(y)

    plt.yticks(
        [0, 1, 2],
        [
            "Idle",
            "Success",
            "Collision",
        ],
    )

    plt.title(title)
    plt.xlabel("Time Slot")
    plt.ylabel("Bus State")

    plt.grid(True)

    plt.show()


def compare_efficiency(results):
    """
    So sánh tải nhẹ/vừa/cao
    """

    names = list(results.keys())

    values = [
        results[x]["efficiency"]
        for x in names
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(names, values)

    plt.title(
        "Channel Efficiency"
    )

    plt.ylabel("Efficiency")

    plt.show()