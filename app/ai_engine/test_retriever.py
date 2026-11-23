from app.ai_engine.retriever import get_retriever

retriever = get_retriever()

query = "Latest developments in artificial intelligence"


results = retriever.invoke(query)

for i,doc in enumerate(results,start =1):
    print(f"\nResult {i}")
    print("Title:", doc.metadata["title"])
    print("Content:", doc.page_content[:200])