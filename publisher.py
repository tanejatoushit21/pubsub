
import tkinter as tk
from tkinter import messagebox
import paho.mqtt.client as mqtt

BROKER = "test.mosquitto.org"
PORT = 1883

def publish_message():
    username = username_entry.get()
    tweet = tweet_entry.get()
    hashtag = hashtag_entry.get()

    if not username or not tweet or not hashtag:
        messagebox.showerror("Error", "All fields are required!")
        return

    topic = hashtag.strip()
    msg = f"{username}: {tweet}"

    client.publish(topic, msg)
    messagebox.showinfo("Published", f"Tweet sent to #{topic}")

client = mqtt.Client()
client.connect(BROKER, PORT, 60)

# GUI
window = tk.Tk()
window.title("Twitter Publisher - MQTT")

tk.Label(window, text="Username:").grid(row=0, column=0)
username_entry = tk.Entry(window, width=30)
username_entry.grid(row=0, column=1)

tk.Label(window, text="Tweet Message:").grid(row=1, column=0)
tweet_entry = tk.Entry(window, width=30)
tweet_entry.grid(row=1, column=1)

tk.Label(window, text="Hashtag / Topic:").grid(row=2, column=0)
hashtag_entry = tk.Entry(window, width=30)
hashtag_entry.grid(row=2, column=1)

publish_btn = tk.Button(window, text="Publish Tweet", command=publish_message)
publish_btn.grid(row=3, column=1)

window.mainloop()
