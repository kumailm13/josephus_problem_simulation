import tkinter as tk
from tkinter import messagebox
from math import cos, sin, radians

class JosephusApp:
    def __init__(self, master):
        self.master = master
        master.title("Josephus Problem Simulation")

        self.canvas = tk.Canvas(master, width=600, height=600)
        self.canvas.pack()

        self.label = tk.Label(master, text="Enter configuration (n,start,k,direction):")
        self.label.pack()

        self.entry = tk.Entry(master)
        self.entry.pack()

        self.start_button = tk.Button(master, text="Start Simulation", command=self.start_simulation)
        self.start_button.pack()

        self.reset_button = tk.Button(master, text="Reset", command=self.reset_simulation)
        self.reset_button.pack()

        self.players = []
        self.killed_players = []
        self.circle_ids = {}
        self.animation_running = False

    def start_simulation(self):
        config = self.entry.get()
        self.entry.delete(0, tk.END)

        if config:
            self.parse_configuration(config)
        else:
            messagebox.showwarning("Input Error", "Please enter the configuration.")

    def parse_configuration(self, config):
        try:
            n, start, k, direction = map(str.strip, config.split(","))
            n, start, k = int(n), int(start), int(k)
            self.direction = 1 if direction.upper() == 'C' else -1
            
            # Validate the configuration
            if start < 1 or start > n or k < 1 or n < 1:
                raise ValueError("Invalid configuration values.")
                
            # Initialize players
            self.players = list(range(1, n + 1))
            self.killed_players = []
            self.circle_ids = {}
            
            # Draw initial circle with players
            self.draw_circle()
            
            # Start the elimination animation
            self.animation_running = True
            self.animate_elimination(start - 1, k)  # Adjusting for zero-based index
        except ValueError as ve:
            messagebox.showerror("Input Error", str(ve))
        except Exception as e:
            messagebox.showerror("Input Error", "Invalid input format. Please use (n,start,k,direction).")

    def draw_circle(self):
        radius = 200
        center_x = 300
        center_y = 300
        num_players = len(self.players)
        angle_step = 360 / num_players

        # Clear previous drawings
        self.canvas.delete("all")

        for i, player in enumerate(self.players):
            angle = angle_step * i
            x = center_x + radius * cos(radians(angle))
            y = center_y + radius * sin(radians(angle))

            circle_id = self.canvas.create_oval(x - 15, y - 15, x + 15, y + 15, outline="black", fill="white")
            self.circle_ids[player] = circle_id

            self.canvas.create_text(x, y, text=str(player), font=("Helvetica", 14), fill="black")

    def highlight_killed_player(self, player):
        if player in self.players:
            # Get the index of the player to be removed
            index = self.players.index(player)
            radius = 200
            center_x = 300
            center_y = 300
            angle_step = 360 / len(self.players)

            angle = angle_step * index
            x = center_x + radius * cos(radians(angle))
            y = center_y + radius * sin(radians(angle))

            # Remove the outer circle representing the killed player
            self.canvas.delete(self.circle_ids[player])
            del self.circle_ids[player]

            # Remove the player from the list after deletion
            self.players.remove(player)

            # Update the display
            self.canvas.update()

    def animate_elimination(self, index, k):
        if self.animation_running and len(self.players) > 1:
            killed_player = self.players[index]
            self.killed_players.append(killed_player)

            # Highlight the killed player by removing their outer circle
            self.highlight_killed_player(killed_player)

            # Calculate the next index to eliminate
            index = (index + k - 1) % len(self.players)

            # Schedule the next elimination
            self.master.after(1000, self.animate_elimination, index, k)
        elif len(self.players) == 1:
            self.highlightsurvivor(self.players[0])

    def highlight_survivor(self, player):
        index = self.players.index(player)
        radius = 200
        center_x = 300
        center_y = 300
        angle_step = 360 / len(self.players)

        angle = angle_step * index
        x = center_x + radius * cos(radians(angle))
        y = center_y + radius * sin(radians(angle))

        # Highlight survivor
        self.canvas.create_oval(x - 20, y - 20, x + 20, y + 20, fill="green", outline="green")
        
        # Draw the survivor's number in white for contrast
        self.canvas.create_text(x, y, text=str(player), font=("Helvetica", 14), fill="white", weight="bold")

    def reset_simulation(self):
        self.animation_running = False
        self.canvas.delete("all")
        self.players.clear()
        self.killed_players.clear()
        self.circle_ids.clear()

if __name__ == "__main__":
    root = tk.Tk()
    app = JosephusApp(root)
    root.mainloop()