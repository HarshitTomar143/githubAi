from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_text_splitters import Language


def get_splitter(file_path):

    if file_path.endswith(".py"):
        return RecursiveCharacterTextSplitter.from_language(
            language=Language.PYTHON,
            chunk_size=800,
            chunk_overlap=200
        )

    if file_path.endswith(".js") or file_path.endswith(".ts"):
        return RecursiveCharacterTextSplitter.from_language(
            language=Language.JS,
            chunk_size=800,
            chunk_overlap=200
        )

    return RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=200)

def chunk_code(documents):

    chunks = []

    for doc in documents:

        splitter = get_splitter(doc["path"])

        splits = splitter.split_text(doc["content"])

        for chunk in splits:
            chunks.append({
                "content": f"File: {doc['path']}\n\n{chunk}",
                "metadata": {
                    "path": doc["path"]
                }
            })

    return chunks