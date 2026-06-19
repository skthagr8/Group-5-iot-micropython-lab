from umqtt.simple import MQTTClient
import network
import dht
import machine
import time
import json

ssid = "Redmi"
password = "12345678"

broker = "broker.hivemq.com"
topic = b"iot/lab/sensor"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(ssid,password)

while not wifi.isconnected():
    pass

client = MQTTClient("TTGO", broker)
client.connect()

sensor = dht.DHT22(machine.Pin(23))

while True:

    sensor.measure()

    payload = {
        "temperature": sensor.temperature(),
        "humidity": sensor.humidity()
    }

    message = json.dumps(payload)

    client.publish(topic, message)

    print(message)

    time.sleep(5)