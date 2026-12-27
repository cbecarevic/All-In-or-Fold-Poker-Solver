RANKS = ("A", "K", "Q", "J", "T", "9", "8", "7", "6", "5", "4", "3", "2")
SUITS = ("s", "d", "c", "h")

def hand_name(row: int, col: int) -> str:
    """Name of the hand in this position in the 13x13 grid of hands."""
    if row == col:
        return RANKS[row] + RANKS[col] # pair
    elif row < col:
        return RANKS[row] + RANKS[col] + "s" #suited
    else:
        return RANKS[col] + RANKS[row] + "o" #offsuit


def count_combos(name: str) -> int:
    """Number of possible ways for this hand to be dealt"""
    if len(name) == 2: 
        return 6 # pair (4C2)
    elif name[2] == "s":
        return 4 # suited (one per suit)
    else:
        return 12 # offsuit (4 x 4 - suited 4)


def list_combos(name: str) -> list[tuple[str, str]]:
    """Every combo for this hand"""
    high, low = name[0], name[1]
    combos = []

    if len(name) == 2: # pair
        for i in range(len(SUITS)):
            for j in range(i + 1, len(SUITS)):
                combos.append((high + SUITS[i], low + SUITS[j]))
    elif name[2] == "s": #suited
        for s in SUITS:
            combos.append((high + s, low + s))
    else: #offsuit
        for s1 in SUITS: 
            for s2 in SUITS:
                combos.append((high + s1, low + s2))

    return combos






HANDS = [hand_name(row, col) for row in range(13) for col in range(13)]


if __name__ == "__main__":
    print (count_combos("22"))
    print (count_combos("AKo"))
    print (list_combos("22"))
    print (list_combos("AKo"))
    