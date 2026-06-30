from langchain_text_splitters import RecursiveCharacterTextSplitter

def create_chunks(chapters):
    splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
        chunk_size = 1000,
        chunk_overlap = 200,
        separators=[
        "\n\n\n",
        "\n\n",
        "\n",
        ". ",
        "? ",
        "! ",
        " ",
        ""
        ]
    )

    all_chunks = []

    for chapter_index, chapter in enumerate(chapters):
        chunks = splitter.split_text(
            chapter["content"]
        )

        for chunk_index, chunk in enumerate(chunks):
            all_chunks.append({
                "text": chunk,
                "chapter_title": chapter["title"],
                "chapter_index": chapter_index,
                "chunk_index": chunk_index
            })
    return all_chunks