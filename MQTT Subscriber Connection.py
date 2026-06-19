import paho.mqtt.client as mqtt
import sqlite3
import json

# Create/open the database
conn = sqlite3.connect("sensor_readings.db")
cursor = conn.cursor()

# Create the table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS readings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    temperature REAL,
    humidity REAL
)
""")

count = 0

# Called whenever a message is received
def on_message(client, userdata, msg):
    global count

    data = json.loads(msg.payload.decode())

    print(f"\nJSON Message {count + 1}")
    print(data)

    # Save to SQLite
    cursor.execute(
        "INSERT INTO readings (temperature, humidity) VALUES (?, ?)",
        (data["temperature"], data["humidity"])
    )
    conn.commit()

    count += 1

    # Stop after 10 messages
    if count == 10:
        print("\n10 JSON messages received and saved to SQLite.")
        client.disconnect()

# Create MQTT client
client = mqtt.Client()

# Register callback
client.on_message = on_message

# Connect to broker
client.connect("broker.hivemq.com", 1883)

# Subscribe to topic
client.subscribe("iot/lab/sensor")

print("Waiting for JSON messages...")

# Start listening
client.loop_forever()

# Close database when finished
conn.close()