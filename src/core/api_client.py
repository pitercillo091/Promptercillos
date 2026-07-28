"""
Cliente universal de API — compatible con cualquier proveedor OpenAI-like.
Soporta OpenAI, Anthropic (vía proxy), Ollama, Groq, xAI, etc.
"""

from openai import OpenAI


def create_client(endpoint: str, api_key: str) -> OpenAI:
    """Crea un cliente OpenAI compatible con cualquier proveedor."""
    return OpenAI(base_url=endpoint, api_key=api_key)


def send_prompt(
    endpoint: str,
    api_key: str,
    model: str,
    system_prompt: str,
    user_message: str = "",
    temperature: float = 0.7,
    max_tokens: int = 4096,
) -> dict:
    """
    Envía un prompt a la API y devuelve la respuesta.

    Returns:
        {"ok": True, "response": str} | {"ok": False, "error": str}
    """
    try:
        client = create_client(endpoint, api_key)
        messages = [
            {"role": "system", "content": system_prompt},
        ]
        if user_message:
            messages.append({"role": "user", "content": user_message})

        completion = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return {
            "ok": True,
            "response": completion.choices[0].message.content or "",
        }
    except Exception as e:
        return {"ok": False, "error": str(e)}


def test_connection(endpoint: str, api_key: str, model: str) -> dict:
    """Prueba la conexión con la API."""
    try:
        client = create_client(endpoint, api_key)
        completion = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "Responde solo: OK"}],
            max_tokens=10,
        )
        content = completion.choices[0].message.content or ""
        return {"ok": True, "response": content.strip()}
    except Exception as e:
        return {"ok": False, "error": str(e)}
