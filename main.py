r"""
Rock-Paper-Scissors-Lizard-Spock GUI using Tkinter.

Features:
- Buttons for Rock, Paper, Scissors, Lizard, Spock
- Shows player choice, computer choice, and round result
- Enhanced scoreboard with round counter and charming UI
- Dynamic scaling based on window size
- Reset and Quit controls

Run (Windows PowerShell):
    python .\.\main.py
"""

import random
import tkinter as tk
from tkinter import ttk


CHOICES = ("Rock", "Paper", "Scissors", "Lizard", "Spock")
BEATS = {
    "Rock": ("Scissors", "Lizard"),
    "Paper": ("Rock", "Spock"),
    "Scissors": ("Paper", "Lizard"),
    "Lizard": ("Paper", "Spock"),
    "Spock": ("Rock", "Scissors")
}
EMOJI_MAP = {"Rock": "🪨", "Paper": "📄", "Scissors": "✂️", "Lizard": "🦎", "Spock": "🖖"}


def decide_winner(player: str, computer: str) -> str:
    """
    Decide the outcome of a Rock–Paper–Scissors–Lizard–Spock round.

    Parameters
    ----------
    player : str
        Player's choice. Must be one of CHOICES.
    computer : str
        Computer's choice. Must be one of CHOICES.

    Returns
    -------
    str
        One of "Win", "Lose", or "Draw" from the player's perspective.

    Examples
    --------
    >>> decide_winner("Rock", "Scissors")
    'Win'
    >>> decide_winner("Spock", "Rock")
    'Win'
    >>> decide_winner("Paper", "Paper")
    'Draw'
    """
    if player == computer:
        return "Draw"
    return "Win" if computer in BEATS[player] else "Lose"


def main() -> None:
    root = tk.Tk()
    root.title("Rock Paper Scissors Lizard Spock — Tkinter")
    root.geometry("600x450")
    root.minsize(500, 400)  # Set minimum window size
    
    # Font size variables that will update dynamically
    title_font_size = tk.IntVar(value=16)
    header_font_size = tk.IntVar(value=10)
    label_font_size = tk.IntVar(value=12)
    result_font_size = tk.IntVar(value=13)
    score_font_size = tk.IntVar(value=18)
    small_font_size = tk.IntVar(value=9)
    button_font_size = tk.IntVar(value=9)

    # Reactive state
    player_choice = tk.StringVar(value="–")
    computer_choice = tk.StringVar(value="–")
    result_var = tk.StringVar(value="Make your move!")

    player_score = tk.IntVar(value=0)
    computer_score = tk.IntVar(value=0)
    draw_score = tk.IntVar(value=0)
    round_counter = tk.IntVar(value=0)

    # Layout
    container = ttk.Frame(root, padding=16)
    container.grid(column=0, row=0, sticky="nsew")
    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)
    
    # Make container responsive
    for i in range(3):
        container.columnconfigure(i, weight=1)
    for i in range(6):
        container.rowconfigure(i, weight=1)

    # Title
    title = ttk.Label(container, text="🎮 Rock • Paper • Scissors • Lizard • Spock 🎮")
    title.grid(column=0, row=0, columnspan=3, pady=(0, 16), sticky="n")

    # Choices row (player vs computer)
    choices_frame = ttk.LabelFrame(container, text="⚔️ Current Round", padding=10)
    choices_frame.grid(column=0, row=1, columnspan=3, sticky="ew", pady=(0, 10))
    choices_frame.columnconfigure(1, weight=1)
    
    player_choice_label_text = ttk.Label(choices_frame, text="👤 Your choice:")
    player_choice_label_text.grid(column=0, row=0, sticky="w", padx=5)
    
    player_choice_label = ttk.Label(choices_frame, textvariable=player_choice, foreground="#2196F3")
    player_choice_label.grid(column=1, row=0, sticky="w", padx=5)

    computer_choice_label_text = ttk.Label(choices_frame, text="🤖 Computer:")
    computer_choice_label_text.grid(column=0, row=1, sticky="w", padx=5, pady=5)
    
    computer_choice_label = ttk.Label(choices_frame, textvariable=computer_choice, foreground="#F44336")
    computer_choice_label.grid(column=1, row=1, sticky="w", padx=5)

    # Result line
    result_label = ttk.Label(container, textvariable=result_var)
    result_label.grid(column=0, row=2, columnspan=3, pady=(8, 12), sticky="ew")

    # Enhanced Scoreboard
    scoreboard = ttk.LabelFrame(container, text="📊 Detailed Scoreboard", padding=12)
    scoreboard.grid(column=0, row=3, columnspan=3, sticky="ew", pady=(4, 12))
    
    # Configure columns for even distribution
    for i in range(4):
        scoreboard.columnconfigure(i, weight=1)
    
    # Headers with emojis
    player_wins_header = ttk.Label(scoreboard, text="🏆 Player Wins", foreground="#4CAF50")
    player_wins_header.grid(column=0, row=0, pady=2)
    
    computer_wins_header = ttk.Label(scoreboard, text="💻 Computer Wins", foreground="#FF5722")
    computer_wins_header.grid(column=1, row=0, pady=2)
    
    draws_header = ttk.Label(scoreboard, text="🤝 Draws", foreground="#FFC107")
    draws_header.grid(column=2, row=0, pady=2)
    
    rounds_header = ttk.Label(scoreboard, text="🎯 Total Rounds", foreground="#9C27B0")
    rounds_header.grid(column=3, row=0, pady=2)
    
    # Score displays with larger font
    player_score_label = ttk.Label(scoreboard, textvariable=player_score, foreground="#4CAF50")
    player_score_label.grid(column=0, row=1, pady=5)
    
    computer_score_label = ttk.Label(scoreboard, textvariable=computer_score, foreground="#FF5722")
    computer_score_label.grid(column=1, row=1, pady=5)
    
    draw_score_label = ttk.Label(scoreboard, textvariable=draw_score, foreground="#FFC107")
    draw_score_label.grid(column=2, row=1, pady=5)
    
    round_counter_label = ttk.Label(scoreboard, textvariable=round_counter, foreground="#9C27B0")
    round_counter_label.grid(column=3, row=1, pady=5)
    
    # Win percentage display
    win_pct_var = tk.StringVar(value="Win Rate: 0%")
    win_pct_label = ttk.Label(scoreboard, textvariable=win_pct_var, foreground="#666")
    win_pct_label.grid(column=0, row=2, columnspan=4, pady=(8, 0))

    # Actions
    def play(choice: str) -> None:
        comp = random.choice(CHOICES)
        player_choice.set(f"{EMOJI_MAP[choice]} {choice}")
        computer_choice.set(f"{EMOJI_MAP[comp]} {comp}")
        outcome = decide_winner(choice, comp)
        round_counter.set(round_counter.get() + 1)
        
        if outcome == "Win":
            result_var.set("🎉 You win this round!")
            player_score.set(player_score.get() + 1)
        elif outcome == "Lose":
            result_var.set("😔 Computer wins this round!")
            computer_score.set(computer_score.get() + 1)
        else:
            result_var.set("🤷 It's a draw.")
            draw_score.set(draw_score.get() + 1)
        
        # Update win percentage
        total = round_counter.get()
        if total > 0:
            win_pct = (player_score.get() / total) * 100
            win_pct_var.set(f"Win Rate: {win_pct:.1f}% | Computer: {(computer_score.get() / total) * 100:.1f}%")

    def reset() -> None:
        player_choice.set("–")
        computer_choice.set("–")
        result_var.set("Make your move!")
        player_score.set(0)
        computer_score.set(0)
        draw_score.set(0)
        round_counter.set(0)
        win_pct_var.set("Win Rate: 0%")

    def quit_app() -> None:
        root.destroy()

    # Buttons: Rock, Paper, Scissors, Lizard, Spock
    buttons = ttk.Frame(container)
    buttons.grid(column=0, row=4, columnspan=3, sticky="ew")
    for i in range(7):
        buttons.columnconfigure(i, weight=1)

    rock_btn = ttk.Button(buttons, text="🪨 Rock", command=lambda: play("Rock"))
    rock_btn.grid(column=0, row=0, padx=3, pady=6, sticky="ew")
    
    paper_btn = ttk.Button(buttons, text="📄 Paper", command=lambda: play("Paper"))
    paper_btn.grid(column=1, row=0, padx=3, pady=6, sticky="ew")
    
    scissors_btn = ttk.Button(buttons, text="✂️ Scissors", command=lambda: play("Scissors"))
    scissors_btn.grid(column=2, row=0, padx=3, pady=6, sticky="ew")
    
    lizard_btn = ttk.Button(buttons, text="🦎 Lizard", command=lambda: play("Lizard"))
    lizard_btn.grid(column=3, row=0, padx=3, pady=6, sticky="ew")
    
    spock_btn = ttk.Button(buttons, text="🖖 Spock", command=lambda: play("Spock"))
    spock_btn.grid(column=4, row=0, padx=3, pady=6, sticky="ew")
    
    reset_btn = ttk.Button(buttons, text="🔄 Reset", command=reset)
    reset_btn.grid(column=5, row=0, padx=3, pady=6, sticky="ew")
    
    quit_btn = ttk.Button(buttons, text="❌ Quit", command=quit_app)
    quit_btn.grid(column=6, row=0, padx=3, pady=6, sticky="ew")
    
    # Store all widgets that need font updates
    font_widgets = {
        'title': (title, title_font_size, 'bold'),
        'player_choice_text': (player_choice_label_text, header_font_size, 'normal'),
        'player_choice': (player_choice_label, label_font_size, 'bold'),
        'computer_choice_text': (computer_choice_label_text, header_font_size, 'normal'),
        'computer_choice': (computer_choice_label, label_font_size, 'bold'),
        'result': (result_label, result_font_size, 'bold'),
        'player_wins_header': (player_wins_header, small_font_size, 'bold'),
        'computer_wins_header': (computer_wins_header, small_font_size, 'bold'),
        'draws_header': (draws_header, small_font_size, 'bold'),
        'rounds_header': (rounds_header, small_font_size, 'bold'),
        'player_score': (player_score_label, score_font_size, 'bold'),
        'computer_score': (computer_score_label, score_font_size, 'bold'),
        'draw_score': (draw_score_label, score_font_size, 'bold'),
        'round_counter': (round_counter_label, score_font_size, 'bold'),
        'win_pct': (win_pct_label, small_font_size, 'normal'),
    }
    
    button_widgets = [rock_btn, paper_btn, scissors_btn, lizard_btn, spock_btn, reset_btn, quit_btn]
    
    def update_fonts(event=None):
        """Update font sizes based on window dimensions."""
        width = root.winfo_width()
        height = root.winfo_height()
        
        # Calculate scaling factor based on window size (base: 600x450)
        width_scale = width / 600
        height_scale = height / 450
        scale = min(width_scale, height_scale)
        
        # Update font size variables
        title_font_size.set(max(12, int(16 * scale)))
        header_font_size.set(max(8, int(10 * scale)))
        label_font_size.set(max(9, int(12 * scale)))
        result_font_size.set(max(10, int(13 * scale)))
        score_font_size.set(max(14, int(18 * scale)))
        small_font_size.set(max(7, int(9 * scale)))
        button_font_size.set(max(7, int(9 * scale)))
        
        # Apply fonts to widgets
        for widget, font_var, weight in font_widgets.values():
            widget.configure(font=("Segoe UI", font_var.get(), weight))
        
        # Apply fonts to buttons
        for btn in button_widgets:
            btn.configure(style='Dynamic.TButton')
        
        # Update button style
        style = ttk.Style()
        style.configure('Dynamic.TButton', font=("Segoe UI", button_font_size.get()))
    
    # Bind resize event
    root.bind('<Configure>', update_fonts)
    
    # Initial font setup
    root.after(100, update_fonts)

    root.mainloop()


if __name__ == "__main__":
    main()
