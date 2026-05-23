from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.config import CHROMA_DIR, EMBEDDING_MODEL, GITHUB_TOKEN, OPENAI_BASE_URL, validate_env
from src.load_documents import load_all_documents


def build_vectorstore():
    validate_env()
    documents = load_all_documents()
    if not documents:
        raise ValueError("No se encontraron documentos en la carpeta data.")

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_documents(documents)

    embeddings = OpenAIEmbeddings(
        model=EMBEDDING_MODEL,
        api_key=GITHUB_TOKEN,
        base_url=OPENAI_BASE_URL,
    )

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_DIR,
        collection_name="andav_ti_soporte",
    )
    print(f"Base vectorial creada con {len(chunks)} fragmentos en: {CHROMA_DIR}")
    return vectorstore


if __name__ == "__main__":
    build_vectorstore()
