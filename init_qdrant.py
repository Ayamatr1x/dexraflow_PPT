from qdrant_client import QdrantClient

# Replace with your Qdrant Cloud URL and API key
client = QdrantClient(
    url="https://f0142207-8951-4eac-863a-994944a9356b.us-west-2-0.aws.cloud.qdrant.io",
    api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.X0Em1_4jh_rj8Tjkv4MNZMYZa_HwRAVIZpGF-6x-hqo"
)

collection_name = "dexraflowjson"

try:
    collections = client.get_collections()
    print("✅ Connected to Qdrant Cloud cluster.")
    print("📦 Collections available:")
    for c in collections.collections:
        print("-", c.name)
    print("ℹ️ Skipping collection creation (managed cluster mode).")
except Exception as e:
    print("❌ Error connecting to Qdrant:", e)
