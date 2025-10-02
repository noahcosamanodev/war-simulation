from enum import Enum

class Value(Enum):
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9
    TEN = 10
    JACK = 11
    QUEEN = 12
    KING = 13
    ACE = 14
    
class Suit(Enum):
    CLUBS = 1
    DIAMONDS = 2
    HEARTS = 3
    SPADES = 4
    
SUIT_SYMBOLS = {
    Suit.SPADES: '♠',
    Suit.HEARTS: '♥',
    Suit.DIAMONDS: '♦',
    Suit.CLUBS: '♣'
}

class Card:
    __slots__ = ["face", "suit"]
    
    def __init__(self, face: Value, suit: Suit):
        self.face = face
        self.suit = suit
        
    def get_face(self) -> Value:
        return self.face
    
    def get_suit(self) -> Suit:
        return self.suit
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Card):
            raise TypeError(f"Invalid Type: {other.__class__}")
        return (self.face.value == other.face.value and self.suit.value == other.suit.value)
    
    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Card):
            raise TypeError(f"Invalid Type: {other.__class__}")
        if self.face.value == other.face.value:
            return self.suit.value < other.suit.value
        return self.face.value < other.face.value
    
    def __str__(self) -> str:
        face = self.face.name[0] if self.face.value > 10 else str(self.face.value)
        return f"{face}{SUIT_SYMBOLS[self.suit]}"
    
    def __repr__(self) -> str:
        return str(self)
