# Actuator Module for Industrial IoT Mock Project

class Actuator:
    def __init__(self, actuator_id, actuator_type):
        self.actuator_id = actuator_id
        self.actuator_type = actuator_type

    def activate(self):
        # Simulate activating the actuator
        return f"Activating {self.actuator_type} actuator {self.actuator_id}"