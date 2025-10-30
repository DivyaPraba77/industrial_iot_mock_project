# Architecture Diagram

This diagram represents the architecture of the Industrial IoT Mock Project.

```plaintext
+---------------------+
|   Sensor Module     |
| (Vibration, Temp)   |
+---------------------+
          |
          v
+---------------------+
|   Data Processing   |
|   Multi-threading   |
+---------------------+
          |
          v
+---------------------+
| Network Communication|
|   (OPC UA, MQTT)    |
+---------------------+
          |
          v
+---------------------+
| Predictive Maintenance|
|   Machine Learning   |
+---------------------+