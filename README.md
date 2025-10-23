# Advanced Rock–Paper–Scissors–Lizard–Spock (Tkinter GUI)

A polished Tkinter desktop game featuring the extended ruleset (RPSLS), emoji-rich UI, responsive layout, and a detailed live scoreboard.

## ✨ Features

- Five choices with emojis: Rock 🪨, Paper 📄, Scissors ✂️, Lizard 🦎, Spock 🖖
- Shows both player and computer selections each round
- Clear round result messaging (Win/Lose/Draw)
- Detailed scoreboard: Player Wins, Computer Wins, Draws, Total Rounds
- Live win rate percentages for you and the computer
- Dynamic font scaling based on window size (resizes smoothly)
- Responsive layout using `grid` with sensible min window size
- Reset and Quit buttons
- Pure standard library: `tkinter` and `ttk` only (no extra installs on Windows Python)

## 🧩 Rules (who beats whom)

- Rock crushes Scissors and crushes Lizard
- Paper covers Rock and disproves Spock
- Scissors cut Paper and decapitates Lizard
- Lizard eats Paper and poisons Spock
- Spock vaporizes Rock and smashes Scissors

Internally this is represented via a mapping like:

```python
BEATS = {
    "Rock": ("Scissors", "Lizard"),
    "Paper": ("Rock", "Spock"),
    "Scissors": ("Paper", "Lizard"),
    "Lizard": ("Paper", "Spock"),
    "Spock": ("Rock", "Scissors"),
}
```

## 🚀 Run it (Windows PowerShell)

```powershell
# Optional: create and activate a virtual environment
python -m venv .venv
. .\.venv\Scripts\Activate.ps1

# Start the app
python .\main.py
```

If you prefer not to use a venv, you can run directly:

```powershell
python .\main.py
```

### Notes

- On Windows, the official Python installer bundles Tkinter, so no extra install is usually required.
- On Linux/macOS, ensure Tk is available (e.g., Debian/Ubuntu: `sudo apt install python3-tk`).


## 🖱️ How to play

1. Click one of the five buttons (Rock/Paper/Scissors/Lizard/Spock).
2. The computer auto-picks a random choice.
3. The result message updates, and the scoreboard increments the appropriate counter.
4. Win Rate updates live based on total rounds played.
5. Use “Reset” to clear scores and “Quit” to exit.

## 🧠 Implementation highlights

- Reactive state using `StringVar` and `IntVar` for choices, results, and scores
- Clean winner decision helper: `decide_winner(player, computer) -> 'Win'|'Lose'|'Draw'`
- Emoji mapping for a friendly UI
- Dynamic font scaling bound to the window resize event (`<Configure>`) so text remains legible at different sizes

## 📁 Project structure

```text
.
├─ main.py      # Tkinter app (UI, logic, scoreboard, dynamic scaling)
└─ README.md    # This file
```

## 📦 Make a Windows .exe (optional)

You can bundle the app into a single-file executable with PyInstaller:

```powershell
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --name RPSLS .\main.py
```

- The executable will be created in `dist/RPSLS.exe`.
- Add `--icon path\to\icon.ico` to customize the icon.

## 🙌 Credits

Built with Python’s standard `tkinter` and `ttk`.
