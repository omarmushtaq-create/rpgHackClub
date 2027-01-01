import gameData

from rich.panel import Panel


# Defines the shrine room
def shrineRoom() -> None:
    # Imports globals
    global playerHealth, playerDamage
    gameData.console.print(Panel(
        f"Health: [green]{gameData.playerHealth}/{gameData.playerMaxHealth}\n[white]You stumble upon a anchent shrine. It seems safe so you decide to do something\n[bold]What do you do?", border_style="#43d179"))
    # Gives input options
    gameData.console.rule("[white]1: [#6463c9]Rest [white]2:[#ba1632] Train")
    input = gameData.console.input()
    # If player rests heal %33 of max hp
    if input == '1':
        healthHealed = round(gameData.playerMaxHealth * 0.33)
        if healthHealed + gameData.playerHealth > gameData.playerMaxHealth:
            healthHealed = gameData.playerMaxHealth - gameData.playerHealth
        gameData.playerHealth += healthHealed
        gameData.console.print(Panel(
            f"You decide to rest and when you wake up you heal [green]{healthHealed} hp", border_style="green"))
    # If player trains then increse damage based on level
    else:
        gameData.playerDamage += round(gameData.level * 1.53)
        gameData.console.print(Panel(
            f"You decide to train and when you finish your damage increses to [red]{gameData.playerDamage}", border_style="green"))
