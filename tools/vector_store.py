from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma

def store_chunks(chunks):
    embeddings = HuggingFaceEmbeddings()

    db = Chroma.from_texts(
        chunks,
        embeddings,
        metadatas=[{"source": "pdf"}] * len(chunks),
        persist_directory="chroma_db"
    )

    db.persist()

    print("Total documents in DB:", len(db.get()["documents"]))

    return {"db": db}