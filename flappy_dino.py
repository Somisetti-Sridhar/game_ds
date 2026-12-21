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
            
    
        
        