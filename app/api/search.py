from fastapi import APIRouter

from app.services.search_service import search_service


router = APIRouter(
    prefix="/search",
    tags=["Search"]
)


@router.get("")
async def search(
    query: str,
    document_id: str | None = None,
    limit: int = 5
):

    results = search_service.search(
        query=query,
        document_id=document_id,
        limit=limit
    )

    return {
        "query": query,
        "results": results
    }