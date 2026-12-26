from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.rag import DocumentStore


CASES = [
    ("O que é RAG?", "documentos relevantes"),
    ("Como avaliar um sistema LLM?", "groundedness"),
]


def run():
    data_dir = Path(__file__).resolve().parents[1] / "data"
    store = DocumentStore(str(data_dir))
    store.ingest_directory()
    passed = 0
    for question, expected in CASES:
        context = " ".join(doc["text"].lower() for doc in store.retrieve(question))
        passed += expected in context
        print(f"{'PASS' if expected in context else 'FAIL'} | {question}")
    print(f"Resultado: {passed}/{len(CASES)}")


if __name__ == "__main__":
    run()
