"""
Pantalla de Ajustes — tema, fondo, about.
"""

import customtkinter as ctk
from src.ui.theme import (
    PADDING_XL, PADDING_M, PADDING_S, CORNER_RADIUS,
    FONT_SIZE_L, FONT_SIZE_S, FONT_SIZE_M,
)
from src.core.config import get_theme, set_theme, get_config, set_config


class SettingsScreen(ctk.CTkFrame):
    """Ajustes de la aplicación."""

    def __init__(self, parent, theme_callback, bg_toggle_callback=None):
        super().__init__(parent, corner_radius=0, fg_color="transparent")
        self.theme_callback = theme_callback
        self.bg_toggle_callback = bg_toggle_callback

        ctk.CTkLabel(
            self, text="⚙️ Ajustes",
            font=ctk.CTkFont(size=FONT_SIZE_L, weight="bold"),
        ).pack(anchor="w", padx=PADDING_XL, pady=(PADDING_XL, PADDING_M))

        # ── Tema ──
        card = ctk.CTkFrame(self, corner_radius=CORNER_RADIUS, border_width=1)
        card.pack(fill="x", padx=PADDING_XL, pady=(0, PADDING_M))

        ctk.CTkLabel(
            card, text="🎨 Tema",
            font=ctk.CTkFont(size=FONT_SIZE_M, weight="bold"),
        ).pack(anchor="w", padx=PADDING_M, pady=(PADDING_M, 4))

        self.theme_var = ctk.StringVar(value=get_theme())
        theme_frame = ctk.CTkFrame(card, fg_color="transparent")
        theme_frame.pack(fill="x", padx=PADDING_M, pady=(0, PADDING_M))

        ctk.CTkRadioButton(
            theme_frame, text="☀️ Claro", variable=self.theme_var, value="light",
            font=ctk.CTkFont(size=FONT_SIZE_S),
            command=self._change_theme,
        ).pack(side="left", padx=(0, PADDING_M))

        ctk.CTkRadioButton(
            theme_frame, text="🌙 Oscuro", variable=self.theme_var, value="dark",
            font=ctk.CTkFont(size=FONT_SIZE_S),
            command=self._change_theme,
        ).pack(side="left")

        # ── Fondo decorativo ──
        card_bg = ctk.CTkFrame(self, corner_radius=CORNER_RADIUS, border_width=1)
        card_bg.pack(fill="x", padx=PADDING_XL, pady=(0, PADDING_M))

        ctk.CTkLabel(
            card_bg, text="🖼️ Fondo decorativo",
            font=ctk.CTkFont(size=FONT_SIZE_M, weight="bold"),
        ).pack(anchor="w", padx=PADDING_M, pady=(PADDING_M, 4))

        ctk.CTkLabel(
            card_bg,
            text="Muestra una imagen decorativa sutil de fondo (opacidad 7%).\n"
                  "No afecta al rendimiento ni a la legibilidad.",
            font=ctk.CTkFont(size=FONT_SIZE_S),
            text_color=("gray50", "gray60"),
            justify="left",
        ).pack(anchor="w", padx=PADDING_M, pady=(0, 4))

        bg_enabled = get_config("bg_enabled", "1") == "1"
        self.bg_var = ctk.BooleanVar(value=bg_enabled)

        ctk.CTkSwitch(
            card_bg,
            text="Activar fondo decorativo",
            variable=self.bg_var,
            font=ctk.CTkFont(size=FONT_SIZE_S),
            command=self._toggle_bg,
        ).pack(anchor="w", padx=PADDING_M, pady=(0, PADDING_M))

        # ── About ──
        card2 = ctk.CTkFrame(self, corner_radius=CORNER_RADIUS, border_width=1)
        card2.pack(fill="x", padx=PADDING_XL, pady=(0, PADDING_M))

        ctk.CTkLabel(
            card2, text="ℹ️ Acerca de Promptercillos",
            font=ctk.CTkFont(size=FONT_SIZE_M, weight="bold"),
        ).pack(anchor="w", padx=PADDING_M, pady=(PADDING_M, 4))

        about_text = (
            "Promptercillos v1.0\n\n"
            "Implementa el Método Copiloto para generar prompts profesionales "
            "para cualquier inteligencia artificial.\n\n"
            "⚡ Modo offline: genera prompts sin conexión.\n"
            "🔌 Modo API: conecta cualquier proveedor compatible con OpenAI.\n"
            "📋 Historial local con SQLite.\n"
            "🖼️ Fondo decorativo personalizable.\n\n"
            "Hecho con Python + CustomTkinter."
        )
        ctk.CTkLabel(
            card2, text=about_text, font=ctk.CTkFont(size=FONT_SIZE_S),
            text_color=("gray50", "gray60"), justify="left", wraplength=500,
        ).pack(anchor="w", padx=PADDING_M, pady=(0, PADDING_M))

    def _change_theme(self):
        theme = self.theme_var.get()
        set_theme(theme)
        self.theme_callback(theme)

    def _toggle_bg(self):
        if self.bg_toggle_callback:
            self.bg_toggle_callback(self.bg_var.get())
