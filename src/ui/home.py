"""
Pantalla de Inicio — bienvenida con 3 cards de plantillas.
"""

import customtkinter as ctk
from src.ui.theme import (
    PADDING_XL, PADDING_M, PADDING_S, CORNER_RADIUS,
    FONT_SIZE_XL, FONT_SIZE_L, FONT_SIZE_S,
)


class HomeScreen(ctk.CTkFrame):
    """Pantalla de bienvenida con cards para elegir plantilla."""

    def __init__(self, parent, navigate_callback):
        super().__init__(parent, corner_radius=0, fg_color="transparent")
        self.navigate = navigate_callback

        # ── Título ──
        title_frame = ctk.CTkFrame(self, fg_color="transparent")
        title_frame.pack(fill="x", padx=PADDING_XL, pady=(PADDING_XL, 8))

        ctk.CTkLabel(
            title_frame,
            text="✨ Método Copiloto",
            font=ctk.CTkFont(size=FONT_SIZE_XL, weight="bold"),
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_frame,
            text="Genera prompts profesionales para cualquier IA en segundos.\n"
                  "Elige una plantilla y responde unas preguntas — nosotros construimos el prompt.",
            font=ctk.CTkFont(size=FONT_SIZE_S),
            text_color=("gray50", "gray60"),
            justify="left",
        ).pack(anchor="w", pady=(4, 0))

        # ── Cards ──
        cards_frame = ctk.CTkFrame(self, fg_color="transparent")
        cards_frame.pack(fill="both", expand=True, padx=PADDING_XL, pady=PADDING_M)

        cards_data = [
            {
                "icon": "🚀",
                "title": "Crear Aplicación",
                "desc": "Define qué quieres construir, para quién, y con qué funciones. "
                        "Ideal para proyectos de software, herramientas y automatizaciones.",
                "key": "app",
                "color": "#5B5BD6",
            },
            {
                "icon": "🔬",
                "title": "Investigación Profunda",
                "desc": "Investiga cualquier tema separando hechos, opiniones, "
                        "riesgos y limitaciones. Perfecto para análisis y toma de decisiones.",
                "key": "research",
                "color": "#30A46C",
            },
            {
                "icon": "🤖",
                "title": "Asistente Personalizado",
                "desc": "Crea un asistente IA con personalidad, conocimientos y reglas "
                        "de comportamiento a tu medida.",
                "key": "assistant",
                "color": "#E07B3C",
            },
        ]

        for i, card in enumerate(cards_data):
            card_frame = ctk.CTkFrame(
                cards_frame,
                corner_radius=CORNER_RADIUS,
                border_width=1,
                fg_color=("gray97", "gray17"),
            )
            card_frame.pack(side="left", fill="both", expand=True, padx=(0 if i == 0 else PADDING_S, 0 if i == 2 else PADDING_S))

            # Contenido interno
            inner = ctk.CTkFrame(card_frame, fg_color="transparent")
            inner.pack(fill="both", expand=True, padx=PADDING_M, pady=PADDING_M)

            ctk.CTkLabel(
                inner, text=card["icon"], font=ctk.CTkFont(size=32),
            ).pack(anchor="w", pady=(0, 4))

            ctk.CTkLabel(
                inner, text=card["title"],
                font=ctk.CTkFont(size=FONT_SIZE_L, weight="bold"),
            ).pack(anchor="w")

            ctk.CTkLabel(
                inner, text=card["desc"],
                font=ctk.CTkFont(size=FONT_SIZE_S),
                text_color=("gray50", "gray60"),
                wraplength=220,
                justify="left",
            ).pack(anchor="w", pady=(8, 16))

            # Botón
            btn = ctk.CTkButton(
                inner,
                text="Usar esta plantilla →",
                fg_color=card["color"],
                hover_color=card["color"],
                corner_radius=CORNER_RADIUS,
                height=36,
                font=ctk.CTkFont(size=FONT_SIZE_S),
                command=lambda k=card["key"]: self.navigate(k),
            )
            btn.pack(side="bottom", anchor="w")
