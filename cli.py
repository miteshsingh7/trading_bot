import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from bot.logging_config import setup_logging
from bot.client import get_client
from bot.validators import validate_order_params
from bot.orders import place_market_order, place_limit_order

app = typer.Typer(help="Trading bot for Binance Futures Testnet")
console = Console()


@app.command()
def order(
    symbol: str = typer.Option(..., "--symbol", "-s", help="Trading pair (e.g. BTCUSDT)"),
    side: str = typer.Option(..., "--side", help="BUY or SELL"),
    order_type: str = typer.Option(..., "--order-type", "-t", help="MARKET or LIMIT"),
    quantity: float = typer.Option(..., "--quantity", "-q", help="Order quantity"),
    price: float = typer.Option(None, "--price", "-p", help="Limit price (required for LIMIT orders)"),
):
    """Place an order on Binance Futures Testnet."""
    setup_logging()

    symbol = symbol.upper()
    side = side.upper()
    order_type = order_type.upper()

    # validate
    errors = validate_order_params(symbol, side, order_type, quantity, price)
    if errors:
        for err in errors:
            console.print(f"[red]✗[/red] {err}")
        raise typer.Exit(code=1)

    # print what we're about to do
    console.print(Panel(
        f"[bold]{order_type}[/bold] [cyan]{side}[/cyan] {quantity} [yellow]{symbol}[/yellow]"
        + (f" @ [green]{price}[/green]" if price else ""),
        title="Order Request",
        border_style="blue",
    ))

    # connect and place
    try:
        client = get_client()

        if order_type == "MARKET":
            response = place_market_order(client, symbol, side, quantity)
        else:
            response = place_limit_order(client, symbol, side, quantity, price)

    except ValueError as e:
        console.print(f"[red]Config error:[/red] {e}")
        raise typer.Exit(code=1)
    except Exception as e:
        console.print(f"[red]Order failed:[/red] {e}")
        raise typer.Exit(code=1)

    # show results
    table = Table(title="Order Response", border_style="green")
    table.add_column("Field", style="bold")
    table.add_column("Value")

    table.add_row("Order ID", str(response.get("orderId", "—")))
    table.add_row("Status", str(response.get("status", "—")))
    table.add_row("Symbol", str(response.get("symbol", "—")))
    table.add_row("Side", str(response.get("side", "—")))
    table.add_row("Type", str(response.get("type", "—")))
    table.add_row("Quantity", str(response.get("origQty", "—")))
    table.add_row("Executed Qty", str(response.get("executedQty", "—")))
    table.add_row("Avg Price", str(response.get("avgPrice", "—")))

    console.print(table)
    console.print("[bold green]✓ Order placed successfully![/bold green]")


if __name__ == "__main__":
    app()
