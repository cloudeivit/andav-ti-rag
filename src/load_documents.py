from pathlib import Path
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader


def load_txt_documents(folder: str = "data/documentos") -> list[Document]:
    docs: list[Document] = []
    for path in Path(folder).glob("*"):
        if path.suffix == ".txt":
            text = path.read_text(encoding="utf-8")
            docs.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": str(path),
                        "type": "documento"
                    }
                )
            )
        elif path.suffix == ".pdf":
            loader = PyPDFLoader(str(path))
            docs.extend(loader.load())
    return docs


def load_ticket_documents(file_path: str = "data/tickets/tickets_historicos.csv") -> list[Document]:
    import csv

    docs: list[Document] = []
    path = Path(file_path)
    if not path.exists():
        return docs

    with path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            text = (
                f"Ticket histórico {row['id']}\n"
                f"Categoría: {row['categoria']}\n"
                f"Descripción: {row['descripcion']}\n"
                f"Solución aplicada: {row['solucion']}\n"
                f"Prioridad: {row['prioridad']}"
            )
            docs.append(Document(page_content=text, metadata={"source": str(path), "ticket_id": row["id"], "type": "ticket_historico"}))
    return docs


def load_all_documents() -> list[Document]:
    return load_txt_documents() + load_ticket_documents()
