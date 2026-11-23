from app.ai_engine.rag_pipeline import ask_news_question

question = "What are the latest developments in artificial intelligence?"

result = ask_news_question(question)

print("\nUser Question:")
print(question)

print("\nAI Answer:")
print(result["answer"])

print("\n sources")

for i,source in enumerate(result['sources'],start =1):
    print(f"\n{i},{source['title']}")
    print("URL:",source["url"])
