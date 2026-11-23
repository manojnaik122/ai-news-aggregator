from app.ai_engine.embedding_model import generate_embeddings

text ="Artificial intelligence is transforming healthcare."

embedding = generate_embeddings(text)

print("Embedding generated successfully!")
print("Embedding dimensions:", len(embedding))
print("First 5 values:", embedding[:5])