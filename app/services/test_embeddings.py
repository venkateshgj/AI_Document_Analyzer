from app.services.embedding_service import embedding_service


text = (
    "Pre-existing diseases are subject to a waiting "
    "period of 36 months from the commencement of the policy."
)


embedding = embedding_service.generate_embedding(text)


print("Embedding generated successfully")
print("Embedding dimensions:", len(embedding))
print("First 10 values:", embedding[:10])