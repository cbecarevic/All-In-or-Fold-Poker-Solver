RANKS = ("A", "K", "Q", "J", "T", "9", "8", "7", "6", "5", "4", "3", "2")

def hand_name(row, col):
    if row == col:
        return RANKS[row] + RANKS[col] # pair
    elif row < col:
        return RANKS[row] + RANKS[col] + "s" #suited
    else:
        return RANKS[col] + RANKS[row] + "o" #offsuit


if __name__ == "__main__":
    print(hand_name(0, 0))      # AA
    print(hand_name(0, 1))      # AKs
    print(hand_name(1, 0))      # AKo
    print(hand_name(12, 12))    # 22