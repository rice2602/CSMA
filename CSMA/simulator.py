import random


class CSMACDSimulator:
    """
    Level 1 CSMA/CD simulator

    Mục tiêu:
    - Dễ hiểu logic
    - Không quá realistic
    - Hiểu collision + backoff
    """

    def __init__(
        self,
        node_count=4,
        total_time=100,
        packet_probability=0.2,
        max_backoff_power=10,
    ):

        self.node_count = node_count
        self.total_time = total_time
        self.packet_probability = packet_probability
        self.max_backoff_power = max_backoff_power

        # Tên node cho dễ nhìn
        self.nodes = [chr(65 + i) for i in range(node_count)]

        # Queue packet cho mỗi node
        self.packet_queue = {node: 0 for node in self.nodes}

        # Cooldown backoff
        self.backoff_timer = {node: 0 for node in self.nodes}

        # Số lần collision của node
        self.collision_count = {node: 0 for node in self.nodes}

        # Statistics
        self.successful_transmissions = 0
        self.collisions = 0
        self.idle_slots = 0

        # Timeline cho visualizer
        self.timeline = []

    def generate_packets(self):
        """
        Spawn packet random

        packet_probability:
        0.05 = nhẹ
        0.2 = vừa
        0.5 = cao
        """

        for node in self.nodes:
            if random.random() < self.packet_probability:
                self.packet_queue[node] += 1

    def update_backoff(self):
        """
        Giảm cooldown backoff
        """

        for node in self.nodes:
            if self.backoff_timer[node] > 0:
                self.backoff_timer[node] -= 1

    def get_ready_nodes(self):
        """
        Node nào:
        - có packet
        - không cooldown

        => được phép gửi
        """

        ready = []

        for node in self.nodes:
            if (
                self.packet_queue[node] > 0
                and self.backoff_timer[node] == 0
            ):
                ready.append(node)

        return ready

    def handle_collision(self, ready_nodes):
        """
        Collision xảy ra khi >=2 node gửi cùng lúc
        """

        self.collisions += 1

        print(
            f"💥 COLLISION between {ready_nodes}"
        )

        for node in ready_nodes:

            # tăng collision count
            self.collision_count[node] += 1

            # binary exponential backoff
            k = min(
                self.collision_count[node],
                self.max_backoff_power,
            )

            max_slots = (2 ** k) - 1

            wait_slots = random.randint(
                0,
                max_slots,
            )

            self.backoff_timer[node] = wait_slots

            print(
                f"   {node} waits {wait_slots} slot(s)"
            )

        self.timeline.append("collision")

    def handle_success(self, node):
        """
        Gửi thành công
        """

        self.successful_transmissions += 1

        # gửi xong giảm queue
        self.packet_queue[node] -= 1

        # reset collision count
        self.collision_count[node] = 0

        print(f"✅ {node} transmitted")

        self.timeline.append("success")

    def run(self):
        """
        Main simulation loop
        """

        print("\n=== SIMULATION START ===\n")

        for current_time in range(self.total_time):

            print(f"\n--- Time Slot {current_time} ---")

            # Spawn packet random
            self.generate_packets()

            # Giảm backoff timer
            self.update_backoff()

            # Node nào muốn gửi
            ready_nodes = self.get_ready_nodes()

            # Không ai gửi
            if len(ready_nodes) == 0:
                self.idle_slots += 1
                print("BUS IDLE")

                self.timeline.append("idle")
                continue

            # Collision
            elif len(ready_nodes) > 1:
                self.handle_collision(ready_nodes)

            # Success
            else:
                self.handle_success(
                    ready_nodes[0]
                )

        efficiency = (
            self.successful_transmissions
            / self.total_time
        )

        return {
            "success": self.successful_transmissions,
            "collisions": self.collisions,
            "idle": self.idle_slots,
            "efficiency": efficiency,
            "timeline": self.timeline,
        }