"""Storage primitive — persistent searchable storage."""

from __future__ import annotations

# Always-available backend
import aizen.tools.storage.sqlite  # noqa: F401

# Optional backends — import to trigger registration
try:
    import aizen.tools.storage.bm25  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.storage.faiss_backend  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.storage.colbert_backend  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.storage.hybrid  # noqa: F401
except ImportError:
    pass

try:
    import aizen.tools.storage.dense  # noqa: F401
except ImportError:
    pass

from aizen.tools.storage._stubs import MemoryBackend, RetrievalResult
from aizen.tools.storage.chunking import Chunk, ChunkConfig, chunk_text
from aizen.tools.storage.context import ContextConfig, inject_context
from aizen.tools.storage.ingest import ingest_path, read_document

__all__ = [
    "Chunk",
    "ChunkConfig",
    "ContextConfig",
    "MemoryBackend",
    "RetrievalResult",
    "chunk_text",
    "inject_context",
    "ingest_path",
    "read_document",
]
