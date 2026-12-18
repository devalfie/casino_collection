# Casino Collection

**Eight casino games for the terminal, written in Python: classics, a couple of originals, and a settings system that lets you change the rules of every game.**

```bash
git clone https://github.com/devalfie/casino_collection.git
cd casino_collection
python -m pip install -r requirements.txt
python main.py
```

*Play money only. Credits live in local save files and nothing involves real gambling.*

## Games

| Game | How it plays | You can change |
| --- | --- | --- |
| **Blackjack** | Beat the dealer to 21 without going bust | Dealer stands on soft 17, double after split, bet limits |
| **Slots** | Spin the reels and match symbols | Diamond multiplier, compounding diamonds, bet limits |
| **Keno** | Pick numbers and count how many are drawn | Picks (1–20), draws, number range, bet limits |
| **Rock, Paper, Scissors** | Classic RPS against the computer | Optional advanced moves and their multiplier |
| **Mass RPS Betting** | Simulate 100–10,000 RPS games and bet on your win rate | Number of games, draw probability |
| **Lottery** | Pick up to 49 numbers and match the draw | Picks, number range, diamond bonus |
| **Chicken** *(original)* | Cross a road one step at a time: every step raises the payout and the risk | Road length, starting car chance, risk growth per step |
| **Trivia** | Answer up to 5 general-knowledge questions to multiply your stake | Uses a 90-question bank |

## Features

- **Profiles and saves:** several save files, each with its own credits, settings and game history
- **Per-game settings:** bet limits and rule variations for every game, edited from an in-app menu
- **Themes:** Default, Dark, Light, Neon and Plain (no colour, for accessibility)
- **Text animations:** card dealing, reel spins and draws, with adjustable speed or turned off
- **Difficulty levels:** Easy, Normal and Hard

## Code structure

| File | Purpose |
| --- | --- |
| `main.py` | Menus, profile handling and game dispatch |
| `saves.py` | JSON save files and default settings |
| `animations.py` | Reusable terminal animations |
| `blackjack.py`, `slots.py`, `keno.py`, `rps.py`, `mass_rps_betting.py`, `lottery.py`, `chicken_game.py`, `triva.py` | One module per game, each returning the updated credit balance |
| `triva_questions.py` | Trivia question bank |

Requires Python 3.8+ and [colorama](https://pypi.org/project/colorama/) for coloured output on Windows, macOS and Linux.
