import random
import time
from colorama import Fore, Style, init
import animations

init(autoreset=True)

def print_header(text):
    """Print formatted header."""
    print("\n" + "=" * 60)
    print(f"{Fore.CYAN}{Style.BRIGHT}{text.center(60)}{Style.RESET_ALL}")
    print("=" * 60 + "\n")

def get_bet(credits, min_bet=1, max_bet=10000):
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

def get_user_input():
    """Get user input to continue or stop."""
    while True:
        user_input = input(f"{Fore.YELLOW}Press Enter to move forward or type 'stop' to cash out: {Style.RESET_ALL}").strip().lower()
        if user_input == '':
            return True
        elif user_input == 'stop':
            return False
        else:
            print(f"{Fore.RED}Invalid input. Please press Enter or type 'stop'.{Style.RESET_ALL}")

def render_road(player_position, road_length, winnings, multiplier, car_chance, enable_animations=True):
    """Render the road with the player's position."""
    print(f"{Fore.YELLOW}Winnings: {winnings} credits | Multiplier: {multiplier:.2f}x | Car Chance: {car_chance*100:.1f}%{Style.RESET_ALL}\n")

    road = ''
    for i in range(road_length):
        if i < player_position:
            road += '🚗'  # Passed cars
        elif i == player_position:
            road += '👤'  # Player
        else:
            road += '🛑'  # Stop signs ahead

    print(road)

    if enable_animations:
        # Show risk meter
        risk_level = int(car_chance * 100)
        risk_bar = '█' * (risk_level // 5) + '░' * (20 - risk_level // 5)
        risk_color = Fore.GREEN if risk_level < 20 else Fore.YELLOW if risk_level < 40 else Fore.RED
        print(f"\n{risk_color}Risk Meter: [{risk_bar}] {risk_level}%{Style.RESET_ALL}")

def calculate_winnings(bet, multiplier):
    """Calculate winnings based on bet and multiplier."""
    return int(bet * multiplier)

def play_chicken(credits, general_settings=None, game_settings=None):
    """Play the Chicken Game and return updated credits."""
    if general_settings is None:
        general_settings = {'enable_animations': True, 'animation_speed': 'normal'}
    if game_settings is None:
        game_settings = {
            'minimum_bet': 1,
            'maximum_bet': 10000,
            'road_length': 20,
            'starting_car_chance': 0.01,
            'car_chance_increase': 0.01
        }

    print_header("🐔 CHICKEN GAME 🐔")

    # Get bet using settings
    min_bet = game_settings.get('chicken_minimum_bet', 1)
    max_bet = game_settings.get('chicken_maximum_bet', 10000)
    road_length = game_settings.get('chicken_road_length', 20)
    starting_car_chance = game_settings.get('chicken_starting_car_chance', 0.01)
    car_chance_increase = game_settings.get('chicken_car_chance_increase', 0.01)

    bet = get_bet(credits, min_bet, max_bet)
    credits -= bet

    print(f"\n{Fore.YELLOW}You have bet {bet} credits. Cross the road without getting hit by cars!{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Each step forward increases your multiplier but also the chance of getting hit.{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Type 'stop' or press Enter to continue moving forward.{Style.RESET_ALL}\n")

    # Game state
    player_position = 0
    multiplier = 0.5
    winnings = 0
    car_chance = starting_car_chance

    # Generate dynamic multiplier and risk arrays based on road length
    multipliers = [0.5 + i * 0.25 for i in range(road_length)]
    risk_increases = [car_chance_increase + i * 0.005 for i in range(road_length)]

    enable_animations = general_settings.get('enable_animations', True)

    while True:
        # Render current state
        render_road(player_position, road_length, winnings, multiplier, car_chance, enable_animations)

        # Check if player reached the end
        if player_position >= road_length - 1:
            print(f"\n{Fore.GREEN}{Style.BRIGHT}🎉 Congratulations! You made it across safely! 🎉{Style.RESET_ALL}")
            final_winnings = calculate_winnings(bet, multiplier)
            credits += final_winnings
            if enable_animations:
                animations.animate_chicken_win(final_winnings)
            print(f"{Fore.GREEN}You won {final_winnings} credits!{Style.RESET_ALL}")
            break

        # Get player input
        if not get_user_input():
            # Player chose to cash out
            final_winnings = calculate_winnings(bet, multiplier)
            credits += final_winnings
            print(f"\n{Fore.GREEN}{Style.BRIGHT}You cashed out safely with {final_winnings} credits!{Style.RESET_ALL}")
            if enable_animations:
                animations.animate_money_display(final_winnings, won=True)
            break

        # Player chose to move forward
        if enable_animations:
            animations.animate_chicken_step(player_position, winnings, multiplier, car_chance)

        # Check for car collision
        if random.random() < car_chance:
            print(f"\n{Fore.RED}{Style.BRIGHT}🚗💥 Oh no! You got hit by a car! 🚗💥{Style.RESET_ALL}")
            if enable_animations:
                animations.animate_chicken_crash()
            print(f"{Fore.RED}You lost your {bet} credit bet!{Style.RESET_ALL}")
            break

        # Move forward successfully
        player_position += 1
        multiplier = multipliers[min(player_position, len(multipliers) - 1)]
        car_chance += risk_increases[min(player_position, len(risk_increases) - 1)]
        winnings = calculate_winnings(bet, multiplier)

        print(f"{Fore.GREEN}✓ Safe! Moved to position {player_position + 1}.{Style.RESET_ALL}\n")

        # Small delay between moves
        time.sleep(0.5)

    print(f"\n{Fore.YELLOW}Credits: {credits}{Style.RESET_ALL}\n")
    return credits

            