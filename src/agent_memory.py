import json
from pathlib import Path


class AgentMemory:
    def __init__(self, memory_file: str = "memory/agent_memory.json"):
        self.memory_file = Path(memory_file)
        self.memory_file.parent.mkdir(parents=True, exist_ok=True)
        self.short_memory = []

        if not self.memory_file.exists():
            self.memory_file.write_text("[]", encoding="utf-8")

    def add_interaction(self, user_input: str, agent_response: str):
        interaction = {
            "usuario": user_input,
            "agente": agent_response
        }

        self.short_memory.append(interaction)

        data = self.get_long_memory()
        data.append(interaction)

        self.memory_file.write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )

    def get_short_context(self) -> str:
        if not self.short_memory:
            return "Sin conversación previa."

        ultimas = self.short_memory[-3:]
        return "\n".join(
            [f"Usuario: {i['usuario']}\nAgente: {i['agente']}" for i in ultimas]
        )

    def get_long_memory(self):
        try:
            return json.loads(self.memory_file.read_text(encoding="utf-8"))
        except Exception:
            return []