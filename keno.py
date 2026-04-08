import random
import time
from colorama import Fore, Back, Style, init
import animations

init(autoreset=True)

# The player will choose 10 numbers between 1 and 80. The game will then randomly draw 20 numbers from the same range. If any match, they players wins. The more numbers they match, the bigger the win.
# Payouts:
# 0 hits: lose bet
# 1 hit: win 1.25x bet
# 2 hits: win 1.75x bet
# 3 hits: win 2.5x bet
# 4 hits: win 3x bet
# 5 hits: win 3.5x bet
# 6 hits: win 4x bet
# 7 hits: win 4.5x bet
# 8 hits: win 5x bet
# 9 hits: win 5.5x bet
# 10 hits: win 10x bet

PAYOUT_MULTIPLIERS = {0: 0, 1: 1, 2: 1.5, 3: 2, 4: 3, 5: 4, 6: 5, 7: 7, 8: 9, 9: 12, 10: 20}

def print_header(text):
    """Print formatted header."""
    print("\n" + "=" * 60)
    print(f"{Fore.CYAN}{Style.BRIGHT}{text.center(60)}{Style.RESET_ALL}")
    print("=" * 60 + "\n")

def get_bet(credits, min_bet=5, max_bet=1000):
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

def draw_board(picks):
    """Display the keno board."""
    print("\nKeno Board: ")
    for i in range(1, 81):
        if i in picks:
            print(f"{Fore.GREEN}[{i:2}]{Style.RESET_ALL}", end=" ")
        else:
            print(f" {i:2} ", end=" ")
        if i % 10 == 0:
            print()

def play_keno(credits, general_settings=None):
    """Play keno and return updated credits."""
    if general_settings is None:
        general_settings = {'enable_animations': True, 'animation_speed': 'normal'}
    
    print_header("🎰 KENO 🎰")
    
    # Get bet
    bet = get_bet(credits, min_bet=5, max_bet=1000)
    credits -= bet
    
    # Get player picks
    while True:
        try:
            picks_input = input(f"\n{Fore.CYAN}Enter your 10 picks (1-80) separated by spaces: {Style.RESET_ALL}").split()
            if len(picks_input) != 10:
                print(f"{Fore.RED}Please enter exactly 10 numbers.{Style.RESET_ALL}")
                continue
            picks = [int(pick) for pick in picks_input]
            if not all(1 <= pick <= 80 for pick in picks):
                print(f"{Fore.RED}Please enter numbers between 1 and 80.{Style.RESET_ALL}")
                continue
            if len(set(picks)) != 10:
                print(f"{Fore.RED}Please enter 10 unique numbers.{Style.RESET_ALL}")
                continue
            break
        except ValueError:
            print(f"{Fore.RED}Please enter valid numbers.{Style.RESET_ALL}")
    
    # Draw board
    draw_board(picks)
    
    # Draw numbers with animation
    print(f"\n{Fore.CYAN}Drawing 20 numbers...{Style.RESET_ALL}\n")
    if general_settings.get('enable_animations'):
        animations.animate_ball_draw(20)
    else:
        time.sleep(1)
    
    drawn_numbers = random.sample(range(1, 81), 20)
    print(f"{Fore.MAGENTA}Drawn numbers: {drawn_numbers}{Style.RESET_ALL}\n")
    time.sleep(1.5)
    
    # Calculate hits
    hits = [num for num in picks if num in drawn_numbers]
    num_hits = len(hits)
    
    time.sleep(1)
    print(f"{Fore.GREEN}You hit {num_hits} numbers: {hits}{Style.RESET_ALL}\n")
    
    # Calculate winnings
    multiplier = PAYOUT_MULTIPLIERS[num_hits]
    winnings = int(bet * multiplier)
    
    if multiplier == 0:
        print(f"{Fore.RED}{Style.BRIGHT}Sorry, you lost!{Style.RESET_ALL}")
    else:
        print(f"{Fore.GREEN}{Style.BRIGHT}You won {winnings} credits! ({multiplier}x multiplier){Style.RESET_ALL}")
        if general_settings.get('enable_animations'):
            animations.animate_money_display(winnings, won=True)
        credits += winnings
    
    print(f"{Fore.YELLOW}Credits: {credits}{Style.RESET_ALL}\n")
    return credits