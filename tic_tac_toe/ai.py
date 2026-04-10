import math
import time

# Global counter
nodes_expanded = 0

def minimax(game, player, alpha=-math.inf, beta=math.inf):
    global nodes_expanded
    nodes_expanded += 1   # count node

    max_player = 'X'
    other_player = 'O' if player == 'X' else 'X'

    if game.current_winner == other_player:
        return {'position': None,
                'score': 1 if other_player == max_player else -1}

    if game.is_full():
        return {'position': None, 'score': 0}

    if player == max_player:
        best = {'position': None, 'score': -math.inf}
    else:
        best = {'position': None, 'score': math.inf}

    for move in game.available_moves():
        game.make_move(move, player)
        sim = minimax(game, other_player, alpha, beta)
        game.undo_move(move)
        sim['position'] = move

        if player == max_player:
            if sim['score'] > best['score']:
                best = sim
            alpha = max(alpha, best['score'])
        else:
            if sim['score'] < best['score']:
                best = sim
            beta = min(beta, best['score'])

        if beta <= alpha:
            break

    return best