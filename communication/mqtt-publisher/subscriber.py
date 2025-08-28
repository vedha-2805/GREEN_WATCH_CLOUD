import paho.mqtt.client as mqtt
import json
import firebase_admin
from firebase_admin import credentials, firestore

# Initialize Firebase
cred = credentials.Certificate("green-watch-cloud-firebase-adminsdk-fbsvc-f6f1e78953.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

# MQTT settings
broker = "test.mosquitto.org"
port = 1883
topic = "greenwatch/sensors"

# Threshold values
SOIL_MOISTURE_MIN = 400   # if below this, it's too dry
SUNLIGHT_MIN = 300        # if below this, it's low light

def on_connect(client, userdata, flags, rc):
    print("✅ Connected with result code", rc)
    client.subscribe(topic)

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
        print("📩 Received:", data)

        # Save raw sensor data
        db.collection("sensor_data").add(data)
        print("✅ Saved to Firestore: sensor_data")

        # Check soil moisture threshold
        if data["soil_moisture"] < SOIL_MOISTURE_MIN:
            alert = {
                "type": "Soil Moisture Alert",
                "message": f"Soil too dry! Moisture = {data['soil_moisture']}",
                "timestamp": data["timestamp"]
            }
            db.collection("alerts").add(alert)
            print("🚨 Soil moisture alert saved to Firestore!")

        # Check sunlight threshold
        if data["sunlight"] < SUNLIGHT_MIN:
            alert = {
                "type": "Sunlight Alert",
                "message": f"Low sunlight detected! Value = {data['sunlight']}",
                "timestamp": data["timestamp"]
            }
            db.collection("alerts").add(alert)
            print("🌑 Sunlight alert saved to Firestore!")

    except Exception as e:
        print("⚠️ Error:", e)

# Setup MQTT client
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(broker, port, 60)
client.loop_forever()
