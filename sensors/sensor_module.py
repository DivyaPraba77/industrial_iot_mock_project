# Sensor Module for Industrial IoT Mock Project

class Sensor:
    def __init__(self, sensor_id, sensor_type):
        self.sensor_id = sensor_id
        self.sensor_type = sensor_type

    def read_data(self):
        # Simulate reading data from the sensor
        return f"Data from {self.sensor_type} sensor {self.sensor_id}"