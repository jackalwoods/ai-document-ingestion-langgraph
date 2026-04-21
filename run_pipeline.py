from graph.ingestion_graph import build_ingestion_graph

if __name__ == "__main__":
    app = build_ingestion_graph()

    result = app.invoke({
        "file": "sample_data/sample.pdf"
    })

    print("✅ Pipeline completed")