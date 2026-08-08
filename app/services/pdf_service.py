import fitz  # PyMuPDF


class PDFService:

    def analyze_pdf(self, pdf_bytes: bytes):

        document = fitz.open(stream=pdf_bytes, filetype="pdf")

        total_pages = len(document)

        metadata = document.metadata

        has_text = False

        for page in document:
            if page.get_text().strip():
                has_text = True
                break

        document.close()

        return {
            "pages": total_pages,
            "metadata": metadata,
            "contains_text": has_text
        }

    def extract_text(self, pdf_bytes: bytes):

        document = fitz.open(stream=pdf_bytes, filetype="pdf")

        pages = []

        for page_number, page in enumerate(document, start=1):

            text = page.get_text("text")

            pages.append({
                "page": page_number,
                "text": text.strip()
            })

        document.close()

        return pages

    def pdf_to_images(self, pdf_bytes: bytes):

        document = fitz.open(stream=pdf_bytes, filetype="pdf")

        images = []

        for page in document:

            pix = page.get_pixmap(dpi=300)

            image_bytes = pix.tobytes("png")

            images.append(image_bytes)

        document.close()

        return images


pdf_service = PDFService()