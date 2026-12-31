from app.vectorstore import load_vectorstore


# Step 1: Load existing database
vectorstore = load_vectorstore()


# Step 2: Ask a question
query = "Which certificates are required for BCA admission?"


# Step 3: Retrieve relevant chunks
results = vectorstore.similarity_search(
    query,
    k=3
)


# Step 4: Print results
for index, doc in enumerate(results, start=1):

    print("\n======================")

    print("Result:", index)

    print("Source:", doc.metadata.get("source"))

    print("Content:")

    print(doc.page_content)