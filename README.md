# Engenharia de LLM & RAG

Projeto de portfólio para uma API de Retrieval-Augmented Generation (RAG), com ingestão de documentos,
busca lexical, geração via OpenAI-compatible API ou provedor mock, avaliação e observabilidade básica.

## Arquitetura

```text
FastAPI -> serviços de RAG -> índice em memória -> provedor LLM
                         -> corpus versionado
```

## Recursos
- Ingestão e indexação de documentos.
- Recuperação híbrida simples por relevância lexical.
- Provedor mock para execução offline e interface OpenAI-compatible para Ollama/OpenAI.
- Endpoint de chat com citações das fontes.
- Avaliação de respostas com perguntas esperadas.
- Docker Compose e documentação OpenAPI.

## Executar localmente

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Documentação: `http://localhost:8000/docs`

## Docker

```bash
docker compose up --build
```

Para usar Ollama compatível:

```bash
LLM_PROVIDER=openai_compatible
LLM_BASE_URL=http://host.docker.internal:11434/v1
LLM_MODEL=llama3.2
docker compose up --build
```
