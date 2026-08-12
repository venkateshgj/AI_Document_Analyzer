from app.services.embedding_service import embedding_service
from app.services.vector_service import vector_service


class SearchService:

    def search(
        self,
        query: str,
        document_id: str | None = None,
        limit: int = 5
    ):

        # Convert user query into embedding
        query_embedding = embedding_service.generate_embedding(
            query
        )

        # Search Qdrant
        results = vector_service.search(
            query_embedding=query_embedding,
            limit=limit,
            document_id=document_id
        )

        response = []

        for result in results:

            response.append({
                "score": result.score,
                "document_id": result.payload["document_id"],
                "chunk_id": result.payload["chunk_id"],
                "page": result.payload["page"],
                "text": result.payload["text"]
            })

        return response


search_service = SearchService()