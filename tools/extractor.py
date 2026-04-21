# tools/extractor.py

def extract_clauses(docs):
    results = []
    
    for doc in docs:
        text = doc.page_content if hasattr(doc, "page_content") else doc
        
        results.append({
            "clause": text[:100],
            "type": "extracted"
        })
    
    return {"clauses": results}