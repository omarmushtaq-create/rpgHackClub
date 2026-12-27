# Main game file
import sys
from gameData import console
from rich.panel import Panel
from monsterRoom import monsRoom

if (__name__ == "__main__"):
    level = 1

    # Print welcome message
    console.print(Panel("Welcome to the great land of Camimaple, you are a explorer looking to get rich and have just stumbled apon a dungen. Rumers say at the end is a grand prize! Will you be brave enough to embark on this journy?"))
    # Ensures that answer is valid
    while True:
        console.rule("[bold red]Yes or No ")
        ans = console.input()
        if ans.lower() == "yes":
            for x in range(9):
                console.rule(f"Level {level}")
                monsRoom(level)
                level += 1
        elif ans.lower() == "no":
            console.print("You decide that the risk is to great and you leave")
            sys.exit()
        else:
            console.print("[bold red]Enter a valid option")
