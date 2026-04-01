from src.rag_pipeline import answer_query

print("Node.js RAG System Ready!")

while True:
    query = input("\nAsk a question (or type 'exit'): ")

    if query.lower() == "exit":
        break

    answer = answer_query(query)
    print("\nAnswer:\n", answer)
    print("\n__________________________________________________________________________________________________________________")