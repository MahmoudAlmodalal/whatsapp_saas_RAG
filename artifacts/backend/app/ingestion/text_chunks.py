"""Split text into bounded word windows without loading ingestion services."""


def split_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    """Return word windows, adding overlap only when a new window is needed."""
    if chunk_size <= 0 or not 0 <= overlap < chunk_size:
        raise ValueError("Expected chunk_size > 0 and 0 <= overlap < chunk_size.")

    words = text.split()
    chunks = []
    for start in range(0, len(words), chunk_size - overlap):
        end = min(start + chunk_size, len(words))
        chunks.append(" ".join(words[start:end]))
        if end == len(words):
            break
    return chunks
