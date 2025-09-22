"""
Create a Rock Paper Scissors game where the player inputs their choice
and plays  against a computer that randomly selects its move, 
with the game showing who won each round.
Add a score counter that tracks player and computer wins, 
and allow the game to continue until the player types “quit”.
"""
import random
import sys
import time
import os
from pyfiglet import figlet_format
from playsound import playsound
from rich.console import Console
from rich.table import Table
from rich import box
from rich.panel import Panel
from rich.align import Align
from rich.text import Text
from rich.prompt import Prompt
from rich.theme import Theme
from rich.traceback import install
install()
console = Console()
custom_theme = Theme({
    "info": "dim cyan",
    "warning": "magenta",
    "danger": "bold red"
})
console = Console(theme=custom_theme)
os.system('cls' if os.name == 'nt' else 'clear')

def print_welcome_message():
    # Use pyfiglet for clearer ASCII art
    welcome_art = figlet_format("Rock Paper Scissors", font="slant")
    # Use a Panel for better formatting
    panel = Panel(
        welcome_art,
        title="Welcome!",
        subtitle="Rock Paper Scissors Game",
        style="bold green",
        border_style="bold blue"
    )
    console.print(panel)
    console.print(
        Align.center(
            Text("Instructions: Type 'rock', 'paper', or 'scissors' to play. Type 'quit' to exit.", style="info"),
            vertical="middle"
        )
    )
    playsound('src/audio/welcome_sound.mp3', block=False)

print_welcome_message()

choices = ['rock', 'paper', 'scissors']
player_score = 0
computer_score = 0

def get_computer_choice():
    return random.choice(choices)

def determine_winner(player, computer):
    if player == computer:
        return "It's a tie!"
    elif (player == 'rock' and computer == 'scissors') or \
         (player == 'paper' and computer == 'rock') or \
         (player == 'scissors' and computer == 'paper'):
        return "You win!"
    else:
        return "Computer wins!"

def print_scores():
    table = Table(title="Scores", box=box.ROUNDED, style="bold blue")
    table.add_column("Player", justify="center", style="bold green")
    table.add_column("Computer", justify="center", style="bold red")
    table.add_row(str(player_score), str(computer_score))
    console.print(table)

while True:
    player_input = str(Prompt.ask("[green]Enter your choice: (rock\[r], paper\[p], scissors\[s]) or 'quit' to exit[/green]")).lower()
    if player_input in ['r', 'rock']:
        player_choice = 'rock'
    elif player_input in ['p', 'paper']:
        player_choice = 'paper'
    elif player_input in ['s', 'scissors', 'scissor']:
        player_choice = 'scissors'
    else:
        player_choice = player_input
    if player_choice == 'quit':
        console.print("Thanks for playing! Goodbye!", style="bold magenta")
        playsound('src/audio/exit_sound.mp3', block=False)
        break
    if player_choice not in choices:
        console.print("Invalid choice. Please try again.", style="danger")
        continue
    computer_choice = get_computer_choice()
    console.print(f"Computer chose: {computer_choice}", style="bold yellow")
    result = determine_winner(player_choice, computer_choice)
    console.print(result, style="bold cyan")
    if result == "You win!":
        player_score += 1
        playsound('src/audio/win_sound.mp3', block=False)
    elif result == "Computer wins!":
        computer_score += 1
        playsound('src/audio/lose_sound.mp3', block=False)
    else:
        playsound('src/audio/tie_sound.mp3', block=False)
    print_scores()