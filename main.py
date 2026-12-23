import sys
from rich.console import Console
from rich.panel import Panel
from random import randint

# Set global vars
playerDamage = 5
playerHealth = 50


def monsRoom(level):
    global playerDamage, playerHealth
    # Gets mons health from level
    monsHealth = {
        1: randint(14, 17),
        2: randint(18, 22),
        3: randint(19, 27),
        4: randint(25, 29),
        5: randint(27, 31),
        6: randint(31, 35),
        7: randint(35, 39),
        8: randint(40, 45),
        9: randint(47, 52)
    }
    monsHealth = monsHealth[level]

    console.print(
        Panel(f"[white ]You find a [red]monster!\n[white]Monster Health [bold blue]{monsHealth} \n[white]What will you do?", border_style="red"))
    # Checks if monster is dead, if not run a turn
    while monsHealth >= 0:
        console.rule(
            f"[bold red] 1. Attack (You will deal {playerDamage} damage)[white], [bold blue] 2. Defend(You will take half damage this turn and next turn) [white]or [bold green]3. Run ")
        choice = console.input()

        # Calculates chocies
        match choice:
            # If player attacks remove health based of player damege
            case "1":
                monsHealth = monsHealth - playerDamage

            # Calcualtes Damage Level (0 is low, 1 is normal and 3 is high) low is ~%33, normal %50 is  and high is ~%20

                match randint(1, 6):
                    # If damage is low, check level and deal set amount of damage
                    case 1 | 2:
                        console.print(
                            "The monster did a [italic blue bold]weak attack")
                        monsDamage = {
                            1: randint(2, 4),
                            2: randint(3, 5),
                            3: randint(4, 7),
                            4: randint(5, 7),
                            5: randint(6, 8),
                            6: randint(7, 10),
                            7: randint(8, 12),
                            8: randint(9, 13),
                            9: randint(15, 17),
                        }
                        monsDamage = monsDamage[level]
                    # if damage is normal, check level and deal set amount of damage
                    case 3 | 4 | 5:
                        console.print(
                            "The monster did a [white bold]normal attack")
                        monsDamage = {
                            1: randint(5, 8),
                            2: randint(5, 9),
                            3: randint(8, 10),
                            4: randint(9, 12),
                            5: randint(10, 12),
                            6: randint(11, 14),
                            7: randint(12, 16),
                            8: randint(14, 18),
                            9: randint(17, 20),
                        }
                        monsDamage = monsDamage[level]
                    case 6:
                        console.print(
                            "The monster did a [u red bold]heavy attack")
                        monsDamage = {
                            1: randint(12, 15),
                            2: randint(13, 16),
                            3: randint(14, 17),
                            4: randint(15, 19),
                            5: randint(12, 14),
                            6: randint(16, 20),
                            7: randint(18, 22),
                            8: randint(25, 30),
                            9: randint(27, 32),
                        }
                        monsDamage = monsDamage[level]
                playerHealth -= int(monsDamage)
                console.print(Panel(
                    f"Health: [bold green]{playerHealth} \n[white]You deal [bold red]{playerDamage} and the monster now has [bold blue]{abs(monsHealth)} health", border_style="yellow"))

    console.print(Panel(
        f"You have defeated the monster! You now have [bold green]{playerHealth} health left", border_style="#34cfb7"))


if (__name__ == "__main__"):
    # Initalize console
    console = Console()
    # Print welcome message
    console.print(Panel("Welcome to the great land of Camimaple, you are a explorer looking to get rich and have just stumbled apon a dungen. Rumers say at the end is a grand prize! Will you be brave enough to embark on this journy?"))
    # Ensures that answer is valid
    while True:
        console.rule("[bold red]Yes or No ")
        ans = console.input()
        if ans.lower() == "yes":
            monsRoom(1)

        elif ans.lower() == "no":
            console.print("You decide that the risk is to great and you leave")
            sys.exit()
        else:
            console.print("[bold red]Enter a valid option")
