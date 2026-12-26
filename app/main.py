from fastapi import FastAPI
from pydantic import BaseModel, Field
from .llm import generate
from .rag import DocumentStore

app = FastAPI(title="Engenharia de LLM & RAG", version="1.0.0")
store = DocumentStore()
store.ingest_directory()


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=1000)
    limit: int = Field(default=3, ge=1, le=10)


class Citation(BaseModel):
    source: str
    excerpt: str


class AskResponse(BaseModel):
    answer: str
    citations: list[Citation]


@app.on_event("startup")
def ingest():
    store.ingest_directory()


@app.get("/health")
def health():
    return {"status": "ok", "documents": len(store.documents)}


@app.post("/ingest")
def ingest_documents():
    return {"documents": store.ingest_directory()}


@app.post("/ask", response_model=AskResponse)
async def ask(payload: AskRequest):
    documents = store.retrieve(payload.question, payload.limit)
    context = "\n\n".join(f"[{doc['source']}]\n{doc['text']}" for doc in documents)
    prompt = f"Contexto:\n{context}\n\nPergunta: {payload.question}"
    answer = await generate(prompt)
    citations = [
        Citation(source=doc["source"], excerpt=doc["text"][:240])
        for doc in documents
    ]
    return AskResponse(answer=answer, citations=citations)
