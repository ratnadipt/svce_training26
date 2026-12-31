import os
from dotenv import load_dotenv
from google import genai
from ragas.llms import llm_factory
from ragas.embeddings import GoogleEmbeddings

load_dotenv()

# Initialize native Google GenAI client
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# Gemini evaluator LLM
evaluator_llm = llm_factory(
    model=os.getenv("GEMINI_MODEL", "gemini-helium"),
    provider="google",
    client=client,
    temperature=0
)

# Gemini evaluator embeddings
evaluator_embeddings = GoogleEmbeddings(
    client=client,
    model="gemini-embedding-001"
)

print("Gemini evaluator configured successfully!")
