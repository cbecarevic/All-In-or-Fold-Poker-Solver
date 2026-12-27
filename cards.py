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
                if s1 != s2:
                    combos.append((high + s1, low + s2))

    return combos


def count_matchups(hand1: str, hand2: str) -> int:
    """Ways to deal both hands without sharing cards"""
    count = 0
    for combo1 in list_combos(hand1):
        for combo2 in list_combos(hand2):
            if combo1[0] not in combo2 and combo1[1] not in combo2:
                count += 1
    return count



HANDS = [hand_name(row, col) for row in range(13) for col in range(13)]


if __name__ == "__main__":
    for h in HANDS:
        if len(list_combos(h)) != count_combos(h):
            print("wrong:", h)

    print(count_matchups("AA", "KK"))             # 36
    print(count_matchups("AA", "AA"))             # 6
    print(count_matchups("AA", "AKs"))            # 12
    print(sum(count_matchups(a, b) for a in HANDS for b in HANDS))    # 1624350
    