from langchain.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

def get_context(query):
    embeddings = HuggingFaceEmbeddings()

    db = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )

    results = db.similarity_search(query, k=3)

    context = "\n\n".join([r.page_content for r in results])

    return context