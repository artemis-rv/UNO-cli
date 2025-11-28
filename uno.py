import random
import time


COLORS = ["RED", "YELLOW", "GREEN", "BLUE"]

# Number cards: 0–9 appear twice except 0 appears once per color
VALUES = ["0","1","2","3","4","5","6","7","8","9"]

# Action cards per color (2 each)
ACTION_CARDS = ["Skip", "Reverse", "DrawTwo"]

# Wild cards (4 each)
WILD_CARDS = ["Wild Colourchanger", "Wild DrawFour"]


# -----------------------------------------
# DECK CONSTRUCTION
# -----------------------------------------

def build_deck():
    """Builds and returns a full UNO deck."""
    deck = []

    # Number cards
    for color in COLORS:
        deck.append(f"{color} 0")         # 0 appears once
        for v in VALUES[1:]:              # 1–9 appear twice
            deck.append(f"{color} {v}")
            deck.append(f"{color} {v}")

    # Action cards (2 of each)
    for color in COLORS:
        for action in ACTION_CARDS:
            deck.append(f"{color} {action}")
            deck.append(f"{color} {action}")

    # Wild cards (4 each)
    for wild in WILD_CARDS:
        for _ in range(4):
            deck.append(wild)

    random.shuffle(deck)
    return deck


# -----------------------------------------
# HELPER FUNCTIONS
# -----------------------------------------

def can_play(card, top_card):
    """Return True if card can be played on top_card."""
    card_parts = card.split()
    top_parts = top_card.split()

    # Format: "RED 5" or "Wild Colourchanger"
    card_color = card_parts[0]
    card_value = " ".join(card_parts[1:])

    top_color = top_parts[0]
    top_value = " ".join(top_parts[1:]) if len(top_parts) > 1 else None

    # Wild can always be played
    if "Wild" in card_color:
        return True

    # If top card is Wild but has chosen color (e.g. RED)
    if top_color in COLORS and top_value is None:
        return card_color == top_color

    # Normal rule: match color or value
    return card_color == top_color or card_value == top_value


def draw_card(deck, discard):
    """Draw a card; reshuffle discard pile if deck is empty."""
    if not deck:
        # Refill deck from discard pile, except top card
        top = discard.pop()
        deck.extend(discard)
        discard.clear()
        discard.append(top)
        random.shuffle(deck)

    return deck.pop()


# -----------------------------------------
# PLAYER TURN
# -----------------------------------------

def player_turn(hand, top_card, deck, discard, computer):
    """Handle the player's full turn."""
    while True:
        print("\nYour Turn:")
        print("Top Card:", top_card)
        print("Your Hand:", hand)

        valid_moves = [card for card in hand if can_play(card, top_card)]

        if valid_moves:
            print("\nValid moves:")
            for i, c in enumerate(valid_moves):
                print(f"{i}. {c}")

            choice = input("Play (h) or draw (p)? ").strip().lower()

            if choice == "h":
                try:
                    idx = int(input("Enter card index: "))
                    card = valid_moves[idx]
                except:
                    print("Invalid input. Try again.")
                    continue

                # Handle Wild cards
                if "Wild" in card:
                    color = None
                    while color not in COLORS:
                        color = input("Choose color (RED/YELLOW/GREEN/BLUE): ").upper()
                    hand.remove(card)
                    return color   # top card becomes a color string

                # Handle DrawTwo
                if "DrawTwo" in card:
                    for _ in range(2):
                        computer.append(draw_card(deck, discard))

                # Handle Skip or Reverse → just effect, turn continues
                if "Skip" in card or "Reverse" in card:
                    hand.remove(card)
                    top_card = card
                    continue

                # Normal card
                hand.remove(card)
                discard.append(card)
                return card

            else:
                # Draw card
                new_card = draw_card(deck, discard)
                print("You drew:", new_card)
                hand.append(new_card)
                if can_play(new_card, top_card):
                    print("You can play this card automatically.")
                    hand.remove(new_card)
                    discard.append(new_card)
                    return new_card
                else:
                    print("You cannot play. Turn ends.")
                    return top_card

        else:
            print("No valid card. Drawing...")
            new_card = draw_card(deck, discard)
            hand.append(new_card)
            print("You drew:", new_card)
            if can_play(new_card, top_card):
                print("You can play it!")
                hand.remove(new_card)
                discard.append(new_card)
                return new_card
            else:
                print("Cannot play. Turn ends.")
                return top_card


# -----------------------------------------
# COMPUTER TURN
# -----------------------------------------

def computer_turn(hand, top_card, deck, discard, player):
    """Handle computer move."""
    print("\nComputer's Turn...")
    time.sleep(1)

    valid_moves = [card for card in hand if can_play(card, top_card)]

    if valid_moves:
        card = random.choice(valid_moves)
        print("Computer plays:", card)

        # Handle Wild
        if "Wild" in card:
            color = random.choice(COLORS)
            print("Computer changes color to:", color)
            hand.remove(card)
            return color

        if "DrawTwo" in card:
            for _ in range(2):
                player.append(draw_card(deck, discard))

        if "Skip" in card or "Reverse" in card:
            hand.remove(card)
            return card

        hand.remove(card)
        discard.append(card)
        return card

    else:
        print("Computer draws a card.")
        new_card = draw_card(deck, discard)
        hand.append(new_card)

        if can_play(new_card, top_card):
            print("Computer plays:", new_card)
            hand.remove(new_card)
            discard.append(new_card)
            return new_card
        else:
            print("Computer cannot play.")
            return top_card


# -----------------------------------------
# MAIN GAME LOOP
# -----------------------------------------

def main():
    deck = build_deck()
    discard = []

    top_card = draw_card(deck, discard)
    discard.append(top_card)

    player = [draw_card(deck, discard) for _ in range(7)]
    computer = [draw_card(deck, discard) for _ in range(7)]

    print("Welcome to UNO!")
    name = input("Enter your name: ")
    print(f"Hello {name}! Let's begin.\n")

    while True:

        # Player turn
        top_card = player_turn(player, top_card, deck, discard, computer)
        print("You have", len(player), "cards left.")

        if not player:
            print("🎉 You Win! 🎉")
            break

        # Computer turn
        top_card = computer_turn(computer, top_card, deck, discard, player)
        print("Computer has", len(computer), "cards left.")

        if not computer:
            print("Computer wins. Better luck next time!")
            break


if __name__ == "__main__":
    main()
