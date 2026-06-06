from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from src.config import GITHUB_TOKEN, OPENAI_BASE_URL, MODEL_NAME, validate_env
from src.agent_memory import AgentMemory
from src.tools import (
    buscar_documentacion,
    clasificar_prioridad,
    decidir_escalamiento,
    generar_plan_accion,
    registrar_ticket
)

load_dotenv()


class SupportAgent:
    def __init__(self):
        validate_env()

        self.llm = ChatOpenAI(
            api_key=GITHUB_TOKEN,
            base_url=OPENAI_BASE_URL,
            model=MODEL_NAME,
            temperature=0.2
        )

        self.memory = AgentMemory()

    def process_ticket(self, ticket: str) -> str:
        contexto_memoria = self.memory.get_short_context()

        prioridad = clasificar_prioridad.invoke(ticket)
        decision = decidir_escalamiento.invoke(ticket)
        plan = generar_plan_accion.invoke(ticket)
        documentacion = buscar_documentacion.invoke(ticket)
        registro = registrar_ticket.invoke(ticket)

        prompt = f"""
Eres un agente funcional de soporte TI de ANDAV TI.

Debes analizar el ticket usando herramientas de consulta, escritura y razonamiento.
Usa la información recuperada desde la base de conocimiento y considera la memoria de la conversación.

Memoria reciente:
{contexto_memoria}

Ticket recibido:
{ticket}

Prioridad calculada:
{prioridad}

Decisión de escalamiento:
{decision}

Plan de acción:
{plan}

Información recuperada:
{documentacion}

Registro:
{registro}

Responde con este formato:

1. Diagnóstico:
2. Prioridad:
3. Herramientas utilizadas:
4. Plan de acción:
5. Decisión del agente:
6. Respuesta sugerida para el agente de soporte:
7. Fuentes consultadas:
"""

        response = self.llm.invoke(prompt)
        respuesta = response.content

        self.memory.add_interaction(ticket, respuesta)

        return respuesta