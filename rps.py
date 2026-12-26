import numpy as np


PAYOFF = np.array([
    [ 0, -1,  1],   # I play rock
    [ 1,  0, -1],   # I play paper
    [-1,  1,  0],   # I play scissors
    ])

def get_strategy(regrets):
    regrets = np.asarray(regrets, dtype=float)
    positives = np.where(regrets < 0, 0, regrets)
    total = np.sum(positives)

    if total > 0:
        return positives/total
    else:
        return np.ones(len(regrets)) / len(regrets)


def get_regrets(my_move, opp_move):
    return (PAYOFF[:, opp_move] - PAYOFF[my_move][opp_move])


print(get_strategy([-5, 1, 3]))    # [0.   0.25 0.75]
print(get_strategy([0, 0, 0]))     # [0.33 0.33 0.33]
print(get_regrets(0, 1))           # [0 1 2]
print(get_regrets(0, 2))           # [ 0 -2 -1]
print(get_regrets(2, 0))           # [1 2 0]