# Slot Machine

A graphical slot machine game built with Python and Pygame, featuring custom symbols, an animated mascot, and different winning animations.

## Preview

![Slot Machine](images/slot_machine.png)

## Features

- **Slot machine gameplay:** Spin the reels and try to match symbols to win.
- **Custom symbols:** Includes cherries, lemons, grapes, diamonds, coins, lucky symbols, sevens, and bells.
- **Animated mascot:** A character with different animations and expressions depending on the game state.
- **Winning animations:** Special animations for wins, big wins, and jackpots.
- **Visual feedback:** The mascot reacts to the outcome of each spin.
- **Custom graphics:** Uses individually designed images for the mascot and slot symbols.

## Requirements

- Python 3.10+
- Pygame

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/pintomia06/pygame-slot-machine.git
   ```

2. Navigate to the project folder:

   ```bash
   cd pygame-slot-machine
   ```

3. Install Pygame:

   ```bash
   pip install pygame
   ```

## How to Play

1. Run the game:

   ```bash
   python slot_machine.py
   ```

2. Follow the on-screen instructions to play.
3. Spin the reels and try to match symbols.
4. Watch the mascot react to the results!

## Project Structure

```text
pygame-slot-machine/
├── slot_machine.py
├── README.md
├── .gitignore
├── images/
│   └── slot_machine.png
├── mascot/
│   ├── idle1.png
│   ├── idle2.png
│   ├── spin1.png
│   ├── spin2.png
│   ├── win.png
│   ├── big.png
│   └── jackpot.png
└── slot_symbols/
    ├── cherry.png
    ├── lucky.png
    ├── lemon.png
    ├── grape.png
    ├── diamond.png
    ├── coin.png
    ├── 7.png
    └── bell.png
```

## Customization

The game includes several customizable elements:

- Mascot sprites and animations
- Slot machine symbols
- Image dimensions
- Game interface and visual elements
- Animation states and timing

## Technologies

- Python
- Pygame
