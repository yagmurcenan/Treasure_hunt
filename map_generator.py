import random

def create_map(size=5):

    elements = ["H", "T", "I", "B"]

    game_map = []

    for i in range(size):
        row = []

        for j in range(size):
            row.append(random.choice(elements))

        game_map.append(row)

    return game_map