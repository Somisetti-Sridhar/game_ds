import tkinter as tk
import random


class FlappyDragon:
    
    WIDTH = 800
    HEIGHT = 300
    GROUND = 280
    CEILING = 20
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Flappy Dragon")
        self.root.resizable(False, False)
        
        self.canvas = tk.Canvas(
            self.root,
            width=self.WIDTH,
            height=self.HEIGHT,
            bg="#fafafa",
            highlightthickness=0,
        )
        self.canvas.pack()
        
        self.high_score = 0
        
        self.root.bind("<space>", self.jump)
        self.root.bind("<Up>", self.jump)
        self.root.bind("<r", self.restart)
        self.root.bind("<Escape>", lambda event: self.root.destroy())
        
        self.reset()
        self.game_loop()
        
    def reset(self):
        self.dragon_x = 60
        self.dragon_y = self.GROUND - self.HEIGHT // 2
        
        self.dragon_width = 40
        self.dragon_height = 40
        
        self.velocity = 0
        self.gravity = 0.6
        self.jump_force = -10
        
        self.obstacles = []
        
        self.speed = 6
        self.spwan_timer  = 50
        
        self.score = 0
        self.game_over = False
        
    def fly(self, event=None):
        if not self.game_over:
            if self.dragon_y > self.GROUND and (self.dragon_y-self.dragon_height) < self.CEILING:
                self.velocity = self.jump_force
                
    def update_dragon(self):
        self.velocity += self.gravity
        self.dino_y += self.velocity
        
    def spawn_obstacle(self):
        gap_height = random.randint(self.dragon_height+self.velocity, 100)
        x = self.WIDTH
        
        width = 35
        top_height = random.randint(20, self.HEIGHT - gap_height - 20)
        bottom_height = self.HEIGHT - top_height - gap_height
        
        top_obstacle = {
            "x": x,
            "y": self.CEILING,
            "width": width,
            "height": top_height,
        }
        
        bottom_obstacle = {
            "x": x,
            "y": top_height + gap_height,
            "width": width,
            "height": bottom_height
        }
        
        self.obstacles.append(top_obstacle)
        self.obstacles.append(bottom_height)
        
    def update_obstacles(self):
        self.spwan_timer -= 1
        
        if self.spwan_timer <= 0:
            self.spawn_obstacle()
            self.spwan_timer = random.randint(45, 65)
            
            for obstacle in self.obstacles:
                obstacle["x"] -= self.speed
                
            self.obstacles = [
                obstacle
                for obstacle in self.obstacles
                if obstacle["x"] + obstacle["width"] > 0
            ]
            
    def check_collision(self):
        for obstacle in self.obstacles:
            
            horizontal_overlap = (
                self.dragon_x < obstacle["x"] + obstacle["width"]
                and 
                self.dragon_x + self.dragon_width > obstacle["x"]
            )
            # to do: formulate logic for top and bottom collision check
            vertical_overlap = (
                self.dragon_y
            )
            
            if horizontal_overlap and vertical_overlap:
                return True
            
        return False
    
    def draw_dragon(self):
        x = self.dino_x
        y = self.dino_y
        # todo: implement dragon using tk
        
    def draw_obstacles(self):
        for obstacle in self.obstacles:
            x = obstacle["x"]
            y = obstacle["y"]
            w = obstacle["width"]
            h = obstacle["height"]
            
        # todo: implement obstacles
        
    def render(self):
        self.canvas.delete("all")
        
        self.canvas.create_line(
            0, self.GROUND,
            self.WIDTH, self.GROUND,
            fill = "#535353",
            width=2,
        )
        
        self.canvas.create_line(
            0, self.CEILING,
            self.WIDTH, self.GROUND,
            fill="#535353",
            width=2,
        )
        
        self.draw_dragon()
        self.draw_obstacles()
        
        self.canvas.create_text(
            self.WIDTH - 20, 25,
            text=f"HI {self.high_score:05d} {self.score:05d}",
            anchor = "e",
            font = ("Consolos", 16, "bold"),
            fill="#535353",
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
                fill = "#C11C1C",
            )
            
        self.canvas.create_text(
            self.WIDTH // 2, 150,
            text = "Press R to restart",
            font = ("Consolos", 14),
            fill = "#535353",
        )
        
        