from app.rag_chain import ask_college

question = "Which documents are required for BCA admission?"

result = ask_college(question)

print("\nCollege AI Assistant")
print("-" * 40)

print("\nAnswer:")
print(result["answer"])

print("\nSources:")
for doc in result["sources"]:
    print(doc.metadata.get("source"))