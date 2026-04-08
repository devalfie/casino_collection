import random
import time
from colorama import Fore, Back, Style, init
import animations

init(autoreset=True)

# The player can bet between 10 and 5,000 units

CHOICES = ["rock", "paper", "scissors"]

def print_header(text):
    """Print formatted header."""
    print("\n" + "=" * 60)
    print(f"{Fore.CYAN}{Style.BRIGHT}{text.center(60)}{Style.RESET_ALL}")
    print("=" * 60 + "\n")

def get_bet(credits, min_bet=10, max_bet=5000):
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

def play_rps(credits, general_settings=None):
    """Play rock-paper-scissors and return updated credits."""
    if general_settings is None:
        general_settings = {'enable_animations': True, 'animation_speed': 'normal'}
    
    print_header("✂️  ROCK, PAPER, SCISSORS ✂️")
    
    while credits > 0:
        if credits <= 0:
            print(f"{Fore.RED}{Style.BRIGHT}Game Over! You're out of credits!{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Final Credits: {credits}{Style.RESET_ALL}\n")
            return credits
        
        # Get bet
        bet = get_bet(credits, min_bet=10, max_bet=5000)
        credits -= bet
        
        # Get player choice
        print(f"\n{Fore.CYAN}Enter your choice (rock, paper, scissors):  {Style.RESET_ALL}")
        while True:
            user_choice = input("> ").lower().strip()
            if user_choice not in CHOICES:
                print(f"{Fore.RED}Invalid choice. Please enter 'rock', 'paper', or 'scissors'.{Style.RESET_ALL}")
                continue
            break
        
        computer_choice = random.choice(CHOICES)
        if general_settings.get('enable_animations'):
            animations.animate_rps_throw(f"✊ {user_choice}")
        print(f"\n{Fore.MAGENTA}Computer chose: {computer_choice}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}You chose: {user_choice}{Style.RESET_ALL}\n")
        time.sleep(1.5)
        
        # Determine winner
        if user_choice == computer_choice:
            print(f"{Fore.YELLOW}{Style.BRIGHT}It's a tie! Your bet is returned.{Style.RESET_ALL}")
            credits += bet
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "paper" and computer_choice == "rock") or \
             (user_choice == "scissors" and computer_choice == "paper"):
            print(f"{Fore.GREEN}{Style.BRIGHT}You win! You earned {bet} credits!{Style.RESET_ALL}")
            credits += int(bet * 1.9)
        else:
            print(f"{Fore.RED}{Style.BRIGHT}Computer wins! You lost {bet} credits.{Style.RESET_ALL}")
        
        print(f"{Fore.YELLOW}Credits: {credits}{Style.RESET_ALL}\n")
        
        # Play again prompt
        if credits > 0:
            play_again = input(f"{Fore.CYAN}Play again? (y/n): {Style.RESET_ALL}").lower().strip()
            if play_again != 'y':
                break
    
    print(f"{Fore.YELLOW}{Style.BRIGHT}Final Credits: {credits}{Style.RESET_ALL}\n")
    return credits