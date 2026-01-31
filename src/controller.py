import time
from signal_logic import TrafficSignal


class TrafficController:
    def __init__(self):
        self.signals = {
            "NORTH": TrafficSignal("NORTH"),
            "SOUTH": TrafficSignal("SOUTH"),
            "EAST": TrafficSignal("EAST"),
            "WEST": TrafficSignal("WEST"),
        }

    def emergency_override(self, direction: str):
        for signal in self.signals.values():
            signal.set_red()

        self.signals[direction].set_green()
        time.sleep(5)

        self.reset_signals()

    def reset_signals(self):
        for signal in self.signals.values():
            signal.set_red()