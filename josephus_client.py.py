import socket
import tkinter as tk
import time

# Function to handle communication with C++ server
def receive_updates():
    global status_label
    while True:
        data = client_socket.recv(1024).decode()
        if data.startswith("winner="):
            winner = data.split('=')[1]
            status_label.config(text=f"Player {winner} is the winner!")
            break
        else:
            parts = data.split(";")
            alive = parts[0].split('=')[1].split(',')
            killed = parts[1].split('=')[1]

            status_label.config(text=f"Player {killed} was killed.\nPlayers still alive: {', '.join(alive)}")
            window.update()
            time.sleep(2)

# Setup socket connection
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('127.0.0.1', 8080))

# Send initial player configuration to C++ server
n = 5  # Number of players
start = 1  # Starting player
k = 2  # Number of skips
dir = 'C'  # Direction (Clockwise)

config = f"{n},{start},{k},{dir}"
client_socket.send(config.encode())

# GUI setup
window = tk.Tk()
window.title("Josephus Problem Graphical Simulation")
status_label = tk.Label(window, text="Waiting for updates...")
status_label.pack(padx=20, pady=20)

# Start receiving updates from the C++ program
window.after(100, receive_updates)
window.mainloop()

client_socket.close()
