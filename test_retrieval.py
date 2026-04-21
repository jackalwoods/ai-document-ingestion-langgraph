from langchain.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

def main():
    print("🔍 Loading Chroma DB...")

    embeddings = HuggingFaceEmbeddings()

    db = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )

    print("✅ DB Loaded")

    query = "event of default conditions in credit agreement"

    #results = db.similarity_search(query, k=4)
    
    results = db.max_marginal_relevance_search(query, k=3, fetch_k=10)

    print("\n🔎 Query:", query)

    for i, r in enumerate(results):
        print(f"\n--- RESULT {i+1} ---")
        print(r.page_content[:500])
        
        filtered = sorted(
                            results,
                            key=lambda r: "default" in r.page_content.lower(),
                            reverse=True
                        )

'''below relevant statement will differ based on query mentioned above for testing.
    if "default" in r.page_content.lower():
        print("🔥 HIGHLY RELEVANT")
'''

if __name__ == "__main__":
    main()