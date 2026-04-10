class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]
        self.current_winner = None

    def available_moves(self):
        return [i for i in range(9) if self.board[i] == ' ']

    def make_move(self, square, player):
        if self.board[square] == ' ':
            self.board[square] = player
            if self.check_winner(square, player):
                self.current_winner = player
            return True
        return False

    def undo_move(self, square):
        self.board[square] = ' '
        self.current_winner = None

    def check_winner(self, square, player):
        row_ind = square // 3
        row = self.board[row_ind*3:(row_ind+1)*3]
        if all([spot == player for spot in row]):
            return True

        col_ind = square % 3
        column = [self.board[col_ind+i*3] for i in range(3)]
        if all([spot == player for spot in column]):
            return True

        if square % 2 == 0:
            if all([self.board[i] == player for i in [0,4,8]]):
                return True
            if all([self.board[i] == player for i in [2,4,6]]):
                return True

        return False

    def is_full(self):
        return ' ' not in self.board