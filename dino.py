import tkinter as tk
import random

from collections import deque


class DinoGame:

    WIDTH = 800
    HEIGHT = 300
    GROUND = 250

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Dino copy")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(
            self.root,
            width = self.WIDTH,
            height = self.HEIGHT,
            bg = "#fafafa",
            highlightthickness = 0,
        )
        self.canvas.pack()

        self.high_score = 0

        self.root.bind("<space>", self.jump)
        self.root.bind("<Up>", self.jump)
        self.root.bind("<r>", self.restart)
        self.root.bind("<Escape>", lambda event: self.root.destroy())

        self.reset()
        self.game_loop()

    def reset(self):
        self.dino_x = 60
        self.dino_y = self.GROUND - 40

        self.dino_width = 40
        self.dino_height = 40

        self.velocity = 0
        self.gravity = 0.8
        self.jump_force = -13

        # self.obstacles = []
        self.obstacles = deque()
        self.obstacle_gap = 2

        self.speed = 6
        self.spawn_timer = 80

        self.score = 0
        self.game_over = False

    def jump(self, event = None):
        if not self.game_over:
            if self.dino_y == self.GROUND - self.dino_height:
                self.velocity = self.jump_force

    def update_dino(self):
        self.velocity += self.gravity
        self.dino_y += self.velocity

        ground_position = self.GROUND - self.dino_height

        if self.dino_y >= ground_position:
            self.dino_y = ground_position
            self.velocity = 0

    def spawn_obstacle(self):
        group_size = random.randint(1, 3)
        x = self.WIDTH
        
        for _ in range(group_size):
        
            width = random.randint(15, 30)
            height = random.randint(25, 50)

            obstacle = {
                "x": x,
                "y": self.GROUND - height,
                "width": width,
                "height": height,
            }

            self.obstacles.append(obstacle)
            
            x += width + self.obstacle_gap

    def update_obstacles(self):
        self.spawn_timer -= 1

        if self.spawn_timer <= 0:
            self.spawn_obstacle()
            self.spawn_timer = random.randint(65, 110)

        for obstacle in self.obstacles:
            obstacle["x"] -= self.speed

        # self.obstacles = [
        #     obstacle
        #     for obstacle in self.obstacles
        #     if obstacle["x"] + obstacle["width"] > 0
        # ]
        
        while self.obstacles:
            first = self.obstacles[0]
            
            if first["x"] + first["width"] <= 0:
                self.obstacles.popleft()
            else:
                break

    def check_collison(self):
        for obstacle in self.obstacles:

            horizontal_overlap = (
                self.dino_x < obstacle["x"] + obstacle["width"]
                and
                self.dino_x + self.dino_width > obstacle["x"]
            )

            vertical_overlap = (
                self.dino_y < obstacle["y"] + obstacle["height"]
                and
                self.dino_y + self.dino_height > obstacle["y"]
            )

            if horizontal_overlap and vertical_overlap:
                return True

        return False

    def draw_dino(self):
        x = self.dino_x
        y = self.dino_y

        
        points = [
            (0, 15), (5, 25), (12, 25),
            (18, 15), (18, 0), (40, 0),
            (40, 15), (27, 15), (27, 20),
            (34, 20), (34, 24), (26, 24),
            (26, 32), (30, 32), (30, 40),
            (22, 40), (22, 33), (15, 33),
            (15, 40), (8, 40), (8, 32),
            (0, 25)
        ]

        coordinates = [
            coordinate 
            for px, py in points
            for coordinate in (x+px, y+py)
        ]

        self.canvas.create_polygon(
            coordinates,
            fill = "#535353"
        )

        self.canvas.create_rectangle(
            x+32, y+4,
            x+35, y+7,
            fill = "white",
            outline = ""
        )

    def draw_obstacles(self):
        for obstacle in self.obstacles:
            x = obstacle["x"]
            y = obstacle["y"]
            w = obstacle["width"]
            h = obstacle["height"]

            self.canvas.create_rectangle(
                x + w * 0.35, y,
                x + w * 0.65, y + h,
                fill="#535353",
                outline=""
            )

            self.canvas.create_line(
                x + w * 0.5, y + h * 0.6,
                x, y + h * 0.6,
                x, y + h * 0.25,
                fill="#535353",
                width=5
            )

            self.canvas.create_line(
                x + w * 0.5, y + h * 0.75,
                x + w, y + h * 0.75,
                x + w, y + h * 0.4,
                fill="#535353",
                width=5
            )
            
    def render(self):
        self.canvas.delete("all")
        
        self.canvas.create_line(
            0, self.GROUND,
            self.WIDTH, self.GROUND,
            fill = "#535353",
            width = 2,
        )
        
        self.draw_dino()
        self.draw_obstacles()
        
        self.canvas.create_text(
            self.WIDTH - 20, 25,
            text = f"HI {self.high_score:05d}  {self.score:05d}",
            anchor = "e",
            font = ("consolos", 16, "bold"),
            fill = "#535353",
        )
        
        self.canvas.create_text(
            self.WIDTH // 2, 280,
            text="SPACE: Jump | R: Restart | ESC: Exit",
            font=("consolos", 11),
            fill="#777777"
        )
        
        if self.game_over:
            self.canvas.create_text(
                self.WIDTH // 2, 110,
                text = "G A M E  O V E R",
                font = ("Consolos", 24, "bold"),
                fill = "#535353",
            )
            
            self.canvas.create_text(
                self.WIDTH // 2, 150,
                text = "Press R to restart",
                font = ("Consolos", 14),
                fill = "#535353",
            )
            
    def game_loop(self):
        if not self.game_over:
            
            self.update_dino()
            self.update_obstacles()
            
            if self.check_collison():
                self.game_over = True
                self.high_score = max(self.high_score, self.score)
            else:
                self.score += 1
                self.speed = min(15, 6 + self.score / 500)
                
        self.render()
        
        self.root.after(16, self.game_loop)
        
    def restart(self, event = None):
        self.high_score = max(self.high_score, self.score)
        self.reset()
        
    def run(self):
        self.root.mainloop()
        
if __name__ == "__main__":
    game = DinoGame()
    game.run()

        