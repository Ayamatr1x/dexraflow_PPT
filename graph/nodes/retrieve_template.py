from qdrant_client import QdrantClient

# ✅ Initialize Qdrant client
client = QdrantClient(
    url="https://f0142207-8951-4eac-863a-994944a9356b.us-west-2-0.aws.cloud.qdrant.io",
    api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.9KwD7RwVSMr9Xo-ZKn7FcQiOLO07WLPt3rCsa0IbdvY"
)

def retrieve_template(state):
    print("📥 Retrieving best matching templates from Qdrant...")

    # 🧠 Ensure we have an embedding vector
    embedding = state.get("embedding")
    if embedding is None:
        raise KeyError("No embedding found in state!")

    # 🔍 Retrieve top 3 matching templates
    search_result = client.search(
        collection_name="dexraflowjson",
        query_vector=embedding,
        limit=3
    )

    if not search_result:
        raise ValueError("❌ No templates found in Qdrant.")

    # 🧩 Save results to state
    state["retrieved_templates"] = [r.payload for r in search_result]
    print(f"✅ Retrieved {len(search_result)} templates for layout synthesis.")
    return state
