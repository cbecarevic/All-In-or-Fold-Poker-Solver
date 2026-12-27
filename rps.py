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


def train(rounds):
    regret_totals = np.zeros(3)
    opp_strategy = [0.5, 0.25, 0.25]

    for _ in range(rounds):
        strategy = get_strategy(regret_totals)
        my_move = np.random.choice(3, p=strategy)
        opp_move = np.random.choice(3, p=opp_strategy)
        regret_totals += get_regrets(my_move, opp_move)

    return get_strategy(regret_totals)



def self_play(rounds):
    regrets_a = np.zeros(3)
    regrets_b = np.zeros(3)
    strategy_sum = np.zeros(3)

    for _ in range(rounds):
        strategy_a = get_strategy(regrets_a)
        strategy_b = get_strategy(regrets_b)

        move_a = np.random.choice(3, p=strategy_a)
        move_b = np.random.choice(3, p=strategy_b)

        regrets_a += get_regrets(move_a, move_b)
        regrets_b += get_regrets(move_b, move_a)

        strategy_sum += strategy_a      

    print("A last:   ", get_strategy(regrets_a))
    print("A average:", strategy_sum / rounds)             


if __name__ == "__main__":
    print(train(100000))
    self_play(100000)

print(get_strategy([-5, 1, 3]))    # [0 0.25 0.75]
print(get_strategy([0, 0, 0]))     # [0.33 0.33 0.33]
print(get_regrets(0, 1))           # [0 1 2]
print(get_regrets(0, 2))           # [0 -2 -1]
print(get_regrets(2, 0))           # [1 2 0]