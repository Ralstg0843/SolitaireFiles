import tkinter as tk
from game import SolitaireGame


class SolitaireGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Peg Solitaire")
        self.root.geometry("500x550")

        self.board_type = tk.StringVar(value="english")
        self.board_size = tk.IntVar(value=7)
        self.game_mode = tk.StringVar(value = "manual")

        self.game = None
        self.selected = None
        self.is_replaying = False
        
        tk.Label(root, text="Welcome to Peg Solitaire!").pack(pady=5)

        # Board type options
        tk.Radiobutton(
            root,
            text="English Board",
            variable=self.board_type,
            value="english"
        ).pack()

        tk.Radiobutton(
            root,
            text="Hexagonal Board",
            variable=self.board_type,
            value="hexagonal"
        ).pack()

        tk.Radiobutton(
            root,
            text="Diamond Board",
            variable=self.board_type,
            value="diamond"
        ).pack()

        tk.Radiobutton(
            root,
            text= "Manual",
            variable= self.game_mode,
            value="manual"
        ).pack()
        tk.Radiobutton(
            root,
            text= "Automated",
            variable= self.game_mode,
            value="automated"
        ).pack()

        # Board size
        tk.Label(root, text="Board Size").pack()

        tk.Spinbox(
            root,
            from_=5,
            to=11,
            increment=2,
            textvariable=self.board_size,
            width=5
        ).pack()

        tk.Button(
                    root,
                    text= "Computer Auto-Play",
                      command= self.auto_play
                      ).pack()

        tk.Button(
            root, 
            text = "Random Move",
            command= self.randomize_board
        ).pack()

        tk.Button(
            root,
            text= "Save Game",
            command = self.save_game
        ).pack()

        tk.Button(
            root,
            text = "Load Game",
            command = self.load_game
        ).pack()

        tk.Button(
            root,
            text ="Replay Game",
            command = self.replay_game
        ).pack()
        # New Game button
        tk.Button(
            root,
            text="New Game",
            command=self.new_game
        ).pack(pady=5)

        self.status_label = tk.Label(root, text="")
        self.status_label.pack(pady=5)

        self.canvas = tk.Canvas(root, width=420, height=330)
        self.canvas.pack()
        
        
        self.new_game()

    def draw_board(self):
        # Clear the old board
        self.canvas.delete("all")

        cell_size = min(35, 300 // self.game.size)

        for row in range(self.game.size):
            for col in range(self.game.size):
                if self.game.board[row][col] == -1:
                    continue

                x = col * cell_size + 30
                y = row * cell_size + 25

                color = "blue" if self.game.board[row][col] == 1 else "white"

                # Highlight the selected peg
                if self.selected == (row, col):
                    color = "yellow"

                self.canvas.create_oval(
                    x - 12, y - 12,
                    x + 12, y + 12,
                    fill=color,
                    outline="black",
                    tags=f"peg_{row}_{col}"
                )

                self.canvas.tag_bind(
                    f"peg_{row}_{col}",
                    "<Button-1>",
                    lambda event, r=row, c=col: self.click_peg(r, c)
                )

    def click_peg(self, row, col):
        if self.game_mode.get()=="automated" or self.is_replaying == True:
            return 
        if self.selected is None:
            if self.game.board[row][col] == 1:
                self.selected = (row, col)

        else:
            start_row, start_col = self.selected

            if self.game.make_move(start_row, start_col, row, col):
                if self.game.is_game_over():
                    self.status_label.config(text="Game Over!")
                else:
                    self.status_label.config(text="Valid move!")
            else:
                self.status_label.config(text="Invalid move!")

            self.selected = None

        self.draw_board()

    def new_game(self):
        if self.is_replaying == True:
            return
        # Create a board using the selected settings
        self.game = SolitaireGame(
            self.board_type.get(),
            self.board_size.get()
        )

        self.selected = None
        self.status_label.config(text="New game started!")
        self.draw_board()
        if self.game_mode.get() == "automated":
            self.auto_play()
        

    def auto_play(self):
        if self.is_replaying == True:
            return
        self.game.play_until_game_over()
        self.draw_board()
        self.status_label.config(text="Game Over!")
        
    def randomize_board(self):
        if self.is_replaying == True:
            return
        self.game.randomize_board()
        self.draw_board()
        if self.game.is_game_over() == True:
            self.status_label.config(text="Game Over!")


    def save_game(self):
        if self.is_replaying == True:
            return
        self.game.save_game()
        self.draw_board()

    def load_game(self):
        if self.is_replaying == True:
            return
        self.game.load_game()
        self.board_type.set(self.game.board_type)
        self.board_size.set(self.game.size)
        self.draw_board()


    def replay_game(self):
        if self.is_replaying == True:
            return
        self.is_replaying = True
        self.replay_moves = self.game.replay_game()
        self.replay_index = 0
        self.board_type.set(self.game.board_type)
        self.board_size.set(self.game.size)
        self.draw_board()
        self.replay_next_move()

    def replay_next_move(self):
        if self.replay_index < len(self.replay_moves):
            move = self.replay_moves[self.replay_index]
            self.game.make_move(*move)
            self.draw_board()
            self.replay_index+=1
            self.root.after(500, self.replay_next_move)
        else:
            self.is_replaying = False
            


root = tk.Tk()
app = SolitaireGUI(root)
root.mainloop()
