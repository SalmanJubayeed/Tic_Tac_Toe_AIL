import tkinter as tk
from game import TicTacToe
from ai import minimax, nodes_expanded
import time

class TicTacToeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe AI")

        self.status = tk.Label(root, text="Your Turn", font=('Arial', 16))
        self.status.grid(row=3, column=0, columnspan=3)

        self.restart_btn = tk.Button(root, text="Restart", command=self.restart_game)
        self.restart_btn.grid(row=4, column=0, columnspan=3)

        self.metrics = tk.Label(root, text="", font=('Arial', 12))
        self.metrics.grid(row=5, column=0, columnspan=3)

        self.game = TicTacToe()
        self.buttons = []
        self.human = 'O'
        self.ai = 'X'

        self.create_board()

    def create_board(self):
        for i in range(9):
            button = tk.Button(self.root, text=' ', font=('Arial', 24),
                               width=5, height=2,
                               command=lambda i=i: self.human_move(i))
            button.grid(row=i//3, column=i%3)
            self.buttons.append(button)

    def human_move(self, index):
        if self.game.board[index] == ' ' and not self.game.current_winner:
            self.game.make_move(index, self.human)
            self.buttons[index]['text'] = self.human

            if self.check_game_over():
                return

            self.root.after(300, self.ai_move)  # slight delay

    def ai_move(self):
        from ai import nodes_expanded
        import ai

        ai.nodes_expanded = 0  # reset counter

        start_time = time.time()

        move = minimax(self.game, self.ai)['position']

        end_time = time.time()

        if move is not None:
            self.game.make_move(move, self.ai)
            self.buttons[move]['text'] = self.ai

       
        self.metrics.config(
            text=f"Time: {end_time - start_time:.4f}s | Nodes: {ai.nodes_expanded}"
        )

        self.check_game_over()

    def check_game_over(self):
        if self.game.current_winner:
            self.status.config(text=f"{self.game.current_winner} wins!")
            self.disable_buttons()
            return True
        elif self.game.is_full():
            self.status.config(text="Draw!")
            self.disable_buttons()
            return True
        return False
    
    def disable_buttons(self):
        for button in self.buttons:
            button.config(state="disabled")

    def show_result(self, message):
        result = tk.Toplevel()
        result.title("Game Over")

        tk.Label(result, text=message, font=('Arial', 18)).pack(pady=10)

        tk.Button(result, text="Restart", command=lambda: self.restart(result)).pack()

    def restart_game(self):
        self.game = TicTacToe()
        for button in self.buttons:
            button.config(text=' ', state="normal")

        self.status.config(text="Your Turn")
        self.metrics.config(text="")

    def restart(self, window):
        window.destroy()
        self.game = TicTacToe()
        for button in self.buttons:
            button['text'] = ' '

    

# Run GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeGUI(root)
    root.mainloop()