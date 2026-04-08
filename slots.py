import random
import time
from colorama import Fore, Back, Style, init
import animations

init(autoreset=True)

# The player can bet between 1 and 500 units

DIGIT_KEY = ["🍒", "🍋", "🍊", "🍇", "🔔", "💎", "7️⃣", "⭐", "🍀"]

def print_header(text):
    """Print formatted header."""
    print("\n" + "=" * 60)
    print(f"{Fore.CYAN}{Style.BRIGHT}{text.center(60)}{Style.RESET_ALL}")
    print("=" * 60 + "\n")

def get_bet(credits, min_bet=1, max_bet=500):
    """Prompt player for bet amount."""
    print(f"{Fore.YELLOW}Your Credits: {Style.BRIGHT}{credits}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Minimum bet: {min_bet} | Maximum bet: {max_bet}{Style.RESET_ALL}\n")
    
    while True:
        try:
            bet = int(input("Enter your bet: "))
            if bet < min_bet:
                print(f"{Fore.RED}Bet must be at least {min_bet} unit!{Style.RESET_ALL}")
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

class SlotGame:
    """Slots game class."""
    def __init__(self, bet, general_settings=None):
        self.digits = [0, 0, 0]
        self.spin_force = [0, 0, 0]
        self.bet = bet
        self.general_settings = general_settings or {'enable_animations': True, 'animation_speed': 'normal'}
    
    def spin_slots(self):
        """Spin the reels."""
        self.spin_force = [random.randint(10, 40) for _ in range(3)]
        for i in range(3):
            self.digits[i] = (self.digits[i] + self.spin_force[i]) % len(DIGIT_KEY)
    
    def check_win(self):
        """Check win condition and return multiplier."""
        # All three match
        if self.digits[0] == self.digits[1] == self.digits[2]:
            return 10  # 10x multiplier for three of a kind
        # Two match
        elif self.digits[0] == self.digits[1] or self.digits[1] == self.digits[2] or self.digits[0] == self.digits[2]:
            return 2  # 2x multiplier for pair
        # Has diamond (index 5)
        elif 5 in self.digits:
            return 1  # 1x multiplier (break even)
        else:
            return 0  # Loss
    
    def display_slots_spin(self):
        """Animate and display the slots spin."""
        if self.general_settings.get('enable_animations'):
            delay = animations.get_animation_delay(self.general_settings.get('animation_speed', 'normal'))
            max_force = max(self.spin_force)
            for i in range(max_force, 0, -1):
                display = ""
                for j in range(3):
                    if self.spin_force[j] > i:
                        symbol_index = (self.digits[j] - i + j) % len(DIGIT_KEY)
                        display += DIGIT_KEY[symbol_index] + " "
                    else:
                        display += DIGIT_KEY[self.digits[j]] + " "
                print(display, end="\r", flush=True)
                time.sleep(delay)
        
        final_display = " ".join(DIGIT_KEY[d] for d in self.digits)
        print(f"{Fore.YELLOW}{Style.BRIGHT}{final_display}{Style.RESET_ALL}\n")
    
    def play_round(self):
        """Play a single round and return net change in credits."""
        print(f"{Fore.YELLOW}{Style.BRIGHT}Bet: {self.bet}{Style.RESET_ALL}\n")
        input(f"{Fore.CYAN}Press Enter to spin the slots...{Style.RESET_ALL}")
        
        self.spin_slots()
        print()
        self.display_slots_spin()        
        time.sleep(1.5)        
        win_multiplier = self.check_win()
        
        if win_multiplier == 10:
            winnings = self.bet * 5
            print(f"{Fore.GREEN}{Style.BRIGHT}🎉 JACKPOT! Three of a kind! 🎉{Style.RESET_ALL}")
            print(f"{Fore.GREEN}You won {winnings} credits!{Style.RESET_ALL}")
            if self.general_settings.get('enable_animations'):
                animations.animate_money_display(winnings, won=True)
            return winnings
        elif win_multiplier == 2:
            winnings = self.bet * 1
            print(f"{Fore.GREEN}{Style.BRIGHT}Great! Two of a kind!{Style.RESET_ALL}")
            print(f"{Fore.GREEN}You won {winnings} credits!{Style.RESET_ALL}")
            if self.general_settings.get('enable_animations'):
                animations.animate_money_display(winnings, won=True)
            return winnings
        elif win_multiplier == 1:
            print(f"{Fore.YELLOW}{Style.BRIGHT}Nice! You hit a diamond!{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Your bet is returned!{Style.RESET_ALL}")
            return 0  # Break even
        else:
            print(f"{Fore.RED}{Style.BRIGHT}Sorry, you lost this round.{Style.RESET_ALL}")
            return -self.bet

def play_slots(credits, general_settings=None):
    """Play slots and return updated credits."""
    if general_settings is None:
        general_settings = {'enable_animations': True, 'animation_speed': 'normal'}
    
    print_header("🎰 SLOTS 🎰")
    
    while True:
        if credits <= 0:
            print(f"{Fore.RED}{Style.BRIGHT}Game Over! You're out of credits!{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Final Credits: {credits}{Style.RESET_ALL}\n")
            return credits
        
        bet = get_bet(credits, min_bet=1, max_bet=500)
        credits -= bet
        
        game = SlotGame(bet, general_settings)
        result = game.play_round()
        credits += result
        
        print(f"{Fore.YELLOW}Credits: {credits}{Style.RESET_ALL}\n")
        
        if credits > 0:
            play_again = input(f"{Fore.CYAN}Play again? (y/n): {Style.RESET_ALL}").lower().strip()
            if play_again != 'y':
                break
        print()
    
    print(f"{Fore.YELLOW}{Style.BRIGHT}Final Credits: {credits}{Style.RESET_ALL}\n")
    return credits