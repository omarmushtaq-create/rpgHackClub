# Main game file
import sys
from rich.panel import Panel
from monsterRoom import monsRoom
from random import choices
from shrineRoom import shrineRoom
from shopRoom import shopRoom
import gameData


def main() -> None:
    # Main function

    # Defines room map
    roomMap = {
        1: "[red]Monster",
        2: "[blue]Shrine",
        3: "[yellow]Shop"
    }

    for x in range(9):
        # Generates 2 random rooms
        room1, room2 = choices([1,2,3], [1.5,1,1], k=2)        

        gameData.console.print(Panel(
            f"[bold white]Level {gameData.level}\n[not bold]In front of you are two rooms, one seems to be a {roomMap[room1]} [white not bold]room and the other seems to be a {roomMap[room2]} [white]room\n[bold]Which room do you enter"))
        gameData.console.rule(
            f"[bold white]1. [not bold]{roomMap[room1]} [white]room or the [bold white]2. {roomMap[room2]} [white not bold]room")
        roomAns = gameData.console.input()

        # There has to be a better way to do this
        if roomAns == '1':
            if room1 == 1:
                monsRoom(gameData.level)
            elif room1 == 2:
                shrineRoom()
            else:
                shopRoom()
        else:
            if room2 == 1:
                monsRoom(gameData.level)
            elif room2 == 2:
                shrineRoom()
            else:
                shopRoom()
        gameData.level += 1


if (__name__ == "__main__"):

    # Print welcome message
    gameData.console.print(Panel("Welcome to the great land of Camimaple, you are a explorer looking to get rich and have just stumbled apon a dungen. Rumors say at the end is a grand prize! Will you be brave enough to embark on this journy?"))
    # Ensures that answer is valid
    while True:
        gameData.console.rule("[bold red]Yes or No ")
        ans = gameData.console.input()
        if ans.lower() == "yes":
            break
        elif ans.lower() == "no":
            gameData.console.print("You decide that the risk is to great and you leave")
            sys.exit()
        else:
            gameData.console.print("[bold red]Enter a valid option")
    main()
