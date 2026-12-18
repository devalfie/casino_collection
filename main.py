from colorama import Fore, Back, Style, init
import blackjack
import slots
import keno
import rps
import mass_rps_betting
import lottery
import chicken_game
import saves
import time
import triva

init(autoreset=True)

def print_header(text):
    """Print formatted header."""
    print("\n" + "=" * 60)
    print(f"{Fore.CYAN}{Style.BRIGHT}{text.center(60)}{Style.RESET_ALL}")
    print("=" * 60 + "\n")

def display_dashboard(credits, general_settings):
    """Display main dashboard."""
    print_header("🎰 CASINO COLLECTION 🎰")
    print(f"{Fore.YELLOW}{Style.BRIGHT}Your Credits: {credits}{Style.RESET_ALL}")
    if general_settings.get('enable_animations'):
        print(f"{Fore.GREEN}[Animations: ON]{Style.RESET_ALL}")
    print(f"\n{Fore.GREEN}1.{Style.RESET_ALL} Play Blackjack")
    print(f"{Fore.GREEN}2.{Style.RESET_ALL} Play Slots")
    print(f"{Fore.GREEN}3.{Style.RESET_ALL} Play Keno")
    print(f"{Fore.GREEN}4.{Style.RESET_ALL} Play Rock, Paper, Scissors")
    print(f"{Fore.GREEN}5.{Style.RESET_ALL} Play Mass RPS Betting")
    print(f"{Fore.GREEN}6.{Style.RESET_ALL} Play Lottery")
    print(f"{Fore.GREEN}7.{Style.RESET_ALL} Play Chicken Game")
    print(f"{Fore.GREEN}8. {Style.RESET_ALL}Play Trivia")
    print(f"{Fore.BLUE}9.{Style.RESET_ALL} Saves")
    print(f"{Fore.CYAN}10.{Style.RESET_ALL} Settings")
    print(f"{Fore.RED}0.{Style.RESET_ALL} Quit")
    print()

def configure_general_settings():
    """Configure general game settings."""
    print_header("GENERAL SETTINGS")
    
    settings = saves.DEFAULT_GENERAL_SETTINGS.copy()
    
    # Color scheme selection
    print(f"{Fore.CYAN}Color Scheme:{Style.RESET_ALL}")
    print(f"  1. Default (Cyan/Green/Yellow)")
    print(f"  2. Dark (Dark Blue/Gray)")
    print(f"  3. Light (White text)")
    print(f"  4. Neon (Magenta/Cyan)")
    print(f"  5. Plain (No colors)\n")
    
    while True:
        try:
            choice = int(input("Select color scheme (1-5): "))
            if choice == 1:
                settings['color_scheme'] = 'default'
                break
            elif choice == 2:
                settings['color_scheme'] = 'dark'
                break
            elif choice == 3:
                settings['color_scheme'] = 'light'
                break
            elif choice == 4:
                settings['color_scheme'] = 'neon'
                break
            elif choice == 5:
                settings['color_scheme'] = 'plain'
                break
            else:
                print(f"{Fore.RED}Invalid choice!{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}Please enter a valid number.{Style.RESET_ALL}")
    
    # Animations setting
    print(f"\n{Fore.CYAN}Enable Animations:{Style.RESET_ALL}")
    print(f"  1. Yes")
    print(f"  2. No\n")
    
    while True:
        try:
            choice = int(input("Enable animations? (1-2): "))
            if choice == 1:
                settings['enable_animations'] = True
                break
            elif choice == 2:
                settings['enable_animations'] = False
                break
            else:
                print(f"{Fore.RED}Invalid choice!{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}Please enter a valid number.{Style.RESET_ALL}")
    
    # Animation speed
    if settings['enable_animations']:
        print(f"\n{Fore.CYAN}Animation Speed:{Style.RESET_ALL}")
        print(f"  1. Fast")
        print(f"  2. Normal")
        print(f"  3. Slow\n")
        
        while True:
            try:
                choice = int(input("Select animation speed (1-3): "))
                if choice == 1:
                    settings['animation_speed'] = 'fast'
                    break
                elif choice == 2:
                    settings['animation_speed'] = 'normal'
                    break
                elif choice == 3:
                    settings['animation_speed'] = 'slow'
                    break
                else:
                    print(f"{Fore.RED}Invalid choice!{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED}Please enter a valid number.{Style.RESET_ALL}")
    
    # Difficulty setting
    print(f"\n{Fore.CYAN}Difficulty:{Style.RESET_ALL}")
    print(f"  1. Easy (better player odds)")
    print(f"  2. Normal (balanced)")
    print(f"  3. Hard (house favored)\n")
    
    while True:
        try:
            choice = int(input("Select difficulty (1-3): "))
            if choice == 1:
                settings['difficulty'] = 'easy'
                break
            elif choice == 2:
                settings['difficulty'] = 'normal'
                break
            elif choice == 3:
                settings['difficulty'] = 'hard'
                break
            else:
                print(f"{Fore.RED}Invalid choice!{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}Please enter a valid number.{Style.RESET_ALL}")
    
    return settings

def configure_game_settings():
    """Configure game-specific settings."""
    print_header("GAME-SPECIFIC SETTINGS")
    
    settings = saves.DEFAULT_GAME_SETTINGS.copy()
    
    # Blackjack settings
    print(f"{Fore.CYAN}Blackjack - Dealer stands on soft 17? (y/n):{Style.RESET_ALL}")
    settings['blackjack_dealer_stands_on_soft_17'] = input("> ").lower() == 'y'
    
    print(f"{Fore.CYAN}Blackjack - Allow double after split? (y/n):{Style.RESET_ALL}")
    settings['blackjack_allow_double_after_split'] = input("> ").lower() == 'y'
    
    # Keno settings
    print(f"\n{Fore.CYAN}Keno - Numbers to pick (1-10):{Style.RESET_ALL}")
    while True:
        try:
            value = int(input("> "))
            if 1 <= value <= 10:
                settings['keno_pick_count'] = value
                break
            else:
                print(f"{Fore.RED}Must be between 1 and 10!{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}Please enter a valid number.{Style.RESET_ALL}")
    
    # Lottery settings
    print(f"\n{Fore.CYAN}Lottery - Numbers to pick (1-20):{Style.RESET_ALL}")
    while True:
        try:
            value = int(input("> "))
            if 1 <= value <= 20:
                settings['lottery_pick_count'] = value
                break
            else:
                print(f"{Fore.RED}Must be between 1 and 20!{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}Please enter a valid number.{Style.RESET_ALL}")
    
    # RPS advanced moves
    print(f"\n{Fore.CYAN}RPS - Allow Lizard & Spock modes? (y/n):{Style.RESET_ALL}")
    settings['rps_allow_advanced_moves'] = input("> ").lower() == 'y'
    
    # Chicken game settings
    print(f"\n{Fore.CYAN}Chicken Game - Minimum bet (1-1000):{Style.RESET_ALL}")
    while True:
        try:
            value = int(input("> "))
            if 1 <= value <= 1000:
                settings['chicken_minimum_bet'] = value
                break
            else:
                print(f"{Fore.RED}Must be between 1 and 1000!{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}Please enter a valid number.{Style.RESET_ALL}")
    
    print(f"\n{Fore.CYAN}Chicken Game - Maximum bet (100-10000):{Style.RESET_ALL}")
    while True:
        try:
            value = int(input("> "))
            if 100 <= value <= 10000:
                settings['chicken_maximum_bet'] = value
                break
            else:
                print(f"{Fore.RED}Must be between 100 and 10000!{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}Please enter a valid number.{Style.RESET_ALL}")
    
    print(f"\n{Fore.CYAN}Chicken Game - Road length (10-50):{Style.RESET_ALL}")
    while True:
        try:
            value = int(input("> "))
            if 10 <= value <= 50:
                settings['chicken_road_length'] = value
                break
            else:
                print(f"{Fore.RED}Must be between 10 and 50!{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}Please enter a valid number.{Style.RESET_ALL}")
    
    return settings

def display_settings_menu(current_save):
    """Display settings menu and allow user to modify settings."""
    while True:
        print_header("SETTINGS MENU")
        
        print(f"{Fore.CYAN}Current Settings:{Style.RESET_ALL}")
        print(f"  Color Scheme: {Fore.YELLOW}{current_save['general_settings']['color_scheme']}{Style.RESET_ALL}")
        print(f"  Animations: {Fore.YELLOW}{'ON' if current_save['general_settings']['enable_animations'] else 'OFF'}{Style.RESET_ALL}")
        print(f"  Animation Speed: {Fore.YELLOW}{current_save['general_settings']['animation_speed']}{Style.RESET_ALL}")
        print(f"  Difficulty: {Fore.YELLOW}{current_save['general_settings']['difficulty']}{Style.RESET_ALL}\n")
        
        print(f"{Fore.GREEN}1.{Style.RESET_ALL} Change Color Scheme")
        print(f"{Fore.GREEN}2.{Style.RESET_ALL} Toggle Animations")
        print(f"{Fore.GREEN}3.{Style.RESET_ALL} Change Animation Speed")
        print(f"{Fore.GREEN}4.{Style.RESET_ALL} Change Difficulty")
        print(f"{Fore.GREEN}5.{Style.RESET_ALL} Configure Game-Specific Settings")
        print(f"{Fore.RED}6.{Style.RESET_ALL} Back to Main Menu\n")
        
        choice = input("Select an option: ").strip()
        
        if choice == '1':
            print(f"\n{Fore.CYAN}Color Scheme Options:{Style.RESET_ALL}")
            print(f"  1. default  2. dark  3. light  4. neon  5. plain\n")
            scheme = input("Select scheme (1-5): ").strip()
            schemes = {'1': 'default', '2': 'dark', '3': 'light', '4': 'neon', '5': 'plain'}
            if scheme in schemes:
                current_save['general_settings']['color_scheme'] = schemes[scheme]
                print(f"{Fore.GREEN}Color scheme updated!{Style.RESET_ALL}\n")
        
        elif choice == '2':
            current_save['general_settings']['enable_animations'] = not current_save['general_settings']['enable_animations']
            print(f"{Fore.GREEN}Animations toggled!{Style.RESET_ALL}\n")
        
        elif choice == '3':
            if current_save['general_settings']['enable_animations']:
                print(f"\n{Fore.CYAN}Animation Speed:{Style.RESET_ALL}")
                print(f"  1. fast  2. normal  3. slow\n")
                speed = input("Select speed (1-3): ").strip()
                speeds = {'1': 'fast', '2': 'normal', '3': 'slow'}
                if speed in speeds:
                    current_save['general_settings']['animation_speed'] = speeds[speed]
                    print(f"{Fore.GREEN}Animation speed updated!{Style.RESET_ALL}\n")
            else:
                print(f"{Fore.YELLOW}Animations are disabled!{Style.RESET_ALL}\n")
        
        elif choice == '4':
            print(f"\n{Fore.CYAN}Difficulty:{Style.RESET_ALL}")
            print(f"  1. easy  2. normal  3. hard\n")
            diff = input("Select difficulty (1-3): ").strip()
            diffs = {'1': 'easy', '2': 'normal', '3': 'hard'}
            if diff in diffs:
                current_save['general_settings']['difficulty'] = diffs[diff]
                print(f"{Fore.GREEN}Difficulty updated!{Style.RESET_ALL}\n")
        
        elif choice == '5':
            current_save['game_settings'] = configure_game_settings()
            print(f"\n{Fore.GREEN}Game settings updated!{Style.RESET_ALL}\n")
        
        elif choice == '6':
            return
        
        else:
            print(f"{Fore.RED}Invalid choice. Try again.{Style.RESET_ALL}\n")

def select_or_create_save():
    """Prompt user to create new save or load existing save."""
    print_header("WELCOME TO CASINO COLLECTION")
    
    existing_saves = saves.get_save_files()
    
    if existing_saves:
        print(f"{Fore.YELLOW}Existing saves found:{Style.RESET_ALL}")
        for i, save in enumerate(existing_saves, 1):
            save_data = saves.load_game(save)
            print(f"  {i}. {Fore.GREEN}{save}{Style.RESET_ALL} - Credits: {Fore.YELLOW}{save_data['credits']}{Style.RESET_ALL} ({save_data['timestamp']})")
        print(f"  {len(existing_saves) + 1}. {Fore.CYAN}Create New Save{Style.RESET_ALL}")
        print(f"  {len(existing_saves) + 2}. {Fore.RED}Exit{Style.RESET_ALL}\n")
        
        while True:
            try:
                choice = int(input("Select an option: "))
                if 1 <= choice <= len(existing_saves):
                    return saves.load_game(existing_saves[choice - 1])
                elif choice == len(existing_saves) + 1:
                    return create_new_save()
                elif choice == len(existing_saves) + 2:
                    print(f"{Fore.RED}Thanks for playing!{Style.RESET_ALL}")
                    exit()
                else:
                    print(f"{Fore.RED}Invalid choice. Try again.{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED}Please enter a valid number.{Style.RESET_ALL}")
    else:
        print(f"{Fore.YELLOW}No saves found. Creating new save...{Style.RESET_ALL}\n")
        return create_new_save()

def create_new_save():
    """Create a new save file with custom settings."""
    print(f"\n{Fore.CYAN}Enter a name for your save:{Style.RESET_ALL}")
    while True:
        save_name = input("> ").strip()
        if not save_name:
            print(f"{Fore.RED}Save name cannot be empty!{Style.RESET_ALL}")
            continue
        
        existing_saves = saves.get_save_files()
        if save_name in existing_saves:
            print(f"{Fore.YELLOW}Save '{save_name}' already exists. Overwrite? (y/n):{Style.RESET_ALL}")
            if input("> ").lower() != 'y':
                continue
        
        # Configure settings before creating save
        print(f"\n{Fore.CYAN}Let's configure your game settings before creating the save!{Style.RESET_ALL}\n")
        time.sleep(1)
        
        general_settings = configure_general_settings()
        game_settings = configure_game_settings()
        
        starting_credits = 1000
        print(f"\n{Fore.CYAN}Enter starting credits (default 1000):{Style.RESET_ALL}")
        try:
            value = int(input("> "))
            if value > 0:
                starting_credits = value
        except ValueError:
            pass
        
        save_data = {
            'name': save_name,
            'credits': starting_credits,
            'timestamp': '',
            'history': [],
            'general_settings': general_settings,
            'game_settings': game_settings
        }
        
        saves.save_game(save_name, starting_credits, None, general_settings, game_settings)
        print(f"\n{Fore.GREEN}Save '{save_name}' created with {starting_credits} starting credits!{Style.RESET_ALL}\n")
        return save_data

def load_game_prompt():
    """Prompt to load a game."""
    existing_saves = saves.get_save_files()
    
    if not existing_saves:
        print(f"{Fore.YELLOW}No saves found!{Style.RESET_ALL}\n")
        return None
    
    print(f"\n{Fore.YELLOW}Available saves:{Style.RESET_ALL}")
    for i, save in enumerate(existing_saves, 1):
        save_data = saves.load_game(save)
        print(f"  {i}. {Fore.GREEN}{save}{Style.RESET_ALL} - Credits: {Fore.YELLOW}{save_data['credits']}{Style.RESET_ALL}")
    print()
    
    while True:
        try:
            choice = int(input("Select a save to load: "))
            if 1 <= choice <= len(existing_saves):
                loaded_save = saves.load_game(existing_saves[choice - 1])
                print(f"{Fore.GREEN}Loaded '{loaded_save['name']}'!{Style.RESET_ALL}\n")
                return loaded_save
            else:
                print(f"{Fore.RED}Invalid choice. Try again.{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}Please enter a valid number.{Style.RESET_ALL}")

def display_saves_menu(current_save):
    """Display comprehensive saves menu with save, load, and delete options."""
    while True:
        print_header("💾 SAVES MENU 💾")

        print(f"{Fore.CYAN}Current Save: {Fore.YELLOW}{current_save['name']}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Credits: {Fore.YELLOW}{current_save['credits']}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Last Saved: {Fore.YELLOW}{current_save.get('timestamp', 'Never')}{Style.RESET_ALL}\n")

        print(f"{Fore.GREEN}1.{Style.RESET_ALL} Save Current Game")
        print(f"{Fore.GREEN}2.{Style.RESET_ALL} Save As New File")
        print(f"{Fore.BLUE}3.{Style.RESET_ALL} Load Game")
        print(f"{Fore.RED}4.{Style.RESET_ALL} Delete Save")
        print(f"{Fore.YELLOW}5.{Style.RESET_ALL} Back to Main Menu\n")

        choice = input("Select an option: ").strip()

        if choice == '1':
            # Save current game
            save_game_prompt(current_save)
            input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")

        elif choice == '2':
            # Save as new file
            print(f"\n{Fore.CYAN}Enter a name for the new save:{Style.RESET_ALL}")
            while True:
                new_name = input("> ").strip()
                if not new_name:
                    print(f"{Fore.RED}Save name cannot be empty!{Style.RESET_ALL}")
                    continue

                existing_saves = saves.get_save_files()
                if new_name in existing_saves:
                    print(f"{Fore.YELLOW}Save '{new_name}' already exists. Overwrite? (y/n):{Style.RESET_ALL}")
                    if input("> ").lower() != 'y':
                        continue

                # Create new save with current data
                saves.save_game(
                    new_name,
                    current_save['credits'],
                    current_save.get('history', []),
                    current_save.get('general_settings', saves.DEFAULT_GENERAL_SETTINGS.copy()),
                    current_save.get('game_settings', saves.DEFAULT_GAME_SETTINGS.copy())
                )
                current_save['name'] = new_name
                current_save['timestamp'] = saves.load_game(new_name)['timestamp']
                print(f"{Fore.GREEN}Game saved as '{new_name}'!{Style.RESET_ALL}\n")
                break

        elif choice == '3':
            # Load game
            loaded = load_game_prompt()
            if loaded:
                return loaded  # Return the loaded save to update current_save
            input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")

        elif choice == '4':
            # Delete save
            existing_saves = saves.get_save_files()

            if not existing_saves:
                print(f"{Fore.YELLOW}No saves found to delete!{Style.RESET_ALL}\n")
                input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
                continue

            print(f"\n{Fore.YELLOW}Available saves to delete:{Style.RESET_ALL}")
            for i, save in enumerate(existing_saves, 1):
                save_data = saves.load_game(save)
                print(f"  {i}. {Fore.GREEN}{save}{Style.RESET_ALL} - Credits: {Fore.YELLOW}{save_data['credits']}{Style.RESET_ALL}")
            print(f"  {len(existing_saves) + 1}. {Fore.RED}Cancel{Style.RESET_ALL}\n")

            while True:
                try:
                    choice = int(input("Select a save to delete: "))
                    if 1 <= choice <= len(existing_saves):
                        save_to_delete = existing_saves[choice - 1]
                        print(f"{Fore.RED}Are you sure you want to delete '{save_to_delete}'? This cannot be undone! (y/n):{Style.RESET_ALL}")
                        if input("> ").lower() == 'y':
                            import os
                            save_path = os.path.join(saves.SAVES_DIR, f"{save_to_delete}.json")
                            if os.path.exists(save_path):
                                os.remove(save_path)
                                print(f"{Fore.GREEN}Save '{save_to_delete}' deleted successfully!{Style.RESET_ALL}")
                                # If we deleted the current save, create a new one
                                if save_to_delete == current_save['name']:
                                    print(f"{Fore.YELLOW}You deleted your current save. Creating a new one...{Style.RESET_ALL}")
                                    return create_new_save()
                            else:
                                print(f"{Fore.RED}Save file not found!{Style.RESET_ALL}")
                        break
                    elif choice == len(existing_saves) + 1:
                        break
                    else:
                        print(f"{Fore.RED}Invalid choice. Try again.{Style.RESET_ALL}")
                except ValueError:
                    print(f"{Fore.RED}Please enter a valid number.{Style.RESET_ALL}")

            input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")

        elif choice == '5':
            break
        else:
            print(f"{Fore.RED}Invalid choice. Please select 1-5.{Style.RESET_ALL}")

    return current_save  # Return current save if no changes

def main():
    """Main game loop."""
    current_save = select_or_create_save()
    games_played = 0
    
    while True:
        display_dashboard(current_save['credits'], current_save.get('general_settings', saves.DEFAULT_GENERAL_SETTINGS))
        
        try:
            choice = input("Select an option: ").strip()
        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}Interrupted. Save before exit? (y/n):{Style.RESET_ALL}")
            if input("> ").lower() == 'y':
                save_game_prompt(current_save)
            print(f"{Fore.RED}Thanks for playing!{Style.RESET_ALL}")
            break
        
        if choice == '1':
            result = blackjack.play_blackjack(current_save['credits'], current_save.get('general_settings', saves.DEFAULT_GENERAL_SETTINGS))
            current_save['credits'] = result
            games_played += 1
        elif choice == '2':
            result = slots.play_slots(current_save['credits'], current_save.get('general_settings', saves.DEFAULT_GENERAL_SETTINGS))
            current_save['credits'] = result
            games_played += 1
        elif choice == '3':
            result = keno.play_keno(current_save['credits'], current_save.get('general_settings', saves.DEFAULT_GENERAL_SETTINGS))
            current_save['credits'] = result
            games_played += 1
        elif choice == '4':
            result = rps.play_rps(current_save['credits'], current_save.get('general_settings', saves.DEFAULT_GENERAL_SETTINGS))
            current_save['credits'] = result
            games_played += 1
        elif choice == '5':
            result = mass_rps_betting.play_mass_rps(current_save['credits'], current_save.get('general_settings', saves.DEFAULT_GENERAL_SETTINGS))
            current_save['credits'] = result
            games_played += 1
        elif choice == '6':
            result = lottery.play_lottery(current_save['credits'], current_save.get('general_settings', saves.DEFAULT_GENERAL_SETTINGS))
            current_save['credits'] = result
            games_played += 1
        elif choice == '7':
            result = chicken_game.play_chicken(current_save['credits'], current_save.get('general_settings', saves.DEFAULT_GENERAL_SETTINGS), current_save.get('game_settings', saves.DEFAULT_GAME_SETTINGS))
            current_save['credits'] = result
            games_played += 1
        elif choice == '8':
            result = triva.play_trivia(current_save['credits'], current_save.get('general_settings', saves.DEFAULT_GAME_SETTINGS))
            current_save['credits'] = result
            games_played += 1
        elif choice == '9':
            current_save = display_saves_menu(current_save)
        elif choice == '10':
            display_settings_menu(current_save)
        elif choice == '0':
            print(f"\n{Fore.YELLOW}Save before exit? (y/n):{Style.RESET_ALL}")
            if input("> ").lower() == 'y':
                save_game_prompt(current_save)
            print(f"{Fore.RED}Thanks for playing!{Style.RESET_ALL}")
            break
        else:
            print(f"{Fore.RED}Invalid choice. Please select 0-9.{Style.RESET_ALL}")

if __name__ == "__main__":
    main()


def select_or_create_save():
    """Prompt user to create new save or load existing save."""
    print_header("WELCOME TO CASINO COLLECTION")
    
    existing_saves = saves.get_save_files()
    
    if existing_saves:
        print(f"{Fore.YELLOW}Existing saves found:{Style.RESET_ALL}")
        for i, save in enumerate(existing_saves, 1):
            save_data = saves.load_game(save)
            print(f"  {i}. {Fore.GREEN}{save}{Style.RESET_ALL} - Credits: {Fore.YELLOW}{save_data['credits']}{Style.RESET_ALL} ({save_data['timestamp']})")
        print(f"  {len(existing_saves) + 1}. {Fore.CYAN}Create New Save{Style.RESET_ALL}")
        print(f"  {len(existing_saves) + 2}. {Fore.RED}Exit{Style.RESET_ALL}\n")
        
        while True:
            try:
                choice = int(input("Select an option: "))
                if 1 <= choice <= len(existing_saves):
                    return saves.load_game(existing_saves[choice - 1])
                elif choice == len(existing_saves) + 1:
                    return create_new_save()
                elif choice == len(existing_saves) + 2:
                    print(f"{Fore.RED}Thanks for playing!{Style.RESET_ALL}")
                    exit()
                else:
                    print(f"{Fore.RED}Invalid choice. Try again.{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED}Please enter a valid number.{Style.RESET_ALL}")
    else:
        print(f"{Fore.YELLOW}No saves found. Creating new save...{Style.RESET_ALL}\n")
        return create_new_save()

def create_new_save():
    """Create a new save file."""
    print(f"\n{Fore.CYAN}Enter a name for your save:{Style.RESET_ALL}")
    while True:
        save_name = input("> ").strip()
        if not save_name:
            print(f"{Fore.RED}Save name cannot be empty!{Style.RESET_ALL}")
            continue
        
        existing_saves = saves.get_save_files()
        if save_name in existing_saves:
            print(f"{Fore.YELLOW}Save '{save_name}' already exists. Overwrite? (y/n):{Style.RESET_ALL}")
            if input("> ").lower() != 'y':
                continue
        
        save_data = {
            'name': save_name,
            'credits': 1000,
            'timestamp': '',
            'history': []
        }
        saves.save_game(save_name, 1000)
        print(f"\n{Fore.GREEN}Save '{save_name}' created with 1000 starting credits!{Style.RESET_ALL}\n")
        return save_data

def save_game_prompt(save_data):
    """Prompt to save the current game state."""
    print(f"\n{Fore.CYAN}Saving game...{Style.RESET_ALL}")
    saves.save_game(save_data['name'], save_data['credits'], save_data.get('history', []))
    print(f"{Fore.GREEN}Game saved successfully!{Style.RESET_ALL}\n")



def main():
    """Main game loop."""
    current_save = select_or_create_save()
    
    while True:
        display_dashboard(current_save['credits'])
        
        try:
            choice = input("Select a game: ").strip()
        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}Interrupted. Save before exit? (y/n):{Style.RESET_ALL}")
            if input("> ").lower() == 'y':
                save_game_prompt(current_save)
            print(f"{Fore.RED}Thanks for playing!{Style.RESET_ALL}")
            break
        
        if choice == '1':
            result = blackjack.play_blackjack(current_save['credits'])
            current_save['credits'] = result
        elif choice == '2':
            result = slots.play_slots(current_save['credits'])
            current_save['credits'] = result
        elif choice == '3':
            result = keno.play_keno(current_save['credits'])
            current_save['credits'] = result
        elif choice == '4':
            result = rps.play_rps(current_save['credits'])
            current_save['credits'] = result
        elif choice == '5':
            result = mass_rps_betting.play_mass_rps(current_save['credits'])
            current_save['credits'] = result
        elif choice == '6':
            result = lottery.play_lottery(current_save['credits'])
            current_save['credits'] = result
        elif choice == '7':
            save_game_prompt(current_save)
        elif choice == '8':
            loaded = load_game_prompt()
            if loaded:
                current_save = loaded
        elif choice == '9':
            print(f"\n{Fore.YELLOW}Save before exit? (y/n):{Style.RESET_ALL}")
            if input("> ").lower() == 'y':
                save_game_prompt(current_save)
            print(f"{Fore.RED}Thanks for playing!{Style.RESET_ALL}")
            break
        else:
            print(f"{Fore.RED}Invalid choice. Please select 1-9.{Style.RESET_ALL}")

if __name__ == "__main__":
    main()