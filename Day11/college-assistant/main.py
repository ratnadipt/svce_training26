from app.ingestion import load_documents
from app.chunking import split_documents
from app.embeddings import get_embedding_model


# Step 1: Load documents
documents = load_documents("data")

print("Documents:", len(documents))


# Step 2: Create chunks
chunks = split_documents(documents)

print("Chunks:", len(chunks))


# Step 3: Load embedding model
embedding_model = get_embedding_model()

print("Embedding model loaded")


# Step 4: Generate embedding for first chunk
text = chunks[0].page_content

vector = embedding_model.embed_query(text)


# Step 5: Inspect embedding
print("Embedding dimensions:", len(vector))

print("First 10 values:")
print(vector[:10])