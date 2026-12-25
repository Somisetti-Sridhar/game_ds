import tkinter as tk
import random

from collections import deque

class Snake:
    
    WIDTH = 800
    HEIGHT = 300
    GROUND = 280
    
    CELL = 20
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Snake Game")
        self.root.resizable(False, False)
        
        self.canvas = tk.Canvas(
            self.root,
            width=self.WIDTH,
            height=self.HEIGHT,
            bg="#fafafa",
            highlightthickness=0,
        )
        self.canvas.pack()
        
        self.high-score = 0
        
        self.root.bind("<Up>", self.move)
        self.root.bind("<Right>", self.move)
        self.root.bind("<Down>", self.move)
        self.root.bind("<Left>", self.move)
        
        self.root.bind("<r>", self.restart)
        self.root.bind("<Escape>", lambda event: self.root.destroy())
        
        self.reset()
        self.game_loop()
        
    def reset(self):
        self.snake = deque()
        
        self.snake_width = 20
        self.snake_cell = 20
        
        self.snake_initial_x = (self.WIDTH // self.CELL) // 2
        self.snake_inital_y = (self.HEIGHT // self.CELL) // 2
        
        for i in range(5):
            self.snake.appendleft(self.snake_initial_x + i, self.snake_inital_y)
            
        self.speed = 6
        self.direction = (1, 0)
        
        self.columns = self.WIDTH // self.CELL
        self.rows = self.HEIGHT // self.CELL
        
        self.score = 0
        self.started = False
        self.game_over = False
        
    def move(self, event=None):
        self.directions = {
            "Up": (0, -1),
            "Right": (1, 0),
            "Down": (0, 1),
            "Left": (-1, 0)
        }
        
        self.old_direction = self.direction
        self.direction = self.direction[event.strip("<").strip(">")]
        
    def update_snake(self):
        if self.old_direction ==  -self.direction:
            self.direction = self.old_direction
        
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        
        new_head = head_x + dx, head_y + dy
        self.snake.appendleft(new_head)
        self.snake.pop()
        
    def spawn_fruit(self):
        fruit_x = random.randint(0,self.columns)
        fruit_y = random.randint(0, self.rows)
        
        if (fruit_x, fruit_y) in self.snake:
            self.spawn_fruit()
            
    def eat_fruit(self):
        if self.old_direction ==  -self.direction:
            self.direction = self.old_direction
            
            head_x, head_y = self.snake[0]
            dx, dy = self.direction
            
            new_head = head_x + dx, head_y + dy
            self.snake.appendleft(new_head)
            
            
    # todo: implement snake and others
    
    def game_loop(self):
        if self.started and not self.game_over:

            self.update_snake()

            if not self.game_over:
                self.update_obstacles()

                if self.check_collision():
                    self.game_over = True

            if self.game_over:
                self.high_score = max(self.high_score, self.score)
            else:
                self.score += 1
                self.speed = min(15, 6 + self.score / 1000)

        self.render()

        self.root.after(16, self.game_loop)
        
    def restart(self, event=None):
        self.high_score = max(self.high_score, self.score)
        self.reset()

    def run(self):
        self.root.mainloop()
        
if __name__ == "__main__":
    game = Snake()
    game.run()        
        
        
        
        