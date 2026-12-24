def split_text(text: str, chunk_size: int) -> list[str]:

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")

    return [
        text[i:i + chunk_size]
        for i in range(0, len(text), chunk_size)
    ]




def test_split_text():
    text = "ABCDEFGHIJ"

    chunks = split_text(text, 4)

    assert chunks == ["ABCD", "EFGH", "IJ"]
    assert len(chunks) == 3