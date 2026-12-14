
def fixed_chunking(
    text: str,
    chunk_size: int = 1000,
    overlap: int = 200,
) -> list[str]:
    """Split text into fixed-size overlapping chunks."""

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def recursive_chunking(
    text: str,
    chunk_size: int = 1000,
    overlap: int = 200,
) -> list[str]:
    """Split text using paragraph, sentence, and word boundaries."""

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    separators = ["\n\n", "\n", ". ", " ", ""]

    chunks = []
    current_chunk = ""

    def split_text(content: str, level: int) -> list[str]:
        if len(content) <= chunk_size:
            return [content] if content.strip() else []

        if level >= len(separators):
            return [
                content[i:i + chunk_size]
                for i in range(0, len(content), chunk_size)
            ]

        separator = separators[level]

        if not separator:
            parts = list(content)
        else:
            parts = content.split(separator)

        result = []

        for part in parts:
            if len(part) > chunk_size:
                result.extend(split_text(part, level + 1))
            else:
                result.append(part)

        return result

    parts = split_text(text, 0)

    for part in parts:
        candidate = (
            current_chunk + "\n" + part
            if current_chunk else part
        )

        if len(candidate) <= chunk_size:
            current_chunk = candidate
        else:
            if current_chunk.strip():
                chunks.append(current_chunk.strip())

            current_chunk = current_chunk[-overlap:] + "\n" + part

            if len(current_chunk) > chunk_size:
                current_chunk = current_chunk[-chunk_size:]

    if current_chunk.strip():
        chunks.append(current_chunk.strip())

    return chunks
