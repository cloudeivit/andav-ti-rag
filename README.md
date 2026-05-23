# ANDAV TI - Sistma RAG para Gestión de Tickets

Este proyecto implementa una solución básica con LLM y RAG para el caso aprobado de la empresa ANDAV TI. El objetivo es apoyar a los agentes de soporte técnico en la resolución de tickets usando documentación interna, tickets históricos y generación de respuestas contextualizadas.

## 1. Requisitos

- Python 3.10 o superior
- VS Code
- Extensión de Python en VS Code
- Token de GitHub Models

## 2. Estructura del proyecto

```text
andav_ti_rag/
├── data/
│   ├── documentos/
│   │   ├── manual_vpn.txt
│   │   ├── manual_impresoras.txt
│   │   ├── procedimiento_sla.txt
│   │   ├── manual_outlook_correo.pdf
|   |   └── manual_wifi_redes.pdf
│   └── tickets/
│       └── tickets_historicos.csv
├── docs/
│   └── arquitectura.md
├── src/
│   ├── config.py
│   ├── load_documents.py
│   ├── build_vectorstore.py
│   └── rag_agent.py
├── main.py
├── requirements.txt
├── .env
└── README.md
```

## 3. Instalación en VS Code

Abre una terminal en la carpeta del proyecto y ejecuta:

```bash
python -m venv .venv
```

En Windows PowerShell:

```bash
.venv\Scripts\activate
```

En macOS/Linux:

```bash
source .venv/bin/activate
```

Instala dependencias:

```bash
pip install -r requirements.txt
```

## 4. Configurar variables de entorno

Copia el archivo de ejemplo:

```bash
copy .env.example .env
```

En macOS/Linux:

```bash
cp .env.example .env
```

Edita `.env` y agrega tu token:

```env
GITHUB_TOKEN=tu_token_de_github
MODEL_NAME=gpt-4o
EMBEDDING_MODEL=text-embedding-3-small
```

## 5. Crear la base vectorial

Ejecuta:

```bash
python -m src.build_vectorstore
```

Esto leerá los documentos de `data/`, los dividirá en fragmentos, creará embeddings y guardará la base vectorial en `chroma_db/`.

## 6. Ejecutar el agente

```bash
python main.py
```

Ejemplo de ticket:

```text
No puedo conectarme a la VPN, me aparece error de credenciales inválidas.
```

## 7. Arquitectura RAG

![alt text](image.png)


## 8. Evidencias funcionamiento

![alt text](image-1.png)
