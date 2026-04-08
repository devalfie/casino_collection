import json
import os
from datetime import datetime

SAVES_DIR = "casino_saves"

# Default settings that apply to all games
DEFAULT_GENERAL_SETTINGS = {
    'auto_save_interval': 5,
    'color_scheme': 'default',
    'enable_animations': True,
    'animation_speed': 'normal',  # fast, normal, slow
    'sound_effects': False,
    'difficulty': 'normal',  # easy, normal, hard
}

DEFAULT_GAME_SETTINGS = {
    'blackjack_dealer_stands_on_soft_17': True,
    'blackjack_allow_double_after_split': True,
    'blackjack_minimum_bet': 10,
    'blackjack_maximum_bet': 10000,
    'slots_minimum_bet': 1,
    'slots_maximum_bet': 500,
    'diamond_in_slots_multiplier': 2,
    'compound_diamonds_in_slots': True,
    'keno_minimum_bet': 5,
    'keno_maximum_bet': 1000,
    'keno_pick_count': 10,
    'keno_draw_count': 20,
    'keno_number_range': 80,
    'rps_minimum_bet': 10,
    'rps_maximum_bet': 5000,
    'rps_allow_advanced_moves': False,
    'rps_advanced_moves_multiplier': 1.5,
    'mass_rps_minimum_bet': 10,
    'mass_rps_maximum_bet': 1000,
    'mass_rps_min_games': 100,
    'mass_rps_max_games': 10000,
    'mass_rps_draw_count': 0.2,
    'lottery_minimum_bet': 5,
    'lottery_maximum_bet': 5000,
    'lottery_pick_count': 6,
    'lottery_number_range': 49,
    'lottery_diamond_extra_cash': True,
    'lottery_diamond_compound_multiplier': True,
    'chicken_minimum_bet': 1,
    'chicken_maximum_bet': 10000,
    'chicken_road_length': 20,
    'chicken_starting_car_chance': 0.01,
    'chicken_car_chance_increase': 0.01
}

DEFAULT_SAVE_SETTINGS = {
    'starting_credits': 1000,
    '1921_germany_mode': False,
    'enable_history': True,
}

def ensure_saves_directory():
    """Create saves directory if it doesn't exist."""
    if not os.path.exists(SAVES_DIR):
        os.makedirs(SAVES_DIR)

def get_save_files():
    """Return list of available save files."""
    ensure_saves_directory()
    saves = []
    for file in os.listdir(SAVES_DIR):
        if file.endswith('.json'):
            saves.append(file[:-5])  # Remove .json extension
    return sorted(saves)

def save_game(save_name, credits, game_history=None, general_settings=None, game_settings=None):
    """Save game state to file."""
    ensure_saves_directory()
    save_data = {
        'name': save_name,
        'credits': credits,
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'history': game_history or [],
        'general_settings': general_settings or DEFAULT_GENERAL_SETTINGS.copy(),
        'game_settings': game_settings or DEFAULT_GAME_SETTINGS.copy(),
    }
    save_path = os.path.join(SAVES_DIR, f"{save_name}.json")
    with open(save_path, 'w') as f:
        json.dump(save_data, f, indent=4)

def load_game(save_name):
    """Load game state from file."""
    ensure_saves_directory()
    save_path = os.path.join(SAVES_DIR, f"{save_name}.json")
    if os.path.exists(save_path):
        with open(save_path, 'r') as f:
            data = json.load(f)
            # Ensure all default settings are present
            if 'general_settings' not in data:
                data['general_settings'] = DEFAULT_GENERAL_SETTINGS.copy()
            if 'game_settings' not in data:
                data['game_settings'] = DEFAULT_GAME_SETTINGS.copy()
            return data
    return None

def delete_save(save_name):
    """Delete a save file."""
    save_path = os.path.join(SAVES_DIR, f"{save_name}.json")
    if os.path.exists(save_path):
        os.remove(save_path)
        return True
    return False
