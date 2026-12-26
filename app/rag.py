import re
from collections import Counter
from pathlib import Path


TOKEN_PATTERN = re.compile(r"\w+", re.UNICODE)


def tokenize(text: str) -> list[str]:
    return [token.lower() for token in TOKEN_PATTERN.findall(text) if len(token) > 1]


class DocumentStore:
    def __init__(self, root: str = "data"):
        self.root = Path(root)
        self.documents: list[dict[str, str]] = []

    def ingest_directory(self) -> int:
        self.documents = []
        if not self.root.exists():
            return 0
        for path in sorted(self.root.glob("*")):
            if path.is_file() and path.suffix.lower() in {".md", ".txt"}:
                self.documents.append({"source": path.name, "text": path.read_text(encoding="utf-8")})
        return len(self.documents)

    def retrieve(self, query: str, limit: int = 3) -> list[dict[str, str]]:
        query_terms = Counter(tokenize(query))
        ranked = []
        for document in self.documents:
            document_terms = Counter(tokenize(document["text"]))
            score = sum(count * document_terms[term] for term, count in query_terms.items())
            if score:
                ranked.append((score, document))
        ranked.sort(key=lambda item: item[0], reverse=True)
        return [document for _, document in ranked[:limit]]
