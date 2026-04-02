from player import Player

class Game:
    def __init__(self, game_map):
        self.map = game_map
        self.player = Player()
        self.total_treasures = sum(row.count("H") for row in game_map)
        self.total_traps = sum(row.count("T") for row in game_map)
        self.found_treasures = 0
        self.max_moves = 30
        self.moves_left = self.max_moves
        self.game_over = False

    def move(self, direction):
        if self.game_over:
            return "Oyun zaten bitti!"

        self.moves_left -= 1

        x, y = self.player.x, self.player.y
        if direction == "up" and x > 0:
            x -= 1
        elif direction == "down" and x < len(self.map) - 1:
            x += 1
        elif direction == "left" and y > 0:
            y -= 1
        elif direction == "right" and y < len(self.map[0]) - 1:
            y += 1
        else:
            return "Sınır! O yöne gidemezsiniz."

        self.player.x, self.player.y = x, y
        cell = self.map[x][y]
        message = ""

        if cell == "H":
            self.player.score += 10
            self.map[x][y] = "H_seen"
            self.found_treasures += 1
            message = "💎 Hazine bulundu! +10 Puan"

        elif cell == "T":
            self.player.score -= 5
            self.map[x][y] = "T_seen"
            message = "⚠️ Tuzak! -5 Puan"

        elif cell == "I":
            self.map[x][y] = "I_seen"
            nearest_h = self.find_nearest("H", x, y)
            nearest_t = self.find_nearest("T", x, y)

            hint_msg = ""
            if nearest_h and nearest_t:
                dist_h = abs(nearest_h[0]-x) + abs(nearest_h[1]-y)
                dist_t = abs(nearest_t[0]-x) + abs(nearest_t[1]-y)
                if dist_h <= dist_t:
                    hint_msg = f"Hazine {self.get_direction_text(x, y, *nearest_h)}"
                else:
                    hint_msg = f"Tuzak {self.get_direction_text(x, y, *nearest_t)}"
            elif nearest_h:
                hint_msg = f"Hazine {self.get_direction_text(x, y, *nearest_h)}"
            elif nearest_t:
                hint_msg = f"Tuzak {self.get_direction_text(x, y, *nearest_t)}"
            else:
                hint_msg = "Tüm hazineler ve tuzaklar bulundu!"

            message = f"💡 İpucu: {hint_msg}"

        elif cell == "B":
            message = "Boş alan"

        # Oyun bitişi kontrolü
        if self.found_treasures == self.total_treasures or self.moves_left <= 0:
            self.game_over = True
            message += f" Oyun Bitti! Toplam Puan: {self.player.score}"

        return message

    # ---------------- Yardımcı Fonksiyonlar ----------------

    def find_nearest(self, item, x, y):
        positions = [(i,j) for i,row in enumerate(self.map) for j,val in enumerate(row) if val==item]
        if not positions:
            return None
        positions.sort(key=lambda t: abs(t[0]-x) + abs(t[1]-y))
        return positions[0]

    def get_direction_text(self, x1, y1, x2, y2):
        vertical = ""
        horizontal = ""

        if x2 < x1:
            vertical = "kuzey"
        elif x2 > x1:
            vertical = "güney"

        if y2 < y1:
            horizontal = "batı"
        elif y2 > y1:
            horizontal = "doğu"

        # Tek yön: kuzeyde, güneyde, doğuda, batıda
        if vertical and horizontal:
            return f"{vertical}{horizontal}da"  # kuzeybatıda, güneydoğuda
        elif vertical:
            return f"{vertical}de"              # kuzeyde, güneyde
        elif horizontal:
            return f"{horizontal}da"            # doğuda, batıda
        else:
            return ""  # Aynı konum