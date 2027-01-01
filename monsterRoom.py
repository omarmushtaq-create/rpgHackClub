# Creates a monster room
from rich.panel import Panel
from random import randint
from pyprobs import Probability as pr
from sys import exit
import gameData


def playerDeath() -> None:
    gameData.console.print(Panel("You died!", border_style="black"))
    exit(0)


def calculateMonsHealth(level: int) -> int:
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
    return monsHealth


def calculateMonsDamage(level: int) -> tuple:
    # Calcualtes Damage Level (0 is low, 1 is normal and 3 is high) low is ~%33, normal %50 is  and high is ~%20

    match randint(1, 6):
        # If damage is low, check level and deal set amount of damage
        case 1 | 2:
            typeOfAttack = "weak"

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
            typeOfAttack = "normal"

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
        # if damage is heavy, check level and deal set amount of damage
        case 6:
            typeOfAttack = "heavy"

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
    return monsDamage, typeOfAttack


def monsRoom(level: int) -> None:
    # Sets globals
    global playerDamage, playerHealth, playerGold
    # Is the player Invinceable
    isInvinceable = False

    # Is the player defending
    isDefending = False

    # Amount of run attempts
    runAttempts = 1

    # Calculates monster damage and health
    monsHealth = calculateMonsHealth(level)

    # Calculate run chance mult based on level
    runChancemult = (0.009 / (level/10)) + 1

    gameData.console.print(
        Panel(f"Health: [green]{abs(gameData.playerHealth)}/{gameData.playerMaxHealth}\n[white]You find a [red]monster!\n[white]Monster Health [bold blue]{monsHealth} \n[white]What will you do?", border_style="red"))

    # Checks if monster is dead, if not run a turn
    while monsHealth >= 0:
        # Checks if player has died
        if gameData.playerHealth <= 0:
            playerDeath()
        monsDamage, attackType = calculateMonsDamage(level)

        # Gets player input
        gameData.console.rule(
            f"[bold red] 1. Attack (You will deal {gameData.playerDamage} damage)[white], [bold blue] 2. Defend(You will take no damage this turn and half damage next turn) [white]or [bold green]3. Run ")
        choice = gameData.console.input()

        # Calculates chocies
        match choice:
            # If player attacks remove health based of player damage
            case "1":

                # Checks if defending or not
                if isDefending:
                    isDefending = False
                    gameData.playerHealth -= round(monsDamage / 2)
                    gameData.console.print(
                        f"The monster did a {"[italic black bold]" if attackType == "weak" else "[white bold]" if attackType == "normal" else "[u red bold]"}{attackType} attack [#3a1791]... but you took half damage!")
                else:
                    # Player takes damage from monster
                    gameData.playerHealth -= monsDamage

                    gameData.console.print(
                        f"The monster did a {"[italic black bold]" if attackType == "weak" else "[white bold]" if attackType == "normal" else "[u red bold]"}{attackType} attack")
                # Monster takes damage from the player
                monsHealth -= gameData.playerDamage
                if monsHealth == 0:
                    break
                gameData.console.print(Panel(
                    f"Health: [bold green]{abs(gameData.playerHealth)}/{gameData.playerMaxHealth} \n[white]You deal [bold red]{gameData.playerDamage} damage [white]and the monster now has [bold blue]{abs(monsHealth)} health", border_style="red"))

            # If the player defends take no damage this turn and half the next
            case "2":
                isDefending = True
                isInvinceable = True
                gameData.console.print(
                    Panel(f"You [bold blue]DEFEND", border_style="blue"))

                # Prints based on if Invinceable or defending

                if isInvinceable:
                    isInvinceable = False
                    gameData.console.print(
                        f"The monster did a {"[italic black bold]" if attackType == "weak" else "[white bold]" if attackType == "normal" else "[u red bold]"} {attackType} attack [#6642f5]... but you took no damage!")
                else:
                    isDefending = False
                    gameData.playerHealth -= round(monsDamage / 2)
                    gameData.console.print(
                        f"The monster did a {"[italic black bold]" if attackType == "weak" else "[white bold]" if attackType == "normal" else "[u red bold]"} {attackType} [not u]attack [#3a1791 not u]... but you took half damage!")

                gameData.console.print(Panel(
                    f"Health: [bold green]{abs(gameData.playerHealth)}/{gameData.playerMaxHealth}", border_style="red"))
            # If the player runs
            case "3":

                # Calaulate run chance based on run attempts and players base run chance
                if pr.prob(gameData.baseRunChance + (runAttempts * runChancemult)):
                    gameData.console.print(
                        Panel("You attempt to [bold green]RUN [not bold white]... And you [u bold yellow]succeed"))
                    return
                else:
                    gameData.console.print(Panel(
                        "You attempt to [bold green]RUN [not bold white]... but you [italic bright_black]fail"))
                    runAttempts += 1
    goldEarned = randint(10, 30) + level * 3
    gameData.playerGold += goldEarned
    gameData.console.print(Panel(
        f"You have defeated the monster! You now have [bold green]{gameData.playerHealth}/{gameData.playerMaxHealth} health left [white not bold]and have earned [yellow bold]{goldEarned} gold", border_style="#34cfb7"))
