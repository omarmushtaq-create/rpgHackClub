import gameData

from rich.panel import Panel


def shrineRoom() -> None:
    global playerHealth, playerDamage
    gameData.console.print(Panel(
        f"Health: [green]{gameData.playerHealth}\n[white]You stumble upon a anchent shrine. It seems safe so you decide to do something\n[bold]What do you do?", border_style="#43d179"))
    gameData.console.rule("[white]1: [#6463c9]Rest [white]2:[#ba1632] Train")
    input = gameData.console.input()
    if input == '1':
        healthHealed = round(gameData.playerHealth * 0.6)
        gameData.console.print(Panel(f"You decide to rest and when you wake up you heal [green]{healthHealed} hp", border_style="green"))
        gameData.playerHealth += healthHealed
    else:
        gameData.playerDamage += round(gameData.level * 1.53)
        gameData.console.print(Panel(
            f"You decide to train and when you finish your damage increses to [red]{gameData.playerDamage}", border_style="green"))

