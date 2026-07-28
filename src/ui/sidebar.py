"""
Panel lateral de navegación — estilo Notion.
"""

import customtkinter as ctk
from src.ui.theme import (
    CLARO, OSCURO, get_colors,
    SIDEBAR_WIDTH, SIDEBAR_COLLAPSED,
    PADDING_M, PADDING_S, FONT_SIZE_S, CORNER_RADIUS,
)


class Sidebar(ctk.CTkFrame):
    """Sidebar con navegación, colapsable."""

    def __init__(self, parent, navigate_callback, toggle_theme_callback):
        super().__init__(parent, width=SIDEBAR_WIDTH, corner_radius=0)
        self.navigate = navigate_callback
        self.toggle_theme = toggle_theme_callback
        self.collapsed = False
        self.nav_buttons = {}
        self._current_theme = "dark"

        # ── Contenedor interno ──
        self.inner = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.inner.pack(fill="both", expand=True, padx=0, pady=0)

        # ── Logo / Título ──
        self.logo_frame = ctk.CTkFrame(self.inner, fg_color="transparent")
        self.logo_frame.pack(fill="x", padx=PADDING_M, pady=(PADDING_M, PADDING_S))

        self.logo_label = ctk.CTkLabel(
            self.logo_frame,
            text="⚡ Promptercillos",
            font=ctk.CTkFont(size=18, weight="bold"),
        )
        self.logo_label.pack(side="left", padx=(4, 0))

        # ── Separador ──
        self.sep1 = ctk.CTkFrame(self.inner, height=1)
        self.sep1.pack(fill="x", padx=PADDING_M, pady=(4, 8))

        # ── Botones de navegación ──
        nav_items = [
            ("🏠", "Inicio", "home"),
            ("📝", "Crear App", "app"),
            ("🔬", "Investigación", "research"),
            ("🤖", "Asistente", "assistant"),
            ("🔌", "API", "api"),
            ("📋", "Historial", "history"),
            ("⚙️", "Ajustes", "settings"),
        ]

        for icon, text, key in nav_items:
            btn = ctk.CTkButton(
                self.inner,
                text=f"  {icon}  {text}",
                anchor="w",
                corner_radius=CORNER_RADIUS,
                height=36,
                font=ctk.CTkFont(size=FONT_SIZE_S),
                command=lambda k=key: self.navigate(k),
            )
            btn.pack(fill="x", padx=PADDING_S, pady=2)
            self.nav_buttons[key] = btn

        # ── Espacio flexible ──
        spacer = ctk.CTkFrame(self.inner, fg_color="transparent")
        spacer.pack(fill="both", expand=True)

        # ── Botón colapsar ──
        self.collapse_btn = ctk.CTkButton(
            self.inner,
            text="◀",
            width=30,
            height=30,
            corner_radius=CORNER_RADIUS,
            font=ctk.CTkFont(size=12),
            command=self._toggle_collapse,
        )
        self.collapse_btn.pack(side="bottom", anchor="w", padx=PADDING_M, pady=PADDING_S)

        # Aplicar tema inicial
        self.apply_theme("dark")

    def apply_theme(self, theme: str):
        """Aplica colores del tema a todos los widgets del sidebar."""
        self._current_theme = theme
        c = get_colors(theme)

        # Fondo del sidebar
        self.configure(fg_color=c["bg_sidebar"])
        self.sep1.configure(fg_color=c["sidebar_sep"])

        # Logo
        self.logo_label.configure(text_color=c["sidebar_text"])

        # Botones de navegación
        for btn in self.nav_buttons.values():
            btn.configure(
                fg_color="transparent",
                text_color=c["btn_text"],
                hover_color=c["btn_hover"],
            )

        # Botón colapsar
        self.collapse_btn.configure(
            fg_color="transparent",
            text_color=c["texto_secundario"],
            hover_color=c["btn_hover"],
        )

    def _toggle_collapse(self):
        self.collapsed = not self.collapsed
        w = SIDEBAR_COLLAPSED if self.collapsed else SIDEBAR_WIDTH
        self.configure(width=w)
        self.collapse_btn.configure(text="▶" if self.collapsed else "◀")

    def highlight(self, key: str):
        """Resalta el botón activo."""
        c = get_colors(self._current_theme)
        for k, btn in self.nav_buttons.items():
            if k == key:
                btn.configure(
                    fg_color=c["btn_active"],
                    text_color=c["btn_text"],
                )
            else:
                btn.configure(
                    fg_color="transparent",
                    text_color=c["btn_text"],
                )
