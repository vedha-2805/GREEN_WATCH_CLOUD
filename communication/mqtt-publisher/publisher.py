import paho.mqtt.client as mqtt
import time
import random
import json

# MQTT broker details
broker = "broker.hivemq.com"
port = 1883
topic = "greenwatch/sensors"

client = mqtt.Client(protocol=mqtt.MQTTv311)

client.connect(broker, port, 60)

while True:
    # Generate random sensor data
    data = {
        "soil_moisture": random.randint(300, 800),
        "sunlight": random.randint(100, 1000),
        "timestamp": time.time()
    }

    # Publish as JSON string
    payload = json.dumps(data)
    client.publish(topic, payload)
    print(f"Published: {payload}")

    time.sleep(5)  # publish every 5 sec
