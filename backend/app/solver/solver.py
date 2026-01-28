'''
Take in a set of cards; formatted in list format

cards: [card, card, card, ...]

card: (color, number, shape, shading)
color: red (0), green (1), purple (2)
number: 1 (0), 2 (1), 3 (2)
shape: oval (0), diamond (1), squiggle (2)
shading: solid (0), striped (1), open (2)

input is a list of cards; output is Bool, set | None

base case: if len(cards) < 3, return False, None

recursive backtracking case: 

if case is a set, return True, set



brute force: check all combinations of 3 cards
'''


def solver(cards: list[tuple[int, int, int, int]]) -> tuple[bool, list[tuple[int, int, int, int]] | None]:
    if len(cards) < 3:
        return False, None
        
    n = len(cards)

    card_set = set(cards)

    for i in range(n):
        for j in range(i + 1, n):
            next_card_needed = [-1,-1,-1,-1]
            card1 = cards[i]
            card2 = cards[j]

            # color
            if card1[0] == card2[0]:
                next_card_needed[0] = card1[0]
            else:
                next_card_needed[0] = 3 - (card1[0] + card2[0])

            # number
            if card1[1] == card2[1]:
                next_card_needed[1] = card1[1]
            else:
                next_card_needed[1] = 3 - (card1[1] + card2[1])

            # shape
            if card1[2] == card2[2]:
                next_card_needed[2] = card1[2]
            else:
                next_card_needed[2] = 3 - (card1[2] + card2[2])

            # shading
            if card1[3] == card2[3]:
                next_card_needed[3] = card1[3]
            else:
                next_card_needed[3] = 3 - (card1[3] + card2[3])

            if tuple(next_card_needed) in card_set:
                return True, [card1, card2, tuple(next_card_needed)]

    return False, None

