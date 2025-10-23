# Rock-Paper-Scissors GUI (Tkinter)

This is a simple Rock-Paper-Scissors desktop game built with Tkinter (standard library).

## What’s included

- `main.py`: Tkinter GUI with buttons for Rock/Paper/Scissors, result text, and a scoreboard
- Uses only the standard library (`tkinter`, `ttk`), no extra installs needed

## Run it (Windows PowerShell)

```powershell
# Optional: create a virtual environment (recommended)
python -m venv .venv
. .\\.venv\\Scripts\\Activate.ps1

# Run the app
python .\\main.py
```

If PowerShell execution policy blocks activation, you can run without a venv:

```powershell
python .\\main.py
```

## How it works

- Widgets: `Label`, `Button`, grouped in frames and arranged with the `grid` geometry manager
- Reactive state via `StringVar`/`IntVar` for choices and scores
- Game logic: mapping `BEATS = {Rock: Scissors, Paper: Rock, Scissors: Paper}`
- The GUI runs inside Tk’s main event loop (`root.mainloop()`)

## Make a Windows .exe (optional)

Use PyInstaller to bundle a single-file executable:

```powershell
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --name HelloTkinter .\\main.py
```

- The exe appears in `dist/HelloTkinter.exe`
- `--windowed` hides the console window
- For custom icon: add `--icon path\\to\\icon.ico`

## Alternatives to Tkinter

- PySimpleGUI: very easy API, wraps Tkinter/Qt. `pip install PySimpleGUI`
- Qt for Python (PySide6/PyQt): powerful, modern widgets; larger footprint
- Kivy: touch-friendly UIs, good for cross-platform/mobile

Choose Tkinter for built-in, small apps; choose Qt for complex UIs; choose Kivy for touch/cross-platform.
