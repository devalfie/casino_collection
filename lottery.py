import random
import time
from colorama import Fore, Style, init
import animations

init(autoreset=True)

# The player enters 5 numbers between 1 and 25. The game generates 5 random numbers in the same range.
# Payouts:
# 0 matches: lose bet
# 1 match: win 1.25x bet
# 2 matches: win 2x bet
# 3 matches: win 4x bet
# 4 matches: win 8x bet
# 5 matches: win 15x bet

PAYOUT_MULTIPLIERS = {
    0: 0,
    1: 0.5,
    2: 1,
    3: 3,
    4: 10,
    5: 50
}

def print_header(text):
    """Print formatted header."""
    print("\n" + "=" * 60)
    print(f"{Fore.CYAN}{Style.BRIGHT}{text.center(60)}{Style.RESET_ALL}")
    print("=" * 60 + "\n")

def generate_numbers():
    """Generate 5 numbers, each between 1 and 25."""
    return [random.randint(1, 25) for _ in range(5)]

def reveal_numbers(user_numbers, drawn_numbers):
    """Reveal the drawn numbers, highlighting matches."""
    print(f"{Fore.MAGENTA} -= {Style.RESET_ALL}", end=" ")
    for i in drawn_numbers:
        if i in user_numbers:
            print(f"{Fore.GREEN}{i} {Fore.MAGENTA}-={Style.RESET_ALL}", end=" ")
        else:
            print(f"{Fore.RED}{i}{Fore.MAGENTA}-={Style.RESET_ALL}", end=" ")
        time.sleep(0.5)
    print("\n")

def play_lottery(credits, general_settings=None):
    if general_settings is None:
        general_settings = {'enable_animations': True, 'animation_speed': 'normal'}
    
    print_header("🎟️ LOTTERY 🎟️")
    
    while True:
        try:
            bet = int(input(f"{Fore.YELLOW}Enter your bet (1-10,000): {Style.RESET_ALL}"))
            if bet < 1:
                print(f"{Fore.RED}Bet must be at least 1 unit!{Style.RESET_ALL}")
                continue
            elif bet > 10000:
                print(f"{Fore.RED}Bet cannot exceed 10,000 units!{Style.RESET_ALL}")
                continue
            elif bet > credits:
                print(f"{Fore.RED}You don't have enough credits! Max: {credits}{Style.RESET_ALL}")
                continue
            break
        except ValueError:
            print(f"{Fore.RED}Please enter a valid number.{Style.RESET_ALL}")

    credits -= bet
    
    while True:
        try:
            user_numbers = input(f"{Fore.CYAN}Enter 5 numbers between 1 and 25, separated by spaces: {Style.RESET_ALL}")
            user_numbers = [int(num) for num in user_numbers.split()]
            if len(user_numbers) != 5:
                print(f"{Fore.RED}Please enter exactly 5 numbers.{Style.RESET_ALL}")
                continue
            if not all(1 <= num <= 25 for num in user_numbers):
                print(f"{Fore.RED}Numbers must be between 1 and 25!{Style.RESET_ALL}")
                continue
            if len(set(user_numbers)) != 5:
                print(f"{Fore.RED}Please enter 5 unique numbers.{Style.RESET_ALL}")
                continue
            break
        except ValueError:
            print(f"{Fore.RED}Please enter valid numbers.{Style.RESET_ALL}")

    print(f"\n{Fore.CYAN}Drawing lottery numbers...{Style.RESET_ALL}\n")
    if general_settings.get('enable_animations'):
        animations.animate_ball_draw(5)
    else:
        time.sleep(1.5)
    
    drawn_numbers = generate_numbers()
    
    if not general_settings.get('enable_animations'):
        reveal_numbers(user_numbers, drawn_numbers)

    matches = len(set(user_numbers) & set(drawn_numbers))
    multiplier = PAYOUT_MULTIPLIERS[matches]
    winnings = int(bet * multiplier)

    print(f"\n{Fore.MAGENTA}Drawn numbers: {drawn_numbers}{Style.RESET_ALL}\n")

    if matches == 0:
        print(f"{Fore.RED}{Style.BRIGHT}No matches. You lost your bet of {bet} credits.{Style.RESET_ALL}")
    else:
        print(f"{Fore.GREEN}{Style.BRIGHT}{matches} match{'es' if matches != 1 else ''}! You win {winnings} credits!{Style.RESET_ALL}")
        if general_settings.get('enable_animations'):
            animations.animate_money_display(winnings, won=True)
        credits += winnings

    print(f"\n{Fore.YELLOW}Credits: {credits}{Style.RESET_ALL}\n")
    return credits