from rich import print
from rich.table import Table

print("[bold green]Hello![/bold green] This is [red]rich[/red] 🎨")

table = Table(title="My Expenses")
table.add_column("No.")
table.add_column("Amount", style="green")
table.add_column("Category", style="cyan")
table.add_column("Note")

table.add_row("1", "₹250.00", "food", "lunch")
table.add_row("2", "₹800.00", "travel", "cab")

print(table) 