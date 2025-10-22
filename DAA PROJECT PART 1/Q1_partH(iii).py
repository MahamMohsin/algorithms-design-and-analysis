def most_occ_rec(cards, left, right):
    if left == right:
        return cards[left], 1
    mid = (left + right) // 2
    card_left, count1 = most_occ_rec(cards, left, mid)
    card_right, count2 = most_occ_rec(cards, mid + 1, right)
    if card_left == card_right:
        return card_left, count1 + count2
    else:
        count1 = occurrence(cards, card_left, left, right)
        count2 = occurrence(cards, card_right, left, right)
        if count1 > count2:
            return card_left, count1
        else:
            return card_right, count2

def occurrence(cards, card, left, right):
    count = 0
    for i in range(left, right + 1):
        if check(cards[i], card):
            count += 1
    return count

def check(card1, card2):
    return card1 == card2

def most_occ(cards):
    card, count = most_occ_rec(cards, 0, len(cards) - 1)
    if count > len(cards) // 2:
        return card, count
    else:
        return None, 0

# Example usage
cards = [1, 2, 2, 2, 2, 2, 5, 2, 7, 8]
majority_card, majority_count = most_occ(cards)
if majority_count > 0:
    print(f"There is a set of more than {len(cards) // 2} equivalent cards.")
    print(f"The majority set is card: {majority_card}, which appears {majority_count} times.")
else:
    print("No set of more than half equivalent cards.")