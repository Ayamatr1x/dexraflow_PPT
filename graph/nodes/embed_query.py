from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def embed_query(state):
    print("🧠 Embedding query: AI startup pitch")

    query_text = state["json_input"]["title"]
    response = client.embeddings.create(
        input=query_text,
        model="text-embedding-3-small"
    )

    embedding = response.data[0].embedding
    state["embedding"] = embedding
    print("✅ Embedding created and stored in state.")
    return state
