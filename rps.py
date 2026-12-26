import numpy as np

def get_strategy(regrets):
    regrets = np.asarray(regrets, dtype=float)
    positives = np.where(regrets < 0, 0, regrets)
    total = np.sum(positives)
    return positives/total

print(get_strategy([-5, 1, 3]))