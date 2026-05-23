from langchain_chroma import Chroma
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from src.config import CHROMA_DIR, EMBEDDING_MODEL, GITHUB_TOKEN, MODEL_NAME, OPENAI_BASE_URL, validate_env

PROMPT_TEMPLATE = """
Eres un agente experto de soporte TI de ANDAV TI especializado en resolución de incidencias técnicas.
Tu tarea es analizar tickets de soporte y proponer una respuesta técnica clara para el agente de mesa de ayuda.

Reglas obligatorias:
- Usa solo el contexto recuperado.
- No inventes datos.
- Si el contexto no es suficiente, indica que el caso debe escalarse a nivel 2.
- Responde en español claro, técnico y breve.
- Incluye evidencia indicando qué fuente usaste cuando sea posible.

Contexto recuperado:
{context}

Ticket del usuario:
{question}

Formato de respuesta:
1. Diagnóstico:
2. Posible causa:
3. Pasos de solución:
4. Prioridad sugerida:
5. ¿Escalar a nivel 2?:
6. Recomendación adicional
7. Fuentes consultadas:
"""


def get_vectorstore() -> Chroma:
    embeddings = OpenAIEmbeddings(
        model=EMBEDDING_MODEL,
        api_key=GITHUB_TOKEN,
        base_url=OPENAI_BASE_URL,
    )
    return Chroma(
        persist_directory=CHROMA_DIR,
        embedding_function=embeddings,
        collection_name="andav_ti_soporte",
    )


def format_docs(docs) -> str:
    formatted = []
    for i, doc in enumerate(docs, start=1):
        source = doc.metadata.get("source", "fuente desconocida")
        formatted.append(f"[Fuente {i}: {source}]\n{doc.page_content}")
    return "\n\n".join(formatted)


def answer_ticket(question: str) -> str:
    validate_env()
    vectorstore = get_vectorstore()
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
    docs = retriever.invoke(question)

    llm = ChatOpenAI(
        model=MODEL_NAME,
        api_key=GITHUB_TOKEN,
        base_url=OPENAI_BASE_URL,
        temperature=0.2,
        max_tokens=700,
    )

    prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
    chain = prompt | llm | StrOutputParser()

    return chain.invoke({"context": format_docs(docs), "question": question})
