from controller import TrafficController


def main():
    controller = TrafficController()

    print("Emergency vehicle detected from EAST direction")
    controller.emergency_override("EAST")

    print("System returned to normal operation")


if __name__ == "__main__":
    main()