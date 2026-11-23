from app.vector_store.chroma_store import create_vector_store,load_vector_store

vector_store = load_vector_store()
query = "Latest developments in artificial intelligence"

results = vector_store.similarity_search(
    query,k=5
)

for i,doc in enumerate(results,start =1):
    print(f"\nResult {i}")
    print("Title:", doc.metadata["title"])
    print("Category:", doc.metadata["category"])
    print("Source:", doc.metadata["source"])