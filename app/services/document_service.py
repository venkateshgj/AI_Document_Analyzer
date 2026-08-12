from fastapi import HTTPException, UploadFile
import uuid

from app.services.pdf_service import pdf_service
from app.services.ocr_service import ocr_service
from app.services.text_cleaner import text_cleaner
from app.services.chunking_service import chunking_service
from app.services.embedding_service import embedding_service
from app.services.vector_service import vector_service


class DocumentService:

    ALLOWED_TYPES = {
        "application/pdf",
        "image/jpeg",
        "image/png",
        "image/jpg",
        "image/webp"
    }

    async def process_upload(self, file: UploadFile):

        # ======================================================
        # Validate file type
        # ======================================================

        if file.content_type not in self.ALLOWED_TYPES:
            raise HTTPException(
                status_code=400,
                detail="Only PDF, JPG, JPEG, PNG and WEBP files are allowed."
            )

        # ======================================================
        # Read uploaded file
        # ======================================================

        file_bytes = await file.read()

        # Generate a unique ID for this document
        document_id = str(uuid.uuid4())

        response = {
            "document_id": document_id,
            "filename": file.filename,
            "content_type": file.content_type,
            "size": len(file_bytes)
        }

        # ======================================================
        # PDF Processing
        # ======================================================

        if file.content_type == "application/pdf":

            analysis = pdf_service.analyze_pdf(file_bytes)

            # --------------------------------------------------
            # Digital PDF
            # --------------------------------------------------

            if analysis["contains_text"]:

                analysis["text_source"] = "pdf"

                pages = pdf_service.extract_text(file_bytes)

                # Clean extracted text
                for page in pages:
                    page["text"] = text_cleaner.clean(
                        page["text"]
                    )

                analysis["text"] = pages

            # --------------------------------------------------
            # Scanned PDF
            # --------------------------------------------------

            else:

                images = pdf_service.pdf_to_images(
                    file_bytes
                )

                pages = []

                for page_number, image in enumerate(
                    images,
                    start=1
                ):

                    text = ocr_service.extract_text(
                        image
                    )

                    # Clean OCR text
                    text = text_cleaner.clean(
                        text
                    )

                    pages.append({
                        "page": page_number,
                        "text": text
                    })

                analysis["text_source"] = "ocr"
                analysis["text"] = pages

            # --------------------------------------------------
            # Chunk PDF text
            # --------------------------------------------------

            chunks = chunking_service.chunk_pages(
                analysis["text"]
            )

            # --------------------------------------------------
            # Generate embeddings
            # --------------------------------------------------

            texts = [
                chunk["text"]
                for chunk in chunks
            ]

            embeddings = embedding_service.generate_embeddings(
                texts
            )

            for chunk, embedding in zip(
                chunks,
                embeddings
            ):
                chunk["embedding"] = embedding

            # --------------------------------------------------
            # Store vectors in Qdrant
            # --------------------------------------------------

            vectors_stored = vector_service.store_chunks(
                chunks,
                document_id
            )

            # --------------------------------------------------
            # Remove embeddings from API response
            # --------------------------------------------------

            analysis["chunks"] = [
                {
                    "chunk_id": chunk["chunk_id"],
                    "page": chunk["page"],
                    "text": chunk["text"]
                }
                for chunk in chunks
            ]

            analysis["vectors_stored"] = vectors_stored

            response["analysis"] = analysis

            return response

        # ======================================================
        # Image Processing
        # ======================================================

        text = ocr_service.extract_text(
            file_bytes
        )

        # Clean OCR text
        text = text_cleaner.clean(
            text
        )

        # Convert image text into page-like structure
        pages = [
            {
                "page": 1,
                "text": text
            }
        ]

        # ======================================================
        # Chunk image text
        # ======================================================

        chunks = chunking_service.chunk_pages(
            pages
        )

        # ======================================================
        # Generate embeddings
        # ======================================================

        texts = [
            chunk["text"]
            for chunk in chunks
        ]

        embeddings = embedding_service.generate_embeddings(
            texts
        )

        for chunk, embedding in zip(
            chunks,
            embeddings
        ):
            chunk["embedding"] = embedding

        # ======================================================
        # Store vectors in Qdrant
        # ======================================================

        vectors_stored = vector_service.store_chunks(
            chunks,
            document_id
        )

        # ======================================================
        # Remove embeddings from API response
        # ======================================================

        response["analysis"] = {
            "contains_text": True,
            "text_source": "ocr",
            "text": text,
            "chunks": [
                {
                    "chunk_id": chunk["chunk_id"],
                    "page": chunk["page"],
                    "text": chunk["text"]
                }
                for chunk in chunks
            ],
            "vectors_stored": vectors_stored
        }

        return response


document_service = DocumentService()