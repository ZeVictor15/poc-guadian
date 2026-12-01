import random
import tkinter as tk


CELL_SIZE = 20
GRID_WIDTH = 30
GRID_HEIGHT = 20
WIDTH = CELL_SIZE * GRID_WIDTH
HEIGHT = CELL_SIZE * GRID_HEIGHT
INITIAL_DELAY = 125

BACKGROUND = "#9bbc0f"
SNAKE_COLOR = "#0f380f"
FOOD_COLOR = "#306230"
GRID_COLOR = "#94b00e"
PHONE_COLOR = "#c8c9a5"
PHONE_DARK = "#777b65"
PHONE_LIGHT = "#e3e3c2"


class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Nokia 3310 - Snake")
        self.root.resizable(False, False)
        self.root.configure(bg="#252820")

        self.phone = tk.Frame(
            root,
            bg=PHONE_COLOR,
            padx=24,
            pady=16,
            highlightthickness=2,
            highlightbackground="#0e100d",
        )
        self.phone.pack(padx=20, pady=20)

        branding = tk.Frame(self.phone, bg=PHONE_COLOR)
        branding.pack(fill="x", pady=(0, 10))
        tk.Label(
            branding,
            text="NOKIA",
            font=("Arial", 23, "bold"),
            fg="#33382d",
            bg=PHONE_COLOR,
        ).pack(side="left")
        tk.Label(
            branding,
            text="3310",
            font=("Courier New", 10, "bold"),
            fg="#555947",
            bg=PHONE_COLOR,
        ).pack(side="right", anchor="s", pady=5)

        screen = tk.Frame(
            self.phone,
            bg="#41483c",
            padx=9,
            pady=9,
            highlightthickness=2,
            highlightbackground="#777b65",
        )
        screen.pack()

        self.score_label = tk.Label(
            screen,
            text="SCORE 00000",
            font=("Courier New", 12, "bold"),
            fg=SNAKE_COLOR,
            bg=BACKGROUND,
            anchor="w",
            padx=8,
            pady=5,
        )
        self.score_label.pack(fill="x", pady=(0, 6))

        self.canvas = tk.Canvas(
            screen,
            width=WIDTH,
            height=HEIGHT,
            bg=BACKGROUND,
            highlightthickness=2,
            highlightbackground="#66734a",
        )
        self.canvas.pack()

        controls = tk.Canvas(
            self.phone,
            width=WIDTH,
            height=82,
            bg=PHONE_COLOR,
            highlightthickness=0,
        )
        controls.pack(pady=(8, 0))
        controls.create_oval(
            WIDTH // 2 - 48,
            7,
            WIDTH // 2 + 48,
            69,
            fill=PHONE_DARK,
            outline="#555947",
            width=2,
        )
        controls.create_oval(
            WIDTH // 2 - 38,
            12,
            WIDTH // 2 + 38,
            64,
            fill=PHONE_LIGHT,
            outline="#b1b397",
        )
        controls.create_text(
            WIDTH // 2,
            38,
            text="▲\n◀  ●  ▶\n▼",
            font=("Courier New", 10, "bold"),
            fill="#444a39",
            justify="center",
        )
        controls.create_text(
            WIDTH // 2 - 120,
            38,
            text="MENU\nENTER",
            font=("Courier New", 8, "bold"),
            fill="#555947",
            justify="center",
        )
        controls.create_text(
            WIDTH // 2 + 120,
            38,
            text="BACK\nPAUSE",
            font=("Courier New", 8, "bold"),
            fill="#555947",
            justify="center",
        )
        controls.create_line(
            WIDTH // 2 - 74, 38, WIDTH // 2 - 38, 38, fill="#777b65", width=4
        )
        controls.create_line(
            WIDTH // 2 + 38, 38, WIDTH // 2 + 74, 38, fill="#777b65", width=4
        )

        self.root.bind("<Up>", lambda event: self.change_direction("Up"))
        self.root.bind("<Down>", lambda event: self.change_direction("Down"))
        self.root.bind("<Left>", lambda event: self.change_direction("Left"))
        self.root.bind("<Right>", lambda event: self.change_direction("Right"))
        self.root.bind("w", lambda event: self.change_direction("Up"))
        self.root.bind("s", lambda event: self.change_direction("Down"))
        self.root.bind("a", lambda event: self.change_direction("Left"))
        self.root.bind("d", lambda event: self.change_direction("Right"))
        self.root.bind("<space>", self.toggle_pause)
        self.root.bind("<Return>", self.start_or_restart)

        self.reset()
        self.show_message("SNAKE", "ENTER PARA JOGAR")

    def reset(self):
        center_x = GRID_WIDTH // 2
        center_y = GRID_HEIGHT // 2
        self.snake = [
            (center_x, center_y),
            (center_x - 1, center_y),
            (center_x - 2, center_y),
        ]
        self.direction = "Right"
        self.next_direction = "Right"
        self.score = 0
        self.delay = INITIAL_DELAY
        self.started = False
        self.paused = False
        self.game_over = False
        self.food = self.random_food()
        self.score_label.config(text="SCORE 00000")
        self.draw()

    def random_food(self):
        empty_cells = [
            (x, y)
            for x in range(GRID_WIDTH)
            for y in range(GRID_HEIGHT)
            if (x, y) not in self.snake
        ]
        return random.choice(empty_cells) if empty_cells else None

    def start_or_restart(self, _event=None):
        if self.game_over:
            self.reset()
        if not self.started:
            self.started = True
            self.tick()

    def change_direction(self, direction):
        opposites = {
            "Up": "Down",
            "Down": "Up",
            "Left": "Right",
            "Right": "Left",
        }
        if self.next_direction == self.direction and direction != opposites[self.direction]:
            self.next_direction = direction
            if not self.started and not self.game_over:
                self.start_or_restart()

    def toggle_pause(self, _event=None):
        if not self.started or self.game_over:
            return
        self.paused = not self.paused
        if self.paused:
            self.show_message("PAUSADO", "ESPACO PARA VOLTAR")
        else:
            self.draw()
            self.tick()

    def tick(self):
        if not self.started or self.paused or self.game_over:
            return

        self.direction = self.next_direction
        head_x, head_y = self.snake[0]
        moves = {
            "Up": (0, -1),
            "Down": (0, 1),
            "Left": (-1, 0),
            "Right": (1, 0),
        }
        dx, dy = moves[self.direction]
        new_head = (head_x + dx, head_y + dy)
        eating = new_head == self.food
        body_to_check = self.snake if eating else self.snake[:-1]

        if (
            new_head[0] < 0
            or new_head[0] >= GRID_WIDTH
            or new_head[1] < 0
            or new_head[1] >= GRID_HEIGHT
            or new_head in body_to_check
        ):
            self.end_game()
            return

        self.snake.insert(0, new_head)
        if eating:
            self.score += 10
            self.score_label.config(text=f"SCORE {self.score:05d}")
            self.delay = max(55, INITIAL_DELAY - self.score // 10 * 3)
            self.food = self.random_food()
            if self.food is None:
                self.end_game(won=True)
                return
        else:
            self.snake.pop()

        self.draw()
        self.root.after(self.delay, self.tick)

    def draw(self):
        self.canvas.delete("all")
        for x in range(0, WIDTH, CELL_SIZE):
            self.canvas.create_line(x, 0, x, HEIGHT, fill=GRID_COLOR)
        for y in range(0, HEIGHT, CELL_SIZE):
            self.canvas.create_line(0, y, WIDTH, y, fill=GRID_COLOR)

        if self.food is not None:
            self.draw_cell(self.food, FOOD_COLOR)
        for segment in self.snake:
            self.draw_cell(segment, SNAKE_COLOR)

    def draw_cell(self, position, color):
        x, y = position
        padding = 2
        self.canvas.create_rectangle(
            x * CELL_SIZE + padding,
            y * CELL_SIZE + padding,
            (x + 1) * CELL_SIZE - padding,
            (y + 1) * CELL_SIZE - padding,
            fill=color,
            outline=color,
        )

    def show_message(self, title, subtitle):
        self.draw()
        self.canvas.create_rectangle(
            72,
            148,
            WIDTH - 72,
            252,
            fill=BACKGROUND,
            outline=SNAKE_COLOR,
            width=2,
        )
        self.canvas.create_line(
            92, 161, WIDTH - 92, 161, fill=GRID_COLOR, width=3
        )
        self.canvas.create_text(
            WIDTH // 2,
            188,
            text=title,
            fill=SNAKE_COLOR,
            font=("Courier New", 22, "bold"),
        )
        self.canvas.create_text(
            WIDTH // 2,
            222,
            text=subtitle,
            fill=SNAKE_COLOR,
            font=("Courier New", 10, "bold"),
        )

    def end_game(self, won=False):
        self.game_over = True
        self.started = False
        if won:
            self.show_message("VOCE VENCEU!", "ENTER PARA JOGAR DE NOVO")
        else:
            self.show_message("FIM DE JOGO", "ENTER PARA TENTAR DE NOVO")


def main():
    root = tk.Tk()
    SnakeGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
