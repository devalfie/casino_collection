# 🎰 Casino Collection

A feature-rich Python casino game suite featuring multiple classic and original games with customizable settings, animations, and save/load functionality.

```bash
git clone https://github.com/devalfie/casino_collection.git
cd casino_collection
pip install -r requirements.txt
python main.py
```

Play money only: credits are stored in local save files and nothing is real gambling.

---

## 📋 Features

- **8 Different Games** - Variety of classic and original casino games
- **Profile-Based Saves** - Create and manage multiple game saves with custom settings
- **Customizable Settings** - Configure global and game-specific parameters
- **Animated Gameplay** - Smooth text-based animations with adjustable speed
- **Color Themes** - Multiple color schemes (Default, Dark, Light, Neon, Plain)
- **Difficulty Levels** - Easy, Normal, and Hard modes
- **Flexible Betting** - Customizable min/max bet limits per game
- **Game History** - Track all your games and statistics

---

## 🎮 Games Included

### 1. **Blackjack** 🂡
Classic card game where you try to beat the dealer by getting closer to 21 without going over.
- **Customizable Features:**
  - Dealer hits/stands on soft 17
  - Double after split allowed
  - Min/Max bet: $10 - $10,000

### 2. **Slots** 🎰
Spin the reels to match symbols and win big!
- **Customizable Features:**
  - Diamond multiplier value
  - Compound diamonds toggling
  - Min/Max bet: $1 - $500

### 3. **Keno** 🎲
Pick numbers and watch them get drawn - the more you match, the more you win.
- **Customizable Features:**
  - Pick count: 1-20 numbers
  - Draw count: 1-80 numbers
  - Number range: 1-80
  - Min/Max bet: $5 - $1,000

### 4. **Rock, Paper, Scissors** ✋
Play against the computer in this classic game of chance.
- **Customizable Features:**
  - Advanced moves (optional)
  - Advanced moves multiplier
  - Min/Max bet: $10 - $5,000

### 5. **Mass RPS Betting** 📊
Simulate multiple Rock, Paper, Scissors games at once and bet on your win rate.
- **Customizable Features:**
  - Games range: 100 - 10,000
  - Draw probability
  - Min/Max bet: $10 - $1,000

### 6. **Lottery** 🎫
Pick numbers and hope they match the drawn numbers for a big payout.
- **Customizable Features:**
  - Pick count: 1-49 numbers
  - Number range: 1-49
  - Diamond bonus settings
  - Min/Max bet: $5 - $5,000

### 7. **Chicken Game** 🐔
Unique original game! Cross a road while avoiding cars. Each step forward increases your winnings but also the risk.
- **Customizable Features:**
  - Road length: 10-50 tiles
  - Starting car chance
  - Car chance increase per step
  - Min/Max bet: $1 - $10,000

### 8. **Trivia** ❓
Bet on your own knowledge: answer general-knowledge questions to multiply your stake.

---

## 🚀 Installation & Setup

### Requirements
- Python 3.7+
- `colorama` library (for colored terminal output)

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Running the Game

```bash
python main.py
```

---

## 📖 How to Play

### Starting a Game

1. **Run the application** with `python main.py`
2. **Select or create a save file** - Choose an existing profile or create a new one
3. **Configure your settings** - Set up general preferences and game-specific parameters
4. **Choose a game** from the main menu (options 1-7)

### Main Menu Options

```
1-7. Play Games       → Select a game to play
8.   Saves Menu       → Save, Load, or Delete game saves
9.   Settings         → Adjust general and game-specific settings
0.   Quit             → Exit the application
```

### Saves Menu

```
1. Save Current Game  → Save progress to your current profile
2. Save As New File   → Create a new save with a different name
3. Load Game          → Switch to a different save file
4. Delete Save        → Permanently remove a save file
5. Back to Main Menu  → Return to main menu
```

---

## ⚙️ Settings & Customization

### General Settings

Configure these settings when creating or editing a profile:

- **Color Scheme**: Default, Dark, Light, Neon, or Plain
- **Animations**: Enable/Disable animated gameplay sequences
- **Animation Speed**: Fast, Normal, or Slow (if animations enabled)
- **Difficulty**: Easy, Normal, or Hard (affects game mechanics)

### Game-Specific Settings

Each game has customizable parameters including:
- Minimum and maximum bet amounts
- Game mechanics (dealer rules, number ranges, multipliers, etc.)

Access game settings through the Settings menu → Configure Game-Specific Settings.

---

## 📁 Project Structure

```
Casino Collection/
├── main.py                 # Main game loop and menu system
├── saves.py               # Save/load functionality and default settings
├── animations.py          # Text-based animation library
├── 
├── Games/
│   ├── blackjack.py       # Blackjack game implementation
│   ├── slots.py           # Slots machine game
│   ├── keno.py            # Keno lottery-style game
│   ├── rps.py             # Rock, Paper, Scissors
│   ├── mass_rps_betting.py # Mass RPS simulation
│   ├── lottery.py         # Lottery game
│   └── chicken_game.py    # Original chicken crossing game
│
├── casino_saves/          # Directory for game save files
│   └── *.json             # Individual save file profiles
│
└── README.md              # This file
```

---

## 💾 Save File Structure

Save files are stored as JSON in the `casino_saves/` directory. Each save contains:

```json
{
  "name": "My Game",
  "credits": 1500,
  "timestamp": "2026-04-08 14:30:45",
  "history": [],
  "general_settings": {
    "color_scheme": "default",
    "enable_animations": true,
    "animation_speed": "normal",
    "difficulty": "normal"
  },
  "game_settings": {
    "blackjack_minimum_bet": 10,
    "blackjack_maximum_bet": 10000,
    ...
  }
}
```

---

## 🎨 Color Schemes

### Available Themes

- **Default**: Cyan, Green, and Yellow (balanced, easy on the eyes)
- **Dark**: Dark blue and gray (low light friendly)
- **Light**: White text on dark background (terminal default)
- **Neon**: Bright magenta and cyan (vibrant, high contrast)
- **Plain**: No colors (accessibility)

---

## 🛠️ Default Game Settings

| Game | Min Bet | Max Bet | Key Feature |
|------|---------|---------|-------------|
| Blackjack | $10 | $10,000 | Soft 17 rule configurable |
| Slots | $1 | $500 | Diamond multiplier: 2x |
| Keno | $5 | $1,000 | Pick 10 of 80 numbers |
| RPS | $10 | $5,000 | Advanced moves optional |
| Mass RPS | $10 | $1,000 | 100-10,000 game simulation |
| Lottery | $5 | $5,000 | Pick 6 of 49 numbers |
| Chicken | $1 | $10,000 | 20-tile road |

---

## 🎯 Difficulty Levels

- **Easy**: Generally favors the player
- **Normal**: Balanced house/player odds (default)
- **Hard**: House has the advantage

---

## 🌟 Tips & Tricks

1. **Start Small** - Begin with low bets until you understand each game
2. **Customize Settings** - Adjust min/max bets and game rules to your preference
3. **Use Animations** - Animations make the games more engaging (but can be disabled)
4. **Multiple Profiles** - Create different save files for different play styles
5. **Check Help Text** - Each game provides instructions when started

---

## ⚡ Keyboard Controls

- **Enter** - Confirm selections or make game decisions
- **Numbers** - Select menu options
- **Y/N** - Answer yes/no questions
- **Ctrl+C** - Force quit (with save option)

---

## 🐛 Troubleshooting

### Game won't start
- Ensure Python 3.7+ is installed
- Verify `colorama` is installed: `pip install -r requirements.txt`
- Check that you're in the correct directory

### Colors look wrong
- Try changing the color scheme in Settings
- Some terminals have limited color support
- Try the "Plain" color scheme for maximum compatibility

### Save files not loading
- Check that files are in the `casino_saves/` directory
- Ensure you have write permissions in the directory
- Try deleting corrupted save files (backup first!)

---

## 📝 License

This project is for entertainment purposes only. No real money is involved.

---

## 🤝 Contributing

Found a bug or have suggestions? Feel free to improve the games!

Potential improvements:
- Additional games (Card games, Dice games, etc.)
- Sound effects implementation
- Statistics and leaderboards
- Network multiplayer support
- Mobile version

---

## 🎉 Enjoy the Games!

Start playing now with `python main.py` and try your luck at all seven games!
