import uuid

from qdrant_client import QdrantClient
from qdrant_client.models import (
    PointStruct,
    VectorParams,
    Distance,
    Filter,
    FieldCondition,
    MatchValue
)


class VectorService:

    COLLECTION_NAME = "document_chunks"
    VECTOR_SIZE = 384

    def __init__(self):

        # Persistent local Qdrant database
        self.client = QdrantClient(
            path="./qdrant_data"
        )

        self._create_collection()

    # ---------------------------------------------------------
    # Create collection
    # ---------------------------------------------------------

    def _create_collection(self):

        collections = self.client.get_collections().collections

        collection_names = [
            collection.name
            for collection in collections
        ]

        if self.COLLECTION_NAME not in collection_names:

            self.client.create_collection(
                collection_name=self.COLLECTION_NAME,
                vectors_config=VectorParams(
                    size=self.VECTOR_SIZE,
                    distance=Distance.COSINE
                )
            )

    # ---------------------------------------------------------
    # Store chunks
    # ---------------------------------------------------------

    def store_chunks(self, chunks, document_id):

        points = []

        for chunk in chunks:

            point_id = str(uuid.uuid4())

            points.append(
                PointStruct(
                    id=point_id,
                    vector=chunk["embedding"],
                    payload={
                        "document_id": document_id,
                        "chunk_id": chunk["chunk_id"],
                        "page": chunk["page"],
                        "text": chunk["text"]
                    }
                )
            )

        if points:

            self.client.upsert(
                collection_name=self.COLLECTION_NAME,
                points=points
            )

        return len(points)

    # ---------------------------------------------------------
    # Search similar chunks
    # ---------------------------------------------------------

    def search(
        self,
        query_embedding,
        limit=5,
        document_id=None
    ):

        query_filter = None

        if document_id:

            query_filter = Filter(
                must=[
                    FieldCondition(
                        key="document_id",
                        match=MatchValue(
                            value=document_id
                        )
                    )
                ]
            )

        results = self.client.query_points(
            collection_name=self.COLLECTION_NAME,
            query=query_embedding,
            query_filter=query_filter,
            limit=limit
        )

        return results.points


vector_service = VectorService()