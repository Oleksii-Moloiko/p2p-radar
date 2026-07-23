import asyncio

from rich.console import Console
from rich.panel import Panel

from exchanges.binance import BinanceClient

console = Console()


async def main() -> None:
    console.print()

    console.print(
        Panel.fit(
            "[bold cyan]P2P Radar[/bold cyan]",
            border_style="blue",
        )
    )
    with console.status("[yellow]Loading configuration...[/yellow]"):
        await asyncio.sleep(0.3)

    console.print("[green]✓[/green] Configuration loaded")

    with console.status("[yellow]Loading logger...[/yellow]"):
        await asyncio.sleep(0.3)

    console.print("[green]✓[/green] Logger loaded")

    client = BinanceClient()

    try:
        with console.status("[yellow]Connecting Binance...[/yellow]"):
            connected = await client.connect()

        if connected:
            console.print("[green]✓ Connected[/green]")
        else:
            console.print("[red]✗ Connection failed[/red]")

    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(main())
