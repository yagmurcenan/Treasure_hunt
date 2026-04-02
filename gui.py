import os
import tkinter as tk
from PIL import Image, ImageTk
from game import Game
from map_generator import create_map

class GameGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("🏝️ Hazine Avı")
        self.window.geometry("720x800")
        self.window.configure(bg="#e0f7fa")  # Açık, gözü yormayan arka plan

        self.size = 6
        self.cell_size = 90
        game_map = create_map(self.size)
        self.game = Game(game_map)

        base_path = os.path.dirname(__file__)
        self.images = {}
        self.images['player'] = ImageTk.PhotoImage(
            Image.open(os.path.join(base_path, "girl.png")).resize((70,70))
        )
        self.images['treasure'] = ImageTk.PhotoImage(
            Image.open(os.path.join(base_path, "treasure-chest.png")).resize((70,70))
        )
        self.images['trap'] = ImageTk.PhotoImage(
            Image.open(os.path.join(base_path, "net.png")).resize((70,70))
        )
        self.images['hint'] = ImageTk.PhotoImage(
            Image.open(os.path.join(base_path, "bulb.png")).resize((70,70))
        )

        # Başlık
        self.title_label = tk.Label(self.window, text="🏝️ HAZİNE AVI", font=("Arial",32,"bold"),
                                    bg="#e0f7fa", fg="#00796b")
        self.title_label.pack(pady=10)

        # Puan paneli
        self.score_label = tk.Label(self.window, text="Puan: 0", font=("Arial",20,"bold"),
                                    bg="#e0f7fa", fg="#d32f2f", relief="ridge", bd=4, padx=10, pady=5)
        self.score_label.pack(pady=5)

        # Canvas
        canvas_width = self.size * self.cell_size
        canvas_height = self.size * self.cell_size
        self.canvas = tk.Canvas(self.window, width=canvas_width, height=canvas_height,
                                bg="#b2ebf2", highlightthickness=0)
        self.canvas.pack(pady=20)

        # Mesaj paneli
        self.message_label = tk.Label(self.window, text="⬆⬇⬅➡ yön tuşları ile hareket et",
                                      font=("Arial",14), bg="#e0f7fa", fg="#004d40", wraplength=500)
        self.message_label.pack(pady=10)

        # Klavye
        self.window.bind("<Up>", self.move_up)
        self.window.bind("<Down>", self.move_down)
        self.window.bind("<Left>", self.move_left)
        self.window.bind("<Right>", self.move_right)

        self.draw_map()

    def draw_map(self):
        self.canvas.delete("all")
        for i in range(self.size):
            for j in range(self.size):
                x0 = j * self.cell_size
                y0 = i * self.cell_size
                x1 = x0 + self.cell_size
                y1 = y0 + self.cell_size

                # Hücreler daha canlı
                self.canvas.create_rectangle(x0, y0, x1, y1, fill="#80deea", outline="#4dd0e1", width=3)

                cell = self.game.map[i][j]
                if cell == "H_seen":
                    self.canvas.create_image(x0 + self.cell_size//2, y0 + self.cell_size//2, image=self.images['treasure'])
                elif cell == "T_seen":
                    self.canvas.create_image(x0 + self.cell_size//2, y0 + self.cell_size//2, image=self.images['trap'])
                elif cell == "I_seen":
                    self.canvas.create_image(x0 + self.cell_size//2, y0 + self.cell_size//2, image=self.images['hint'])

        # Karakter üstte
        x = self.game.player.y * self.cell_size + self.cell_size//2
        y = self.game.player.x * self.cell_size + self.cell_size//2
        self.canvas.create_image(x, y, image=self.images['player'])

    def update_game(self, direction):
        # Eğer oyun bitmişse hareket engelle
        if self.game.game_over:
            return

        message = self.game.move(direction)
        self.score_label.config(text=f"Puan: {self.game.player.score}")
        self.message_label.config(text=message)
        self.draw_map()

        # Oyun bitti mi kontrol et
        if self.game.game_over:
            self.message_label.config(text=f"Oyun Bitti! Toplam Puan: {self.game.player.score}")
            self.canvas.unbind_all("<Up>")
            self.canvas.unbind_all("<Down>")
            self.canvas.unbind_all("<Left>")
            self.canvas.unbind_all("<Right>")

    def move_up(self, event):
        self.update_game("up")
    def move_down(self, event):
        self.update_game("down")
    def move_left(self, event):
        self.update_game("left")
    def move_right(self, event):
        self.update_game("right")

    def run(self):
        self.window.mainloop()