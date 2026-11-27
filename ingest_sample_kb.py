
from pathlib import Path

from app.core.config import get_settings
from app.services.injestion import load_file, chunk_documents
from app.rag.vectorstore import add_documents

settings = get_settings()

folder = Path(settings.sample_kb_dir)

# Supported file extensions
supported_extensions = {".pdf", ".txt", ".docx", ".md"}

# Only select supported files
files = [
    p for p in folder.iterdir()
    if p.is_file() and p.suffix.lower() in supported_extensions
]

if not files:
    print(f"No supported files found in {folder}")
    raise SystemExit(0)

all_docs = []

for path in files:
    print(f"Processing: {path.name}")
    all_docs.extend(load_file(path))

chunks = chunk_documents(all_docs)

if not chunks:
    print("No document chunks generated.")
    raise SystemExit(0)

ids = add_documents(chunks)

print(
    f"Indexed {len(files)} files -> "
    f"{len(chunks)} chunks -> "
    f"{len(ids)} Pinecone vectors"
)
