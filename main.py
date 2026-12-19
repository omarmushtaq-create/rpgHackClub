import sys
from time import sleep
from rich import print
from rich.console import Console
from rich.panel import Panel


def monsRoom(level):
    health = 0
    match level:
        case 1:
            health = 15
        case 2:
            health = 20
        case 3:
            health = 25
        case 4:
            health = 27
        case 5:
            health = 29
        case 6:
            health = 33
        case 7:
            health = 37
        case 8:
            health = 40
        case 9:
            health = 47
    console.print(Panel(f"You find a monster! \n Health {health}"))


if (__name__ == "__main__"):
    console = Console()
    console.print(Panel("Welcome to the great land of Camimaple, you are a explorer looking to get rich and have just stumbled apon a dungen. Rumers say at the end is a grand prize! Will you be brave enough to embark on this journy?"))
    console.rule("[bold red]Yes or No ")
    ans = console.input()
    if ans.lower() == "yes":
        console.print("Begin")
        monsRoom(1)

    elif ans.lower() == "no":
        console.print("You decide that the risk is to great and you leave")
        sys.exit()