import httpx
from .config import settings


async def generate(prompt: str) -> str:
    if settings.llm_provider == "mock":
        return (
            "Resposta gerada pelo modo mock: os documentos recuperados indicam os principais "
            "conceitos solicitados. Configure um provedor OpenAI-compatible para geração LLM."
        )

    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(
            f"{settings.llm_base_url.rstrip('/')}/chat/completions",
            headers={"Authorization": f"Bearer {settings.llm_api_key}"},
            json={
                "model": settings.llm_model,
                "messages": [
                    {"role": "system", "content": "Responda em português usando apenas o contexto fornecido."},
                    {"role": "user", "content": prompt},
                ],
                "temperature": 0.2,
            },
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
