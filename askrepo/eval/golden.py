"""A hand-built golden set: natural-language questions about this repository,
each paired with the source file(s) that genuinely answer it.

This is the backbone of honest evaluation — without ground truth you can only
eyeball results. With it, you can MEASURE retrieval quality and prove that one
design (hybrid, AST chunking) beats another with numbers.

To eval a different repo, index it and rewrite this list for that codebase.
"""

GOLDEN = [
    {"q": "How does repository ingestion select files and chunk code?", "files": {"askrepo/ingest.py"}},
    {"q": "How are oversized syntax nodes split?", "files": {"askrepo/chunking.py"}},
    {"q": "How are dense and sparse embeddings created?", "files": {"askrepo/embeddings.py"}},
    {"q": "How is the Qdrant collection created and populated?", "files": {"askrepo/index.py"}},
    {"q": "How does hybrid retrieval fuse dense and sparse results?", "files": {"askrepo/retrieve.py"}},
    {"q": "How are grounded answers generated and cited?", "files": {"askrepo/generate.py"}},
    {"q": "How does the agentic loop rewrite difficult questions?", "files": {"askrepo/agentic.py"}},
    {"q": "How does the web API return source citations?", "files": {"askrepo/web.py"}},
    {"q": "How are retrieval metrics calculated?", "files": {"askrepo/eval/retrieval_eval.py"}},
    {"q": "How is the model provider configured?", "files": {"askrepo/config.py"}},
]
