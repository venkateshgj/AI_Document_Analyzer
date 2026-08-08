import re


class TextCleaner:

    def clean(self, text: str) -> str:
        if not text:
            return ""

        # Normalize line endings
        text = text.replace("\r\n", "\n")

        # Replace tabs with spaces
        text = text.replace("\t", " ")

        # Remove repeated spaces
        text = re.sub(r"[ ]{2,}", " ", text)

        # Remove repeated blank lines
        text = re.sub(r"\n{3,}", "\n\n", text)

        return text.strip()


text_cleaner = TextCleaner()