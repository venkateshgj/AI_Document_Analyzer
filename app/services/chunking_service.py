import re


class ChunkingService:

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200
    ):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def _split_into_sentences(self, text: str) -> list[str]:
        """
        Split text into sentences while preserving the sentence content.
        """

        sentences = re.split(
            r'(?<=[.!?])\s+',
            text
        )

        return [
            sentence.strip()
            for sentence in sentences
            if sentence.strip()
        ]

    def _split_long_sentence(self, sentence: str) -> list[str]:
        """
        If a single sentence is larger than chunk_size,
        split it into smaller pieces.
        """

        if len(sentence) <= self.chunk_size:
            return [sentence]

        words = sentence.split()

        pieces = []
        current = ""

        for word in words:

            if len(current) + len(word) + 1 <= self.chunk_size:
                current = f"{current} {word}".strip()

            else:
                if current:
                    pieces.append(current)

                current = word

        if current:
            pieces.append(current)

        return pieces

    def _create_chunk(self, sentences: list[str]) -> str:
        """
        Combine sentences into a single chunk.
        """

        return " ".join(sentences).strip()

    def chunk_pages(self, pages: list[dict]) -> list[dict]:

        chunks = []
        chunk_id = 1

        for page in pages:

            page_number = page["page"]
            text = page["text"]

            if not text:
                continue

            # --------------------------------------------------
            # Split page into sentences
            # --------------------------------------------------

            raw_sentences = self._split_into_sentences(text)

            # --------------------------------------------------
            # Handle sentences that are too large
            # --------------------------------------------------

            sentences = []

            for sentence in raw_sentences:
                sentences.extend(
                    self._split_long_sentence(sentence)
                )

            current_sentences = []
            current_length = 0

            for sentence in sentences:

                sentence_length = len(sentence)

                # --------------------------------------------------
                # Add sentence if it fits
                # --------------------------------------------------

                if (
                    current_length + sentence_length + 1
                    <= self.chunk_size
                ):

                    current_sentences.append(sentence)

                    current_length += (
                        sentence_length + 1
                    )

                else:

                    # --------------------------------------------------
                    # Save current chunk
                    # --------------------------------------------------

                    if current_sentences:

                        chunk_text = self._create_chunk(
                            current_sentences
                        )

                        chunks.append({
                            "chunk_id": chunk_id,
                            "page": page_number,
                            "text": chunk_text
                        })

                        chunk_id += 1

                    # --------------------------------------------------
                    # Create overlap
                    # --------------------------------------------------

                    overlap_sentences = []

                    overlap_length = 0

                    for previous_sentence in reversed(
                        current_sentences
                    ):

                        if (
                            overlap_length
                            + len(previous_sentence)
                            + 1
                            <= self.chunk_overlap
                        ):

                            overlap_sentences.insert(
                                0,
                                previous_sentence
                            )

                            overlap_length += (
                                len(previous_sentence) + 1
                            )

                        else:
                            break

                    # --------------------------------------------------
                    # Start new chunk with overlap
                    # --------------------------------------------------

                    current_sentences = (
                        overlap_sentences + [sentence]
                    )

                    current_length = sum(
                        len(s) + 1
                        for s in current_sentences
                    )

            # --------------------------------------------------
            # Save final chunk
            # --------------------------------------------------

            if current_sentences:

                chunk_text = self._create_chunk(
                    current_sentences
                )

                chunks.append({
                    "chunk_id": chunk_id,
                    "page": page_number,
                    "text": chunk_text
                })

                chunk_id += 1

        return chunks


chunking_service = ChunkingService()