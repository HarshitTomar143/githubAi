from app.loaders.github_loader import clone_repository
from app.loaders.code_loader import load_code_files
from app.utils.chunk_utils import chunk_code


def load_repository(repo_url: str):

    repo_path = clone_repository(repo_url)

    files = load_code_files(repo_path)
    print(f"✅ Total files loaded: {len(files)}")

    chunks = chunk_code(files)
    print(f"✅ Total chunks created: {len(chunks)}")

    # 🔥 Print sample chunk
    if chunks:
        print("\n🔥 SAMPLE CHUNK:\n")
        print(chunks[0]["content"][:500])

    return {
        "message": "Repository processed successfully",
        "total_files": len(files),
        "total_chunks": len(chunks),
        "repo_path": repo_path
    }