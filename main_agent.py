from rich.console import Console
from rich.panel import Panel

from src.support_agent import SupportAgent


console = Console()


def main():
    console.print("[bold cyan]Agente Funcional ANDAV TI - EP2[/bold cyan]")
    console.print("Escribe un ticket o 'salir' para terminar.\n")

    agent = SupportAgent()

    while True:
        ticket = input("Ticket: ")

        if ticket.lower() in ["salir", "exit", "quit"]:
            console.print("[yellow]Finalizando agente...[/yellow]")
            break

        if not ticket.strip():
            console.print("[red]Debe ingresar un ticket válido[/red]")
            continue

        respuesta = agent.process_ticket(ticket)

        console.print(
            Panel(
                respuesta,
                title="Respuesta del Agente Funcional",
                border_style="green"
            )
        )


if __name__ == "__main__":
    main()