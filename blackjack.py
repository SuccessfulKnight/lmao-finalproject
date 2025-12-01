import random
import asyncio

blackjack_values = {
    "Ace": 11, "2": 2, "3": 3, "4": 4, "5": 5,
    "6": 6, "7": 7, "8": 8, "9": 9, "10": 10,
    "Jack": 10, "Queen": 10, "King": 10
}

cards_template = [
    ("Ace", "Hearts"), ("2", "Hearts"), ("3", "Hearts"), ("4", "Hearts"), ("5", "Hearts"),
    ("6", "Hearts"), ("7", "Hearts"), ("8", "Hearts"), ("9", "Hearts"), ("10", "Hearts"),
    ("Jack", "Hearts"), ("Queen", "Hearts"), ("King", "Hearts"),
    ("Ace", "Diamonds"), ("2", "Diamonds"), ("3", "Diamonds"), ("4", "Diamonds"), ("5", "Diamonds"),
    ("6", "Diamonds"), ("7", "Diamonds"), ("8", "Diamonds"), ("9", "Diamonds"), ("10", "Diamonds"),
    ("Jack", "Diamonds"), ("Queen", "Diamonds"), ("King", "Diamonds"),
    ("Ace", "Clubs"), ("2", "Clubs"), ("3", "Clubs"), ("4", "Clubs"), ("5", "Clubs"),
    ("6", "Clubs"), ("7", "Clubs"), ("8", "Clubs"), ("9", "Clubs"), ("10", "Clubs"),
    ("Jack", "Clubs"), ("Queen", "Clubs"), ("King", "Clubs"),
    ("Ace", "Spades"), ("2", "Spades"), ("3", "Spades"), ("4", "Spades"), ("5", "Spades"),
    ("6", "Spades"), ("7", "Spades"), ("8", "Spades"), ("9", "Spades"), ("10", "Spades"),
    ("Jack", "Spades"), ("Queen", "Spades"), ("King", "Spades")
]

def calculate_total(hand):
    total = sum(blackjack_values[rank] for rank, suit in hand)
    aces = [rank for rank, suit in hand if rank == "Ace"]
    while total > 21 and aces:
        total -= 10
        aces.pop()
    return total

async def play_blackjack(channel, client):
    cards = cards_template.copy()
    player_hand = [cards.pop(random.randrange(len(cards))) for _ in range(2)]
    dealer_hand = [cards.pop(random.randrange(len(cards))) for _ in range(2)]

    def check(m):
        return m.channel == channel and m.content.lower().lstrip('$') in ["hit", "stand"]

    while True:
        player_total = calculate_total(player_hand)
        dealer_total = calculate_total(dealer_hand)
        await channel.send(f"Your hand: {player_hand} (Total: {player_total})\nDealer shows: {dealer_hand[0]} and [hidden]")

        if player_total > 21:
            await channel.send("Bust! You went over 21. Dealer wins.")
            return

        try:
            msg = await client.wait_for('message', check=check, timeout=60)
        except asyncio.TimeoutError:
            await channel.send("Timed out! Game ended.")
            return

        action = msg.content.lower().lstrip('$')
        if action == "hit":
            card = cards.pop(random.randrange(len(cards)))
            player_hand.append(card)
        elif action == "stand":
            break

    # Dealer's turn
    dealer_total = calculate_total(dealer_hand)
    while dealer_total < 17:
        card = cards.pop(random.randrange(len(cards)))
        dealer_hand.append(card)
        dealer_total = calculate_total(dealer_hand)

    player_total = calculate_total(player_hand)
    dealer_total = calculate_total(dealer_hand)
    await channel.send(f"Final hands:\nPlayer: {player_hand} (Total: {player_total})\nDealer: {dealer_hand} (Total: {dealer_total})")

    if dealer_total > 21 or player_total > dealer_total:
        await channel.send("You win!")
    elif player_total < dealer_total:
        await channel.send("Dealer wins!")
    else:
        await channel.send("It's a tie!")
