# tools/retriever.py

def retrieve(query, db):
    docs = db.similarity_search(query, k=3)
    return {"docs": docs}