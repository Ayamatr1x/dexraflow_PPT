from qdrant_client import QdrantClient

client = QdrantClient(
    url="https://f0142207-8951-4eac-863a-994944a9356b.us-west-2-0.aws.cloud.qdrant.io",
    api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.9KwD7RwVSMr9Xo-ZKn7FcQiOLO07WLPt3rCsa0IbdvY"
)
import jwt
print(jwt.decode("eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.9KwD7RwVSMr9Xo-ZKn7FcQiOLO07WLPt3rCsa0IbdvY", options={"verify_signature": False}))

result = client.search(
    collection_name="dexraflowjson",
    query_vector=[0.0]*1536,
    limit=1
)

print(result)
