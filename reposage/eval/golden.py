"""A hand-built golden set: natural-language questions about this repository,
each paired with the source file(s) that genuinely answer it.

This is the backbone of honest evaluation — without ground truth you can only
eyeball results. With it, you can MEASURE retrieval quality and prove that one
design (hybrid, AST chunking) beats another with numbers.

To eval a different repo, index it and rewrite this list for that codebase.
"""

GOLDEN = [
    {"q": "How does repository ingestion select files and chunk code?", "files": {"reposage/ingest.py"}},
    {"q": "How are oversized syntax nodes split?", "files": {"reposage/chunking.py"}},
    {"q": "How are dense and sparse embeddings created?", "files": {"reposage/embeddings.py"}},
    {"q": "How is the Qdrant collection created and populated?", "files": {"reposage/index.py"}},
    {"q": "How does hybrid retrieval fuse dense and sparse results?", "files": {"reposage/retrieve.py"}},
    {"q": "How are grounded answers generated and cited?", "files": {"reposage/generate.py"}},
    {"q": "How does the agentic loop rewrite difficult questions?", "files": {"reposage/agentic.py"}},
    {"q": "How does the web API return source citations?", "files": {"reposage/web.py"}},
    {"q": "How are retrieval metrics calculated?", "files": {"reposage/eval/retrieval_eval.py"}},
    {"q": "How is the model provider configured?", "files": {"reposage/config.py"}},
]
