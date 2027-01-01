import gameData
from rich.panel import Panel


def shopRoom() -> None:
    # add other potions later
    gameData.console.print(Panel(
        f"[yellow]Gold:{gameData.playerGold}\n[green]Health: {gameData.playerHealth}/{gameData.playerMaxHealth}\n[white]You stumble upon a shopkeeper selling potions. One seems to increse you max health for a price of [yellow]80 gold\n[bold white]What do you buy?", border_style="yellow"))
    while True:
        gameData.console.rule("1. Health potion      2. Nothing", style="yellow")
        input = gameData.console.input()

        match input:
            # if player buys potion
            case '1':
                if gameData.playerGold >= 80:         
                    gameData.playerMaxHealth += 10
                    gameData.playerGold -= 80
                    gameData.console.print(
                        Panel(f"You decide to buy the health potion and your max health increases to [green]{gameData.playerMaxHealth} [white]and you have [yellow]{gameData.playerGold} [white]left."))
                    break
                else:
                    gameData.console.print("You dont have enough gold")
            case '2':
                gameData.console.print(Panel("You decide to leave"))
                break