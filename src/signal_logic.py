class TrafficSignal:
    def __init__(self, direction: str):
        self.direction = direction
        self.state = "RED"

    def set_green(self):
        self.state = "GREEN"

    def set_red(self):
        self.state = "RED"