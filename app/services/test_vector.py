from app.services.vector_service import vector_service


chunks = [
    {
        "chunk_id": 1,
        "page": 1,
        "text": "Health insurance provides financial protection.",
        "embedding": [0.1] * 384
    },
    {
        "chunk_id": 2,
        "page": 1,
        "text": "Pre-existing diseases have a waiting period.",
        "embedding": [0.2] * 384
    }
]


count = vector_service.store_chunks(chunks)

print("Stored chunks:", count)

print(
    vector_service.client.get_collection(
        vector_service.COLLECTION_NAME
    )
)