from pathlib import Path
from datetime import datetime
import csv

from langchain_core.tools import tool
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings

from src.config import CHROMA_DIR, EMBEDDING_MODEL, GITHUB_TOKEN, OPENAI_BASE_URL


def get_vectorstore():
    embeddings = OpenAIEmbeddings(
        model=EMBEDDING_MODEL,
        api_key=GITHUB_TOKEN,
        base_url=OPENAI_BASE_URL
    )

    return Chroma(
        persist_directory=CHROMA_DIR,
        embedding_function=embeddings
    )


@tool
def buscar_documentacion(ticket: str) -> str:
    """Busca información relevante en manuales, procedimientos y tickets históricos."""
    vectorstore = get_vectorstore()
    docs = vectorstore.similarity_search(ticket, k=3)

    if not docs:
        return "No se encontró información relevante."

    resultado = []
    for i, doc in enumerate(docs, start=1):
        fuente = doc.metadata.get("source", "Fuente desconocida")
        resultado.append(f"[Fuente {i}: {fuente}]\n{doc.page_content}")

    return "\n\n".join(resultado)


@tool
def clasificar_prioridad(ticket: str) -> str:
    """Clasifica la prioridad del ticket según su contenido."""
    texto = ticket.lower()

    criticos = ["servidor", "caído", "caida", "sin servicio", "producción", "sla", "vpn corporativa"]
    medios = ["vpn", "correo", "outlook", "red", "wifi", "sistema"]
    bajos = ["impresora", "monitor", "mouse", "teclado"]

    if any(palabra in texto for palabra in criticos):
        return "Alta"
    elif any(palabra in texto for palabra in medios):
        return "Media"
    elif any(palabra in texto for palabra in bajos):
        return "Baja"
    else:
        return "Media"


@tool
def decidir_escalamiento(ticket: str) -> str:
    """Decide si el ticket debe escalarse a soporte nivel 2."""
    prioridad = clasificar_prioridad.invoke(ticket)
    texto = ticket.lower()

    condiciones_escalamiento = [
        "servidor",
        "caído",
        "caida",
        "producción",
        "sin servicio",
        "sla",
        "crítico",
        "critico"
    ]

    if prioridad == "Alta" or any(p in texto for p in condiciones_escalamiento):
        return "Escalar a soporte nivel 2"
    else:
        return "Resolver en mesa de ayuda nivel 1"


@tool
def generar_plan_accion(ticket: str) -> str:
    """Genera una planificación básica de atención para el ticket."""
    prioridad = clasificar_prioridad.invoke(ticket)
    escalamiento = decidir_escalamiento.invoke(ticket)

    return (
        f"Plan de atención:\n"
        f"1. Analizar el ticket recibido.\n"
        f"2. Clasificar prioridad: {prioridad}.\n"
        f"3. Buscar documentación y tickets históricos relacionados.\n"
        f"4. Proponer solución inicial.\n"
        f"5. Decisión de atención: {escalamiento}."
    )


@tool
def registrar_ticket(ticket: str) -> str:
    """Registra el ticket consultado en un archivo CSV como evidencia de escritura."""
    path = Path("data/tickets/tickets_generados.csv")
    path.parent.mkdir(parents=True, exist_ok=True)

    existe = path.exists()

    with path.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        if not existe:
            writer.writerow(["fecha", "ticket"])

        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), ticket])

    return f"Ticket registrado correctamente en {path}"