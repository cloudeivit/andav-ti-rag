from rich.console import Console
from rich.panel import Panel

from src.rag_agent import answer_ticket

console = Console()


def main():
    console.print(Panel.fit("Agente RAG ANDAV TI - Mesa de ayuda", style="bold"))
    console.print("Escribe un ticket de soporte. Para salir, escribe: salir\n")

    while True:
        ticket = console.input("[bold cyan]Ticket:[/bold cyan] ").strip()
        if ticket.lower() in {"salir", "exit", "quit"}:
            console.print("Fin del programa.")
            break
        if not ticket:
            continue
        try:
            response = answer_ticket(ticket)
            console.print(Panel(response, title="Respuesta sugerida", border_style="green"))
        except Exception as e:
            console.print(Panel(str(e), title="Error", border_style="red"))


if __name__ == "__main__":
    main()
