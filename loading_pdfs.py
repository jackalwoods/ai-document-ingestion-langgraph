import os
import tools.register   # 🔥 MUST HAVE

from ingestion_graph import build_ingestion_graph

graph = build_ingestion_graph()

folder_path = "data/contracts"

for root, dirs, files in os.walk(folder_path):
    for file_name in files:
        if file_name.endswith(".pdf"):
            file_path = os.path.join(root, file_name)

            print(f"\n🚀 STARTING FILE: {file_name}")

            graph.invoke({"file": file_path})