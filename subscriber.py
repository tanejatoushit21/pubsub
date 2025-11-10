import tkinter as tk
from tkinter import messagebox
import paho.mqtt.client as mqtt

BROKER = "test.mosquitto.org"
PORT = 1883

def on_message(client, userdata, msg):
    message = msg.payload.decode()
    tweet_list.insert(tk.END, f"#{msg.topic}: {message}")

def subscribe_topic():
    topic = topic_entry.get().strip()
    if topic == "":
        messagebox.showerror("Error", "Enter a hashtag to subscribe")
        return
    client.subscribe(topic)
    tweet_list.insert(tk.END, f"Subscribed to #{topic}")

def unsubscribe_topic():
    topic = topic_entry.get().strip()
    if topic == "":
        messagebox.showerror("Error", "Enter a hashtag to unsubscribe")
        return
    client.unsubscribe(topic)
    tweet_list.insert(tk.END, f"Unsubscribed from #{topic}")

def start_mqtt():
    client.loop_start()

client = mqtt.Client()
client.on_message = on_message
client.connect(BROKER, PORT, 60)

# GUI
window = tk.Tk()
window.title("Twitter Subscriber - MQTT")

tk.Label(window, text="Hashtag / Topic:").grid(row=0, column=0)
topic_entry = tk.Entry(window, width=30)
topic_entry.grid(row=0, column=1)

subscribe_btn = tk.Button(window, text="Subscribe", command=subscribe_topic)
subscribe_btn.grid(row=1, column=0)

unsubscribe_btn = tk.Button(window, text="Unsubscribe", command=unsubscribe_topic)
unsubscribe_btn.grid(row=1, column=1)

tweet_list = tk.Listbox(window, width=50, height=15)
tweet_list.grid(row=2, columnspan=2)

start_mqtt()
window.mainloop()
