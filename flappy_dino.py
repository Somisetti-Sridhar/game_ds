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
        
    
        
        