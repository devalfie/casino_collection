import random
import time
from colorama import Fore, Style, init
import animations
import triva_questions

init(autoreset=True)

questions = triva_questions.triva_questions

# The game selects a random trivia question.
# The player has to answer from a choice of 4 options.
# If they answer correctly, they 1.5x their bet, if they answer incorrectly, they lose their bet.
# They player can bet only 1000 units at the start.
# After answering correctly, they play can choose to answer another question to 1.5x their winnings, or to cash out.

# If the user incorrectly guesses the first question, they will loose their bet and the game will end.

# The max amount of questions the user can answer is 5, which would allow them to win 20,000 units (Bonus from answering the last question correctly) from a 1000 unit bet.

def print_question():
    """Prints a random trivia question and returns the correct answer and options"""
    random_index = random.randint(0, len(questions) - 1)
    question_data = questions[random_index]
    question_text = question_data[0]
    options = question_data[1]
    
    print(f"\n{Fore.CYAN}{Style.BRIGHT}Question: {question_text}{Style.RESET_ALL}\n")
    
    for i, option in enumerate(options, 1):
        # Removes the underscore and saves the correct answer index for later comparison
        display_text = option[1:] if option.startswith('_') else option
        is_correct = option.startswith('_')
        print(f"{Fore.YELLOW}{i}. {display_text}{Style.RESET_ALL}")
    
    # Get user's answer
    while True:
        try:
            user_answer = int(input(f"\n{Fore.CYAN}Select your answer (1-4): {Style.RESET_ALL}"))
            if 1 <= user_answer <= 4:
                correct_answer = None
                for i, option in enumerate(options, 1):
                    if option.startswith('_'):
                        correct_answer = i
                        break
                
                is_correct = user_answer == correct_answer
                return is_correct, correct_answer, user_answer
            else:
                print(f"{Fore.RED}Please enter a number between 1 and 4!{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}Please enter a valid number.{Style.RESET_ALL}")


def print_header(text):
    """Print formatted header."""
    print("\n" + "=" * 60)
    print(f"{Fore.CYAN}{Style.BRIGHT}{text.center(60)}{Style.RESET_ALL}")
    print("=" * 60 + "\n")


def play_trivia(credits, general_settings=None):
    """Play the Trivia game and return updated credits."""
    if general_settings is None:
        general_settings = {'enable_animations': True, 'animation_speed': 'normal'}
    
    print_header("🧠 TRIVIA CHALLENGE 🧠")
    
    print(f"{Fore.YELLOW}Welcome to Trivia Challenge!{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Answer trivia questions to multiply your winnings.{Style.RESET_ALL}")
    print(f"• Correct answer: {Fore.GREEN}1.5x{Style.RESET_ALL} your current winnings")
    print(f"• Wrong answer: {Fore.RED}Lose your bet{Style.RESET_ALL}")
    print(f"• Max questions: {Fore.YELLOW}5{Style.RESET_ALL}")
    print(f"• Starting bet: {Fore.YELLOW}1000 credits{Style.RESET_ALL}\n")
    
    # Fixed starting bet
    starting_bet = 1000
    
    if credits < starting_bet:
        print(f"{Fore.RED}You need at least {starting_bet} credits to play!{Style.RESET_ALL}")
        print(f"Your current credits: {credits}\n")
        return credits
    
    print(f"{Fore.GREEN}You have enough credits! Starting the game...{Style.RESET_ALL}\n")
    time.sleep(1)
    
    credits -= starting_bet
    current_winnings = starting_bet
    questions_answered = 0
    max_questions = 5
    
    while questions_answered < max_questions:
        question_number = questions_answered + 1
        print(f"{Fore.CYAN}Question {question_number}/{max_questions}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Current Winnings: {current_winnings} credits{Style.RESET_ALL}\n")
        
        is_correct, correct_answer, user_answer = print_question()
        
        if is_correct:
            current_winnings = int(current_winnings * 1.5)
            questions_answered += 1
            print(f"\n{Fore.GREEN}✓ Correct!{Style.RESET_ALL}")
            print(f"{Fore.GREEN}The answer was option {correct_answer}.{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Your winnings: {current_winnings} credits{Style.RESET_ALL}\n")
            
            if general_settings.get('enable_animations'):
                animations.animate_money_display(current_winnings, won=True)
            
            # Ask if player wants to continue
            if questions_answered < max_questions:
                print(f"{Fore.CYAN}You've answered {questions_answered} question(s).{Style.RESET_ALL}")
                print(f"{Fore.CYAN}Answer another question to multiply your winnings further!{Style.RESET_ALL}")
                choice = input(f"{Fore.YELLOW}Continue playing? (y/n): {Style.RESET_ALL}").lower()
                if choice != 'y':
                    print(f"{Fore.GREEN}You cash out with {current_winnings} credits!{Style.RESET_ALL}\n")
                    credits += current_winnings
                    break
            else:
                print(f"\n{Fore.GREEN}{Style.BRIGHT}🎉 You've answered all {max_questions} questions! 🎉{Style.RESET_ALL}")
                print(f"{Fore.YELLOW}Final winnings: {current_winnings} credits!{Style.RESET_ALL}\n")
                credits += current_winnings
                break
        else:
            print(f"\n{Fore.RED}✗ Incorrect!{Style.RESET_ALL}")
            print(f"{Fore.RED}The correct answer was option {correct_answer}.{Style.RESET_ALL}")
            print(f"{Fore.RED}You lost your {starting_bet} credit bet!{Style.RESET_ALL}\n")
            
            if general_settings.get('enable_animations'):
                animations.animate_chicken_crash()
            break
    
    print(f"{Fore.YELLOW}Final Credits: {credits}{Style.RESET_ALL}\n")
    return credits