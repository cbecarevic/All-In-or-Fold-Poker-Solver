RANKS = ("A", "K", "Q", "J", "T", "9", "8", "7", "6", "5", "4", "3", "2")

def hand_name(row, col):
    """Name of the hand in this position in the 13x13 grid of hands."""
    if row == col:
        return RANKS[row] + RANKS[col] # pair
    elif row < col:
        return RANKS[row] + RANKS[col] + "s" #suited
    else:
        return RANKS[col] + RANKS[row] + "o" #offsuit


def combos(name):
    """Number of possible ways for this hand to be dealt"""
    if len(name) == 2: 
        return 6 # pair (4C2)
    elif name[-1] == "s":
        return 4      # suited (one per suit)
    else:
        return 12     # offsuit (4 x 4 - suited 4)
    

HANDS = [hand_name(row, col) for row in range(13) for col in range(13)]


if __name__ == "__main__":
    print(len(HANDS))
    print(HANDS)