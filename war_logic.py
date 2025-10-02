from card import Card
from deck import Deck
import random
from matplotlib import pyplot as plt
import numpy as np

deck = Deck()

def initialize(player_names: list[str]) -> dict[str: list[list[Card]]]:
    player_hands: dict[str: list[list[Card]]] = deck.deal(player_names) 
    return player_hands

def play_cards(player_hands: dict[str: list[list[Card]]], cards_to_play: int = 1) -> list[Card]:
    cards_in_play = []
    eliminated_players = []
    
    for name, hand in player_hands.items():
        if len(hand[0]) < cards_to_play:
            if shuffle_hand(hand) < cards_to_play:
                eliminated_players.append(name)
                continue

        for _ in range(cards_to_play):
            if hand[0]:
                card: Card = hand[0].pop()
                cards_in_play.append(card)
                hand[1].append(card)

    for name in eliminated_players:
        lose(player_hands, name)

    return cards_in_play

def lose(player_hands: dict[str: list[list[Card]]], name: str):
    player_hands.pop(name)

def compare_cards(cards: list[Card]) -> list[Card]:
    return sorted(cards)

def get_highest(sorted_cards: list[Card]) -> list[Card]:
    length = len(sorted_cards)
    highest_card = [sorted_cards[length - 1]]
    prize_cards = []
    
    for card in sorted_cards:
        if card.face == highest_card[0].face and card.suit != highest_card[0].suit:
            highest_card.append(card)
        else:
            prize_cards.append(card)
    
    return highest_card, prize_cards

def is_war(highest_cards: list[Card]) -> bool:
    return len(highest_cards) > 1

def round_winner(highest_cards: list[Card], prize_cards: list[Card], player_hands: dict[str: list[list[Card]]]) -> Card:
    if is_war(highest_cards):
        highest_cards, prize_cards = war(player_hands)
    
    if not highest_cards:
        return None
    
    winner_card = highest_cards[0]
    winner_name = None
    
    for name, hand in player_hands.items():
        if winner_card in hand[1]:
            winner_name = name
            break
        
    if winner_name is None:
        raise ValueError("Could not determine round winner.")
    
    remove_cards(player_hands, prize_cards)
    
    player_hands[winner_name][1].extend(prize_cards)
    
    return winner_card
    
def remove_cards(player_hands: dict[str: list[list[Card]]], cards_to_remove: list[Card]):
    for hand in player_hands.values():
        for card in cards_to_remove:
            if card in hand[0]:
                hand[0].remove(card)
            if card in hand[1]:
                hand[1].remove(card)

def war(player_hands: dict[str: list[list[Card]]], prize_cards: list[Card] = None) -> tuple[list[Card], list[Card]]:
    if len(player_hands) <= 1:
        return [], prize_cards if prize_cards else []
    
    if prize_cards is not None:
        prize_cards.extend(play_cards(player_hands, 2))
    else:
        prize_cards = play_cards(player_hands, 2)
        
    if len(player_hands) <= 1:
        return [], prize_cards
        
    cards_in_play: list[Card] = play_cards(player_hands)
    
    if not cards_in_play:
        return [], prize_cards
    
    sorted_cards: list[Card] = compare_cards(cards_in_play)
    highest_cards, _ = get_highest(sorted_cards)
    
    prize_cards.extend(cards_in_play)
    
    if is_war(highest_cards):
        active_players = [name for name, hand in player_hands.items() if len(hand[0]) >= 2 or len(hand[1]) > 0]
        if len(active_players) < 2:
            return highest_cards, prize_cards

        return war(player_hands, prize_cards)

    return highest_cards, prize_cards
    
def shuffle_hand(hand: list[list[Card]]) -> int:
    if not hand[1]:
        return len(hand[0])

    hand[0].extend(hand[1])
    hand[1].clear()
    random.shuffle(hand[0])
    return len(hand[0])

def run(player_names: list[str]) -> int:
    player_hands: dict[str: list[list[Card]]] = initialize(player_names)
    rounds = 1
    
    while len(player_hands) > 1:
        cards_in_play = play_cards(player_hands)
        sorted_cards = compare_cards(cards_in_play)
        highest_cards, prize_cards = get_highest(sorted_cards)
        round_winner(highest_cards, prize_cards, player_hands)
        rounds += 1
        
    deck.reset()
    print(player_hands)
    
    return rounds
        
def main():
    games = 500
    
    rounds = []
    
    for _ in range(games+1):
        rounds.append(run(["Noah", "Vieyla", "Andrew"]))
        
    avg_rounds = np.mean(rounds)
    median_rounds = np.median(rounds)
    max_rounds = max(rounds)
    min_rounds = min(rounds)

    print(f"Simulated {games} games of War")
    print(f"Average rounds: {avg_rounds:.2f}")
    print(f"Median rounds: {median_rounds}")
    print(f"Max rounds: {max_rounds}")
    print(f"Min rounds: {min_rounds}")

    plt.figure(figsize=(10, 6))
    plt.hist(rounds, bins=30, color='skyblue', edgecolor='black')
    plt.title(f'Distribution of Rounds Over {games} Games of War')
    plt.xlabel('Number of Rounds')
    plt.ylabel('Frequency')
    plt.grid(True, linestyle='--', alpha=0.6)
    
    plt.axvline(avg_rounds, color='red', linestyle='dashed', linewidth=1.5, label=f'Average: {avg_rounds:.0f}')
    plt.axvline(median_rounds, color='green', linestyle='dashed', linewidth=1.5, label=f'Median: {median_rounds}')
    plt.legend()

    plt.tight_layout()
    plt.show()
    
if __name__ == "__main__":
    #run(["Noah", "Vieyla"])
    main()
    
    