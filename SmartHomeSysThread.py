import threading
import time
import random

# ---------------------------------
# Base Appliance Class (Optional)
# ---------------------------------
class Appliance(threading.Thread):
    def __init__(self, name, log_list):
        super().__init__()
        self.name = name
        self.running = True
        self.logs = log_list

    def stop(self):
        self.running = False


# ---------------------------------
# Light Class
# ---------------------------------
class Light(Appliance):
    def run(self):
        while self.running:
            status = random.choice(["ON", "OFF"])
            log = f"Light is {status}"
            print(log)
            self.logs.append(log)
            time.sleep(2)


# ---------------------------------
# AC Class
# ---------------------------------
class AC(Appliance):
    def run(self):
        while self.running:
            temp = random.randint(18, 26)
            log = f"AC running at {temp}°C"
            print(log)
            self.logs.append(log)
            time.sleep(3)


# ---------------------------------
# Washer Class
# ---------------------------------
class Washer(Appliance):
    def run(self):
        while self.running:
            stage = random.choice(["Washing", "Rinsing", "Spinning"])
            log = f"Washer is {stage}"
            print(log)
            self.logs.append(log)
            time.sleep(4)


# ---------------------------------
# Smart Home Hub Class
# ---------------------------------
class SmartHomeHub:
    def __init__(self):
        self.logs = []
        self.appliances = [
            Light("Light", self.logs),
            AC("AC", self.logs),
            Washer("Washer", self.logs)
        ]

    def start_all(self):
        print("\nStarting all appliances...\n")
        for appliance in self.appliances:
            appliance.start()

    def stop_all(self):
        print("\nStopping all appliances...\n")
        for appliance in self.appliances:
            appliance.stop()

        for appliance in self.appliances:
            appliance.join()

    def show_logs(self):
        print("\n--- Smart Home Logs ---")
        for log in self.logs:
            print(log)


# ---------------------------------
# Main Execution
# ---------------------------------
if __name__ == "__main__":
    hub = SmartHomeHub()

    hub.start_all()
    time.sleep(10)  # System runs for some time
    hub.stop_all()
    hub.show_logs()
