# ANDAV TI - Agente Inteligente de Soporte Técnico
## Descripción
Este proyecto implementa un agente inteligente para la empresa ANDAV TI utilizando técnicas de Inteligencia Artificial Generativa, Retrieval-Augmented Generation (RAG), memoria conversacional y herramientas de apoyo a la toma de decisiones.

El agente es capaz de analizar tickets de soporte, recuperar información desde una base de conocimiento interna, consultar tickets históricos, clasificar prioridades, generar planes de acción y determinar si un incidente debe ser escalado a soporte nivel 2.

## Objetivo

Apoyar la gestión de incidentes de soporte TI mediante un agente inteligente que entregue respuestas contextualizadas y recomendaciones basadas en documentación interna y experiencias previas registradas en tickets históricos.

## Tecnologías Utilizadas
- Python 3.11
- LangChain
- ChromaDB
- OpenAI / GitHub Models
- Embeddings
- Retrieval-Augmented Generation (RAG)
- VS Code

## Arquitectura de la Solución
Flujo general:

```text
Usuario
↓
Agente Inteligente
↓
Herramientas del Agente
├─ Buscar documentación
├─ Consultar tickets históricos
├─ Clasificar prioridad
├─ Decidir escalamiento
└─ Generar plan de acción
↓
ChromaDB
↓
GPT-4o
↓
Respuesta sugerida
```


## Herramientas Implementadas

### buscar_documentacion()
Busca información relevante dentro de la base de conocimiento y tickets históricos.

### clasificar_prioridad()
Clasifica el incidente como:
- Baja
- Media
- Alta

### decidir_escalamiento()
Determina si el caso puede resolverse en mesa de ayuda o debe ser derivado a soporte nivel 2.

### generar_plan_accion()
Genera una secuencia de actividades recomendadas para la resolución del incidente.

### registrar_ticket()
Registra la consulta realizada para mantener trazabilidad.

## Memoria del Agente

El agente incorpora memoria de corto plazo mediante almacenamiento de conversaciones recientes.

Esto permite:
- Mantener contexto entre consultas.
- Relacionar incidentes similares.
- Entregar respuestas más coherentes.

Ejemplo:

Consulta 1:
- VPN no conecta

![alt text](image-2.png)


Consulta 2:

- También Outlook dejó de sincronizar correos (El agente reconoce ambos problemas como parte del mismo contexto.)

![alt text](image-3.png)

El agente reconoce ambos problemas como parte del mismo contexto.

## Recuperación Semántica (RAG)

La información utilizada por el agente proviene de:

- Manuales técnicos.
- Procedimientos internos.
- Tickets históricos.

Estos documentos son procesados mediante embeddings y almacenados en ChromaDB para permitir búsquedas semánticas.

## Instalación

1. Crear entorno virtual:
python -m venv .venv

2. Activar entorno:
.venv\Scripts\activate

3. Instalar dependencias:
pip install -r requirements.txt

## Construcción de la Base Vectorial

python -m src.build_vectorstore

## Ejecución del Agente

python main_agent.py

## Casos de Prueba
### Caso 1

- Ticket:
VPN no conecta
- Resultado:
Prioridad Media.

![alt text](image-2.png)

### Caso 2

- Ticket:
Servidor principal caído, usuarios sin acceso al sistema.
- Resultado:
Prioridad Alta y escalamiento a soporte nivel 2.

![alt text](image-4.png)

### Caso 3

- Ticket:
La impresora de recepción no imprime.
- Resultado:
Prioridad Baja y resolución en mesa de ayuda.

![alt text](image-5.png)

## Estructura del Proyecto
```text
andav_ti_rag/
├── data/
├── docs/
├── src/
│   ├── tools.py
│   ├── agent_memory.py
│   ├── support_agent.py
│   ├── build_vectorstore.py
│   ├── load_documents.py
│   └── rag_agent.py
├── main.py
├── main_agent.py
├── requirements.txt
└── README.md
```

## Conclusión

La solución desarrollada permite automatizar parte del proceso de soporte técnico mediante un agente inteligente capaz de recuperar información, mantener contexto conversacional, generar recomendaciones y apoyar la toma de decisiones operativas dentro de ANDAV TI.