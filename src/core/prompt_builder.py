"""
Constructor de prompts — combina respuestas del formulario con plantillas maestras.
"""

from src.data.templates import TEMPLATES


def build_prompt(
    plantilla: str,
    respuestas: dict[str, str],
    rules: str = "",
) -> str:
    """
    Construye un prompt completo combinando la plantilla con las respuestas.

    Args:
        plantilla: 'app', 'research', o 'assistant'
        respuestas: diccionario con las claves que espera la plantilla
        rules: reglas adicionales opcionales

    Returns:
        Prompt completo como string
    """
    template = TEMPLATES.get(plantilla)
    if not template:
        raise ValueError(f"Plantilla desconocida: {plantilla}")

    # Valores por defecto
    defaults = {
        "rol": "experto en la materia",
        "rules": rules or "Ninguna restricción adicional.",
        "que_crear": "[No especificado]",
        "problema": "[No especificado]",
        "usuario": "[No especificado]",
        "funciones": "[No especificado]",
        "condiciones": "[No especificado]",
        "tema": "[No especificado]",
        "objetivo": "[No especificado]",
        "contexto_uso": "[No especificado]",
        "dimensiones": "[No especificado]",
        "formato": "informe",
        # Asistente
        "personalidad": "[No especificado]",
        "quien_usuario": "[No especificado]",
        "conocimiento": "[No especificado]",
        "siempre": "[No especificado]",
        "nunca": "[No especificado]",
        "cuando_no_sepa": "Indicar claramente que no tienes esa información y ofrecer alternativas.",
    }

    # Fusionar respuestas con defaults
    data = {**defaults, **respuestas}
    data["rules"] = rules or data["rules"]

    return template.format(**data)


def build_app_prompt(
    que_crear: str,
    problema: str,
    usuario: str,
    funciones: str,
    condiciones: str,
    rol: str = "desarrollador de software senior",
    rules: str = "",
) -> str:
    """Construye prompt de Plantilla 1 (App)."""
    return build_prompt(
        "app",
        {
            "rol": rol,
            "que_crear": que_crear,
            "problema": problema,
            "usuario": usuario,
            "funciones": funciones,
            "condiciones": condiciones,
        },
        rules,
    )


def build_research_prompt(
    tema: str,
    objetivo: str,
    contexto_uso: str,
    dimensiones: str,
    formato: str,
    rol: str = "investigador riguroso",
    rules: str = "",
) -> str:
    """Construye prompt de Plantilla 2 (Investigación)."""
    return build_prompt(
        "research",
        {
            "rol": rol,
            "tema": tema,
            "objetivo": objetivo,
            "contexto_uso": contexto_uso,
            "dimensiones": dimensiones,
            "formato": formato,
        },
        rules,
    )


def build_assistant_prompt(
    personalidad: str,
    quien_usuario: str,
    conocimiento: str,
    siempre: str,
    nuncca: str,
    cuando_no_sepa: str,
    rol: str = "asistente personalizado",
    rules: str = "",
) -> str:
    """Construye prompt de Plantilla 3 (Asistente)."""
    return build_prompt(
        "assistant",
        {
            "rol": rol,
            "personalidad": personalidad,
            "quien_usuario": quien_usuario,
            "conocimiento": conocimiento,
            "siempre": siempre,
            "nunca": nuncca,
            "cuando_no_sepa": cuando_no_sepa,
        },
        rules,
    )
