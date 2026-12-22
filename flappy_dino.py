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

        self.root.bind("<space>", self.fly)
        self.root.bind("<Up>", self.fly)
        self.root.bind("<r>", self.restart)
        self.root.bind("<Escape>", lambda event: self.root.destroy())

        self.reset()
        self.game_loop()

    def reset(self):
        self.dragon_width = 40
        self.dragon_height = 40

        self.dragon_x = 60
        self.dragon_y = (self.CEILING + self.GROUND - self.dragon_height) / 2

        self.velocity = 0
        self.gravity = 0.6
        self.jump_force = -10

        self.obstacles = []

        self.speed = 6
        self.spawn_timer = 50

        self.score = 0
        self.started = False
        self.game_over = False

    def fly(self, event=None):
        if not self.game_over:
            self.started = True
            self.velocity = self.jump_force

    def update_dragon(self):
        self.velocity += self.gravity
        self.dragon_y += self.velocity

        dragon_top = self.dragon_y
        dragon_bottom = self.dragon_y + self.dragon_height

        if dragon_top <= self.CEILING or dragon_bottom >= self.GROUND:
            self.game_over = True

    def spawn_obstacle(self):
        gap_height = random.randint(100, 140)
        playable_height = self.GROUND - self.CEILING

        x = self.WIDTH
        width = 35

        top_height = random.randint(20, playable_height - gap_height - 20)

        bottom_height = playable_height - top_height - gap_height

        top_obstacle = {
            "x": x,
            "y": self.CEILING,
            "width": width,
            "height": top_height,
        }

        bottom_obstacle = {
            "x": x,
            "y": self.CEILING + top_height + gap_height,
            "width": width,
            "height": bottom_height,
        }

        self.obstacles.append(top_obstacle)
        self.obstacles.append(bottom_obstacle)

    def update_obstacles(self):
        self.spawn_timer -= 1

        if self.spawn_timer <= 0:
            self.spawn_obstacle()
            self.spawn_timer = random.randint(45, 65)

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
                and self.dragon_x + self.dragon_width > obstacle["x"]
            )

            vertical_overlap = (
                self.dragon_y < obstacle["y"] + obstacle["height"]
                and self.dragon_y + self.dragon_height > obstacle["y"]
            )

            if horizontal_overlap and vertical_overlap:
                return True

        return False

    def draw_dragon(self):
        x = self.dragon_x
        y = self.dragon_y

        color = "#535353"

        def polygon(points, fill=color):
            coordinates = [
                coordinate for px, py in points for coordinate in (x + px, y + py)
            ]

            self.canvas.create_polygon(
                coordinates,
                fill=fill,
                outline="",
            )

        # Curved tail
        polygon(
            [
                (17, 26),
                (8, 29),
                (3, 25),
                (0, 16),
                (2, 28),
                (8, 34),
                (19, 32),
            ]
        )

        # Dragon wing
        polygon(
            [
                (15, 24),
                (7, 4),
                (17, 9),
                (22, 1),
                (25, 12),
                (30, 17),
                (22, 15),
                (24, 26),
            ]
        )

        # Body
        self.canvas.create_oval(
            x + 12,
            y + 18,
            x + 32,
            y + 34,
            fill=color,
            outline="",
        )

        # Neck, head and snout
        polygon(
            [
                (25, 27),
                (25, 14),
                (30, 10),
                (36, 12),
                (40, 16),
                (40, 21),
                (32, 21),
                (29, 29),
            ]
        )

        # Horns
        polygon(
            [
                (28, 13),
                (26, 4),
                (32, 11),
                (34, 5),
                (36, 13),
            ]
        )

        # Legs and claws
        polygon(
            [
                (17, 29),
                (15, 36),
                (21, 36),
                (23, 33),
                (27, 33),
                (28, 38),
                (34, 38),
                (31, 29),
            ]
        )

        # Wing details
        self.canvas.create_line(
            x + 12,
            y + 10,
            x + 19,
            y + 15,
            x + 22,
            y + 23,
            fill="#909090",
        )

        self.canvas.create_line(
            x + 22,
            y + 5,
            x + 22,
            y + 23,
            fill="#909090",
        )

        # Eye
        self.canvas.create_rectangle(
            x + 33,
            y + 14,
            x + 36,
            y + 17,
            fill="white",
            outline="",
        )

        # Pupil
        self.canvas.create_rectangle(
            x + 35,
            y + 15,
            x + 36,
            y + 17,
            fill=color,
            outline="",
        )

        # Mouth
        self.canvas.create_line(
            x + 35,
            y + 19,
            x + 40,
            y + 19,
            fill="#fafafa",
        )

    def draw_obstacles(self):
        for obstacle in self.obstacles:
            x = obstacle["x"]
            y = obstacle["y"]
            w = obstacle["width"]
            h = obstacle["height"]

            self.canvas.create_rectangle(
                x,
                y,
                x + w,
                y + h,
                fill="#535353",
                outline="",
            )

    def render(self):
        self.canvas.delete("all")

        # Ground
        self.canvas.create_line(
            0,
            self.GROUND,
            self.WIDTH,
            self.GROUND,
            fill="#535353",
            width=2,
        )

        # Ceiling
        self.canvas.create_line(
            0,
            self.CEILING,
            self.WIDTH,
            self.CEILING,
            fill="#535353",
            width=2,
        )

        self.draw_dragon()
        self.draw_obstacles()

        # Scoreboard
        self.canvas.create_text(
            self.WIDTH - 20,
            30,
            text=f"HI {self.high_score:05d} {self.score:05d}",
            anchor="e",
            font=("Consolas", 16, "bold"),
            fill="#535353",
        )

        # Controls
        self.canvas.create_text(
            self.WIDTH // 2,
            290,
            text="SPACE: Fly | R: Restart | ESC: Exit",
            font=("Consolas", 11),
            fill="#777777",
        )

        # Start screen
        if not self.started:
            self.canvas.create_text(
                self.WIDTH // 2,
                self.HEIGHT // 2,
                text="Press SPACE to start",
                font=("Consolas", 20, "bold"),
                fill="#535353",
            )

        # Game over screen
        if self.game_over:
            self.canvas.create_text(
                self.WIDTH // 2,
                110,
                text="G A M E  O V E R",
                font=("Consolas", 24, "bold"),
                fill="#C11C1C",
            )

            self.canvas.create_text(
                self.WIDTH // 2,
                150,
                text="Press R to restart",
                font=("Consolas", 14),
                fill="#535353",
            )

    def game_loop(self):
        if self.started and not self.game_over:

            self.update_dragon()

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
    game = FlappyDragon()
    game.run()
