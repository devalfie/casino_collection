"""
Text-based animations for casino games.
"""

import time
from colorama import Fore, Back, Style

def get_animation_delay(speed_setting):
    """Get animation delay based on speed setting."""
    speed_map = {
        'fast': 0.02,
        'normal': 0.05,
        'slow': 0.1
    }
    return speed_map.get(speed_setting, 0.05)

def animate_card_shuffle():
    """Animate card shuffling."""
    print(f"\n{Fore.YELLOW}Shuffling cards...{Style.RESET_ALL}")
    cards = ['♠', '♥', '♦', '♣']
    delay = get_animation_delay('normal')
    
    for i in range(15):
        card_animation = f"  [{cards[i % 4]}] " * 3
        print(f"\r{card_animation}", end='', flush=True)
        time.sleep(delay)
    
    print(f"\r{Fore.GREEN}✓ Deck ready!{Style.RESET_ALL}\n")

def animate_card_deal(direction='to_player'):
    """Animate dealing a card."""
    delay = get_animation_delay('normal')
    
    if direction == 'to_player':
        print(f"{Fore.GREEN}Dealing card to you...{Style.RESET_ALL}", end='', flush=True)
    else:
        print(f"{Fore.CYAN}Dealer draws...{Style.RESET_ALL}", end='', flush=True)
    
    cards = ['♠', '♥', '♦', '♣']
    for card in cards:
        print(f"\r  {card}   ", end='', flush=True)
        time.sleep(delay)
    
    print(f"\r✓ Card dealt!\n", end='', flush=True)

def animate_slot_spin(symbols, result):
    """Animate spinning slot machine reels."""
    delay = get_animation_delay('normal')
    
    print(f"\n{Fore.YELLOW}{Style.BRIGHT}Spinning reels...{Style.RESET_ALL}")
    
    # Create spinning animation with symbols
    for spin_frame in range(20):
        reels = [
            symbols[(spin_frame + i) % len(symbols)] 
            for i in range(3)
        ]
        print(f"\r  [{reels[0]}] [{reels[1]}] [{reels[2]}]  SPINNING", end='', flush=True)
        time.sleep(delay)
    
    # Show result
    print(f"\r  [{result[0]}] [{result[1]}] [{result[2]}]  {Fore.GREEN}✓ STOP!{Style.RESET_ALL}\n")

def animate_ball_draw(count=20):
    """Animate lottery/keno ball drawing."""
    print(f"\n{Fore.CYAN}Drawing balls...{Style.RESET_ALL}")
    delay = get_animation_delay('normal')
    
    balls = '◯ ◎ ◉'
    for i in range(count):
        ball_state = balls.split()[i % 3]
        progress = '█' * (i + 1) + '░' * (count - i - 1)
        print(f"\r  [{progress}] {ball_state}", end='', flush=True)
        time.sleep(delay)
    
    print(f"\r  {Fore.GREEN}[{'█' * count}] ✓ Complete!{Style.RESET_ALL}\n")

def animate_rps_throw(player_choice):
    """Animate RPS hand throw."""
    print(f"\n{Fore.YELLOW}Throwing...{Style.RESET_ALL}")
    delay = get_animation_delay('normal')
    
    gestures = ['✊ (Rock)', '✋ (Paper)', '✌️ (Scissors)']
    
    for gesture in gestures * 2:
        print(f"\r  {gesture}  ", end='', flush=True)
        time.sleep(delay)
    
    print(f"\r{Fore.GREEN}  {player_choice}  ✓{Style.RESET_ALL}\n")

def animate_mass_rps_simulation(num_games):
    """Animate mass RPS simulation progress."""
    print(f"\n{Fore.CYAN}Simulating {num_games} games...{Style.RESET_ALL}")
    delay = get_animation_delay('normal')
    
    for i in range(num_games):
        progress = i + 1
        progress_pct = (progress / num_games) * 100
        bar_length = 40
        filled_length = int(bar_length * progress / num_games)
        progress_bar = '█' * filled_length + '░' * (bar_length - filled_length)
        
        print(f"\r  [{progress_bar}] {progress_pct:.1f}% ({progress}/{num_games})", end='', flush=True)
        
        # Faster animation for simulation
        fast_delay = delay * 0.05
        time.sleep(fast_delay)
    
    print(f"\r{Fore.GREEN}  [{'█' * 40}] 100.0% (Complete!)  ✓{Style.RESET_ALL}\n")

def animate_money_display(amount, won=True):
    """Animate money win/loss display."""
    symbol = '+' if won else '-'
    color = Fore.GREEN if won else Fore.RED
    
    print(f"\n{color}{Style.BRIGHT}")
    for i in range(3):
        print(f"  {symbol} {amount} ")
        time.sleep(0.1)
    print(f"{Style.RESET_ALL}")

def animate_dealer_reveal(card):
    """Animate dealer revealing card."""
    print(f"{Fore.CYAN}Dealer reveals...{Style.RESET_ALL}", end='', flush=True)
    delay = get_animation_delay('normal')
    
    for _ in range(3):
        print(f"\r  ? ", end='', flush=True)
        time.sleep(delay)
        print(f"\r  {card} ", end='', flush=True)
        time.sleep(delay)
    
    print(f"\n")

def animate_loading_bar(label="Processing", duration=1.0):
    """Animate a simple loading bar."""
    print(f"\n{Fore.CYAN}{label}{Style.RESET_ALL}")
    delay = get_animation_delay('normal')
    start_time = time.time()
    
    while time.time() - start_time < duration:
        elapsed = time.time() - start_time
        progress = int((elapsed / duration) * 40)
        bar = '█' * progress + '░' * (40 - progress)
        pct = int((elapsed / duration) * 100)
        print(f"\r  [{bar}] {pct}%", end='', flush=True)
        time.sleep(delay)
    
    print(f"\r  [{'█' * 40}] 100%{Style.RESET_ALL}\n")

def animate_number_reveal(numbers):
    """Animate revealing drawn numbers."""
    print(f"\n{Fore.YELLOW}Drawing numbers...{Style.RESET_ALL}")
    delay = get_animation_delay('normal')
    
    revealed = []
    for num in numbers:
        revealed.append(num)
        display = ' '.join([f"{Fore.GREEN}{n}{Style.RESET_ALL}" for n in revealed])
        print(f"\r  Numbers: {display} ", end='', flush=True)
        time.sleep(delay)
    
    print(f"\n")

def animate_chicken_step(position, winnings, multiplier, car_chance):
    """Animate chicken game step."""
    delay = get_animation_delay('normal')
    
    # Animate player moving forward
    print(f"\r{Fore.GREEN}🚶 Walking forward... ", end='', flush=True)
    time.sleep(delay)
    
    # Show risk indicator
    risk_level = "LOW" if car_chance < 0.05 else "MEDIUM" if car_chance < 0.15 else "HIGH"
    risk_color = Fore.GREEN if risk_level == "LOW" else Fore.YELLOW if risk_level == "MEDIUM" else Fore.RED
    
    print(f"{risk_color}Risk: {risk_level}{Style.RESET_ALL}", end='', flush=True)
    time.sleep(delay)
    
    # Show multiplier increase
    print(f" {Fore.CYAN}Multiplier: {multiplier:.1f}x{Style.RESET_ALL}", end='', flush=True)
    time.sleep(delay)
    
    print(f" ✓{Style.RESET_ALL}\n")

def animate_chicken_crash():
    """Animate chicken game crash."""
    delay = get_animation_delay('normal')
    
    crash_frames = [
        "💥 CRASH! 💥",
        "🚗💥🚗",
        "💥 BOOM! 💥",
        "🚑 AMBULANCE! 🚑"
    ]
    
    for frame in crash_frames:
        print(f"\r{Fore.RED}{Style.BRIGHT}{frame}{Style.RESET_ALL}", end='', flush=True)
        time.sleep(delay * 2)
    
    print(f"\n")

def animate_chicken_win(winnings):
    """Animate chicken game win."""
    delay = get_animation_delay('normal')
    
    win_frames = [
        f"🎉 WINNER! 🎉",
        f"💰 +{winnings} credits! 💰",
        f"🏆 CHAMPION! 🏆"
    ]
    
    for frame in win_frames:
        print(f"\r{Fore.GREEN}{Style.BRIGHT}{frame}{Style.RESET_ALL}", end='', flush=True)
        time.sleep(delay * 2)
    
    print(f"\n")
