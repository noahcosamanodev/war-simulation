from deck import Deck

# test

deck = Deck()

print(f"Unshuffled deck:\n{deck}")
print()

deck.shuffle()
print(f"Shuffled deck:\n{deck}")
print()

print(f"Deck length: {len(deck)}")
print()

draw = 26
deck.draw(draw)
print(f"Drawing {draw} cards...\nNew deck:\n{deck}")
print()

deck.shuffle()
print(f"Shuffled deck after drawing:\n{deck}")
print()

deck.reset()
print(f"Reset deck:\n{deck}")
print()

print(f"Deck length: {len(deck)}")
print()

deck.sort_by_suit()
print(f"Sorted deck by suit:\n{deck}")
print()

deck.sort_by_face()
print(f"Sorted deck by face:\n{deck}")
print()

player_hands = deck.deal(["Noah", "Vieyla"])
print(player_hands)