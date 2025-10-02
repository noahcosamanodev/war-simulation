from card import Card, Value, Suit
import random

class Deck:
    def __init__(self):
        self.cards: list[Card] = [Card(value, suit) for suit in Suit for value in Value]
        self.drawn: list[Card] = []
        
    def shuffle(self) -> None:
        random.shuffle(self.cards)
        
    def reset(self) -> None:
        self.cards += self.drawn
        self.drawn.clear()
        random.shuffle(self.cards)
        
    def sort_by_suit(self) -> None:
        self.cards.sort(key=lambda card: (card.suit.value, card.face.value))
        
    def sort_by_face(self) -> None:
        self.cards.sort()
        
    def draw(self, amount: int = 1) -> list[Card]:
        if amount > len(self.cards):
            raise ValueError("Not enough cards to draw.")
        drawn_cards = [self.cards.pop() for _ in range(amount)]
        self.drawn.extend(drawn_cards)
        return drawn_cards
    
    def deal(self, player_names: list[str]) -> dict[str: list[list[Card]]]:
        if not (2 <= len(player_names) <= 6):
            raise ValueError("Only 2-6 players allowed")
        
        player_hands = {name: [[], []] for name in player_names}
        
        self.shuffle()
        
        index = 0
        while len(self) > 0:
            player = player_names[index]
            card = self.draw()[0]
            player_hands[player][0].append(card)

            index = (index + 1) % len(player_names)
            
        return player_hands
        
    def __len__(self) -> int:
        return len(self.cards)
        
    def __str__(self) -> str:
        return " ".join(card.__str__() for card in self.cards)
