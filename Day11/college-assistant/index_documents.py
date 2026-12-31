from app.ingestion import load_documents
from app.chunking import split_documents
from app.vectorstore import create_vectorstore

import hashlib


# Step 1: Load documents
documents = load_documents("data")

print("Loaded documents:", len(documents))


# Step 2: Create chunks
chunks = split_documents(documents)

print("Created chunks:", len(chunks))


# Step 3: Generate stable IDs
ids = []

for chunk in chunks:

    source = chunk.metadata.get("source", "")

    start_index = chunk.metadata.get("start_index", 0)

    content = chunk.page_content

    unique_string = f"{source}_{start_index}_{content}"

    chunk_id = hashlib.sha256(
        unique_string.encode("utf-8")
    ).hexdigest()

    ids.append(chunk_id)


# Step 4: Create vector database
vectorstore = create_vectorstore(chunks,ids=ids)

print("Vector database created successfully")

print("Total chunks indexed:", len(chunks))