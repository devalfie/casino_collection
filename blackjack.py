import random
import time
from colorama import Fore, Back, Style, init
import animations

init(autoreset=True)

# The player can bet between 10 and 10,000 units.

def print_header(text):
    """Print formatted header."""
    print("\n" + "=" * 60)
    print(f"{Fore.CYAN}{Style.BRIGHT}{text.center(60)}{Style.RESET_ALL}")
    print("=" * 60 + "\n")

def get_bet(credits, min_bet=10, max_bet=10000):
    """Prompt player for bet amount."""
    print(f"{Fore.YELLOW}Your Credits: {Style.BRIGHT}{credits}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Minimum bet: {min_bet} | Maximum bet: {max_bet}{Style.RESET_ALL}\n")
    
    while True:
        try:
            bet = int(input("Enter your bet: "))
            if bet < min_bet:
                print(f"{Fore.RED}Bet must be at least {min_bet} units!{Style.RESET_ALL}")
                continue
            elif bet > max_bet:
                print(f"{Fore.RED}Bet cannot exceed {max_bet} units!{Style.RESET_ALL}")
                continue
            elif bet > credits:
                print(f"{Fore.RED}You don't have enough credits! Max: {credits}{Style.RESET_ALL}")
                continue
            return bet
        except ValueError:
            print(f"{Fore.RED}Please enter a valid number.{Style.RESET_ALL}")

def deal_card(hand):
    """Deal a card to a hand."""
    card = random.choice(['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A'])
    hand.append(card)

def calculate_score(hand):
    """Calculate the score of a hand."""
    score = 0
    aces = 0

    for card in hand:
        if card in ['J', 'Q', 'K']:
            score += 10
        elif card == 'A':
            aces += 1
            score += 11
        else:
            score += int(card)
    while score > 21 and aces:
        score -= 10
        aces -= 1
    return score

def display_hands(dealer_hand, player_hand, reveal_dealer=False):
    """Display both hands."""
    if reveal_dealer:
        dealer_display = f"{Fore.MAGENTA}{' '.join(dealer_hand)}{Style.RESET_ALL}"
    else:
        dealer_display = f"{Fore.MAGENTA}{dealer_hand[0]} and ?{Style.RESET_ALL}"
    
    print(f"{Fore.CYAN}Dealer's hand:{Style.RESET_ALL} {dealer_display}")
    print(f"{Fore.GREEN}Your hand:{Style.RESET_ALL} {' '.join(player_hand)} | {Fore.GREEN}Score: {Style.RESET_ALL}{calculate_score(player_hand)}")

def play_blackjack(credits, general_settings=None):
    """Play a game of blackjack and return updated credits."""
    if general_settings is None:
        general_settings = {'enable_animations': True, 'animation_speed': 'normal', 'difficulty': 'normal'}
    
    print_header("🂡 BLACKJACK 🂡")
    
    # Get bet
    bet = get_bet(credits, min_bet=10, max_bet=10000)
    credits -= bet
    
    if general_settings.get('enable_animations'):
        animations.animate_card_shuffle()
    
    dealer_hand, player_hand = [], []
    
    # Deal initial cards
    for _ in range(2):
        deal_card(dealer_hand)
        deal_card(player_hand)
        if general_settings.get('enable_animations'):
            animations.animate_card_deal('to_player')
    
    print(f"\n{Fore.YELLOW}{Style.BRIGHT}Bet: {bet}{Style.RESET_ALL}\n")
    display_hands(dealer_hand, player_hand)

    # Player's turn
    while True:
        player_score = calculate_score(player_hand)
        
        if player_score > 21:
            print(f"\n{Fore.RED}{Style.BRIGHT}You bust with {player_score}! Dealer wins!{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Credits: {credits}{Style.RESET_ALL}\n")
            return credits
        elif player_score == 21 and len(player_hand) == 2:
            print(f"\n{Fore.GREEN}{Style.BRIGHT}Blackjack! You got 21 on your first two cards!{Style.RESET_ALL}")
            # Blackjack pays 1.5x
            winnings = int(bet * 1.5)
            credits += bet + winnings
            if general_settings.get('enable_animations'):
                animations.animate_money_display(winnings, won=True)
            print(f"{Fore.GREEN}You win {winnings} credits!{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Credits: {credits}{Style.RESET_ALL}\n")
            return credits
        
        action = input(f"{Fore.CYAN}Do you want to 'hit' or 'stand'? {Style.RESET_ALL}").lower().strip()
        
        if action == 'hit':
            deal_card(player_hand)
            if general_settings.get('enable_animations'):
                animations.animate_card_deal('to_player')
            else:
                print()
            display_hands(dealer_hand, player_hand)
        elif action == 'stand':
            break
        else:
            print(f"{Fore.RED}Invalid input. Please enter 'hit' or 'stand'.{Style.RESET_ALL}")

    # Dealer's turn
    print(f"\n{Fore.MAGENTA}Dealer's turn...{Style.RESET_ALL}\n")
    time.sleep(1)
    
    dealer_stands_on_soft_17 = True  # This should be pulled from game_settings
    
    while calculate_score(dealer_hand) < 17:
        print(f"{Fore.MAGENTA}Dealer hits...{Style.RESET_ALL}")
        deal_card(dealer_hand)
        time.sleep(0.5)
    
    # Reveal hands
    if general_settings.get('enable_animations'):
        animations.animate_dealer_reveal(dealer_hand[1])
    
    display_hands(dealer_hand, player_hand, reveal_dealer=True)
    time.sleep(1.5)
    
    dealer_score = calculate_score(dealer_hand)
    player_score = calculate_score(player_hand)
    
    print(f"\n{Fore.MAGENTA}Dealer's score: {dealer_score}{Style.RESET_ALL}")
    print(f"{Fore.GREEN}Your score: {player_score}{Style.RESET_ALL}\n")
    time.sleep(1.5)
    
    # Determine winner
    if dealer_score > 21:
        print(f"{Fore.GREEN}{Style.BRIGHT}Dealer busts with {dealer_score}! You win!{Style.RESET_ALL}")
        credits += int(bet * 1.9)  # Return original bet plus winnings
    elif player_score > dealer_score:
        print(f"{Fore.GREEN}{Style.BRIGHT}You win!{Style.RESET_ALL}")
        credits += int(bet * 1.9)
    elif player_score < dealer_score:
        print(f"{Fore.RED}{Style.BRIGHT}Dealer wins!{Style.RESET_ALL}")
    else:
        print(f"{Fore.YELLOW}{Style.BRIGHT}It's a tie! Your bet is returned.{Style.RESET_ALL}")
        credits += bet
    
    print(f"{Fore.YELLOW}Credits: {credits}{Style.RESET_ALL}\n")
    return credits