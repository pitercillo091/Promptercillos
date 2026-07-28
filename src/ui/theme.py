"""
Paleta de colores y estilos — Notion/Linear.
"""

# ── Tema Claro ──────────────────────────────────────────────
CLARO = {
    "bg_principal": "#FFFFFF",
    "bg_secundario": "#F7F7F8",
    "bg_sidebar": "#FBFBFA",
    "texto_principal": "#1A1A1A",
    "texto_secundario": "#6B6B6B",
    "acento": "#5B5BD6",
    "acento_hover": "#E8E8FF",
    "borde": "#E5E5E5",
    "exito": "#30A46C",
    "error": "#E5484D",
    "card_bg": "#FFFFFF",
    "card_shadow": "#00000015",
    "input_bg": "#F7F7F8",
    "input_focus": "#FFFFFF",
    # Widget-specific
    "btn_text": "#1A1A1A",
    "btn_hover": "#E8E8E6",
    "btn_active": "#E0E0E0",
    "sidebar_text": "#1A1A1A",
    "sidebar_sep": "#E5E5E5",
}

# ── Tema Oscuro ─────────────────────────────────────────────
OSCURO = {
    "bg_principal": "#191919",
    "bg_secundario": "#232323",
    "bg_sidebar": "#141414",
    "texto_principal": "#EDEDEF",
    "texto_secundario": "#8B8B8B",
    "acento": "#7C7CED",
    "acento_hover": "#2A2A3E",
    "borde": "#2E2E2E",
    "exito": "#3DD68C",
    "error": "#FF6369",
    "card_bg": "#232323",
    "card_shadow": "#00000030",
    "input_bg": "#2A2A2A",
    "input_focus": "#333333",
    # Widget-specific
    "btn_text": "#EDEDEF",
    "btn_hover": "#2A2A2A",
    "btn_active": "#333333",
    "sidebar_text": "#EDEDEF",
    "sidebar_sep": "#2E2E2E",
}

# ── Constantes de diseño ────────────────────────────────────
CORNER_RADIUS = 10
PADDING_XL = 32
PADDING_L = 24
PADDING_M = 16
PADDING_S = 12
PADDING_XS = 8
SIDEBAR_WIDTH = 240
SIDEBAR_COLLAPSED = 60
FONT_FAMILY = "Segoe UI"
FONT_MONO = "Consolas"
FONT_SIZE_XL = 24
FONT_SIZE_L = 18
FONT_SIZE_M = 15
FONT_SIZE_S = 13
FONT_SIZE_XS = 11


def get_colors(theme: str) -> dict:
    """Devuelve la paleta según el tema actual."""
    return CLARO if theme == "light" else OSCURO
