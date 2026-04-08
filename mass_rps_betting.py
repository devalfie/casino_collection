import random
import time
from colorama import Fore, Back, Style, init
import animations

init(autoreset=True)

# Each game costs the player 10 units, if they win the game they will gain 1.5x their bet, if they lose they will lose their bet. If the outcome of the simulation is a draw, the player will get 3x their bet back.

NAMES = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Tod", "Hannah", "Ivan", "Judy"]
CHOICES = ["rock", "paper", "scissors"]

def print_header(text):
    """Print formatted header."""
    print("\n" + "=" * 60)
    print(f"{Fore.CYAN}{Style.BRIGHT}{text.center(60)}{Style.RESET_ALL}")
    print("=" * 60 + "\n")

def get_bet(credits, min_bet=10, max_bet=1000):
    """Prompt player for bet amount."""
    print(f"{Fore.YELLOW}Your Credits: {Style.BRIGHT}{credits}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Minimum bet: {min_bet} | Maximum bet: {max_bet}{Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}Each simulation costs 10 units per game played.{Style.RESET_ALL}\n")
    
    while True:
        try:
            bet = int(input("Enter your bet (total stake): "))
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

def play_mass_rps(credits, general_settings=None):
    """Play mass RPS betting and return updated credits."""
    if general_settings is None:
        general_settings = {'enable_animations': True, 'animation_speed': 'normal'}
    
    print_header("🎭 MASS RPS BETTING 🎭")
    
    # Get bet
    bet = get_bet(credits, min_bet=10, max_bet=1000)
    credits -= bet
    
    # Get number of games
    print(f"\n{Fore.CYAN}How many games would you like to simulate? (100-1,000): {Style.RESET_ALL}")
    while True:
        try:
            num_games = int(input("> "))
            if 100 <= num_games <= 10000:
                break
            else:
                print(f"{Fore.RED}Please enter a number between 100 and 10,000.{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}Invalid input, please enter a valid number.{Style.RESET_ALL}")
    
    # Select two random players
    players = [random.choice(NAMES), random.choice(NAMES)]
    print(f"\n{Fore.MAGENTA}{players[0]} vs {players[1]}{Style.RESET_ALL}")
    
    # Get player's bet
    print(f"\n{Fore.CYAN}Who do you want to bet on? ({players[0]}/{players[1]}): {Style.RESET_ALL}")
    while True:
        person_to_bet_on = input("> ").strip()
        if person_to_bet_on in players:
            break
        else:
            print(f"{Fore.RED}Invalid player name. Please choose again.{Style.RESET_ALL}")
    
    # Simulate games
    print(f"\n{Fore.CYAN}Simulating {num_games} games...{Style.RESET_ALL}\n")
    
    if general_settings.get('enable_animations'):
        animations.animate_mass_rps_simulation(num_games)
    
    results = {"player1": 0, "player2": 0, "draw": 0}
    for _ in range(num_games):
        player1_choice = random.choice(CHOICES)
        player2_choice = random.choice(CHOICES)
        
        if player1_choice == player2_choice:
            results["draw"] += 1
        elif (player1_choice == "rock" and player2_choice == "scissors") or \
             (player1_choice == "paper" and player2_choice == "rock") or \
             (player1_choice == "scissors" and player2_choice == "paper"):
            results["player1"] += 1
        else:
            results["player2"] += 1
    
    # Display results
    print(f"{Fore.MAGENTA}Final Results:{Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}{players[0]}: {results['player1']} wins{Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}{players[1]}: {results['player2']} wins{Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}Draws: {results['draw']}{Style.RESET_ALL}\n")
    time.sleep(2)
    
    # Determine payout
    if person_to_bet_on == players[0]:
        bet_player_wins = results["player1"]
        other_player_wins = results["player2"]
    else:
        bet_player_wins = results["player2"]
        other_player_wins = results["player1"]
    
    winnings = 0
    if results["draw"] > 0 and (bet_player_wins > 0 or other_player_wins == 0):
        # Draws give 1.2x bet
        winnings = int(bet * 1.2)
        print(f"{Fore.GREEN}{Style.BRIGHT}Draw occurred! You won {winnings} credits! (1.2x multiplier){Style.RESET_ALL}")
        credits += winnings
    elif bet_player_wins > other_player_wins:
        # Your player wins: 1.5x bet
        winnings = int(bet * 1.5)
        print(f"{Fore.GREEN}{Style.BRIGHT}{person_to_bet_on} won! You earned {winnings} credits! (1.5x multiplier){Style.RESET_ALL}")
        credits += winnings
    else:
        # You lose your bet
        print(f"{Fore.RED}{Style.BRIGHT}Your player lost. You lost {bet} credits.{Style.RESET_ALL}")
    
    if general_settings.get('enable_animations'):
        animations.animate_money_display(winnings if winnings else bet, won=(winnings > 0))
    
    print(f"{Fore.YELLOW}Credits: {credits}{Style.RESET_ALL}\n")
    return credits