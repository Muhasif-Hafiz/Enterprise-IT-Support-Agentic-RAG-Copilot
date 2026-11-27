from app.core.config import get_settings
from app.services.injestion import load_file, chunk_documents
from pathlib import Path
from app.rag.vectorstore import add_documents

settings = get_settings()


docs = load_file(Path("data/sample_kb/company_it_handbook.md"))
chunks = chunk_documents(docs)

add_documents(chunks)
print(len(chunks))
