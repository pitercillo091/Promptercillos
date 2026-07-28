"""
Plantilla 1: Crear Aplicación/Herramienta — formulario guiado 5 pasos.
"""

import customtkinter as ctk
from src.ui.theme import (
    PADDING_XL, PADDING_M, PADDING_S, CORNER_RADIUS,
    FONT_SIZE_L, FONT_SIZE_S, FONT_SIZE_M,
)


class AppTemplateScreen(ctk.CTkFrame):
    """Formulario guiado para crear prompt de aplicación."""

    def __init__(self, parent, on_generate_callback):
        super().__init__(parent, corner_radius=0, fg_color="transparent")
        self.on_generate = on_generate_callback

        # ── Scroll ──
        self.scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll.pack(fill="both", expand=True)

        # ── Título ──
        ctk.CTkLabel(
            self.scroll,
            text="🚀 Crear Aplicación / Herramienta",
            font=ctk.CTkFont(size=FONT_SIZE_L, weight="bold"),
        ).pack(anchor="w", padx=PADDING_XL, pady=(PADDING_XL, 4))

        ctk.CTkLabel(
            self.scroll,
            text="Responde estas preguntas y genera un prompt listo para cualquier IA.",
            font=ctk.CTkFont(size=FONT_SIZE_S),
            text_color=("gray50", "gray60"),
        ).pack(anchor="w", padx=PADDING_XL, pady=(0, PADDING_M))

        # ── Campos ──
        self.fields = {}
        self._add_field("que_crear", "Paso 1 — ¿Qué quieres crear?", "Describe la aplicación o herramienta que necesitas.", multiline=False)
        self._add_field("problema", "Paso 2 — ¿Qué problema resuelve?", "Explica el problema que soluciona o la necesidad que cubre.", multiline=False)
        self._add_field("usuario", "Paso 3 — ¿Quién lo usará?", "Describe al usuario final (perfil técnico, conocimientos previos, etc.).", multiline=False)
        self._add_field("funciones", "Paso 4 — ¿Qué funciones necesitas?", "Lista las funcionalidades principales, una por línea.", multiline=True)
        self._add_field("condiciones", "Paso 5 — ¿Condiciones o preferencias?", "Tecnologías preferidas, restricciones de tiempo, presupuesto, etc.", multiline=False)
        self._add_field("rol", "Rol del experto (opcional)", "Ej: desarrollador de software senior, arquitecto cloud...", multiline=False)
        self._add_field("rules", "Restricciones adicionales (opcional)", "Reglas extra que quieras incluir en el prompt.", multiline=True)

        # ── Botón generar ──
        btn_frame = ctk.CTkFrame(self.scroll, fg_color="transparent")
        btn_frame.pack(fill="x", padx=PADDING_XL, pady=(PADDING_M, PADDING_XL))

        ctk.CTkButton(
            btn_frame,
            text="✨ Generar Prompt",
            fg_color="#5B5BD6",
            hover_color="#4A4AC0",
            corner_radius=CORNER_RADIUS,
            height=40,
            font=ctk.CTkFont(size=FONT_SIZE_M, weight="bold"),
            command=self._generate,
        ).pack(side="left")

    def _add_field(self, key: str, title: str, placeholder: str, multiline: bool = False):
        """Añade un campo al formulario."""
        # Label
        lbl = ctk.CTkLabel(
            self.scroll,
            text=title,
            font=ctk.CTkFont(size=FONT_SIZE_S, weight="bold"),
        )
        lbl.pack(anchor="w", padx=PADDING_XL, pady=(PADDING_M, 2))

        # Input
        if multiline:
            widget = ctk.CTkTextbox(
                self.scroll,
                height=100,
                corner_radius=CORNER_RADIUS,
                border_width=1,
                font=ctk.CTkFont(size=FONT_SIZE_S),
            )
            widget.pack(fill="x", padx=PADDING_XL, pady=(0, 4))
            if placeholder:
                widget.insert("1.0", placeholder)
                widget.configure(text_color=("gray50", "gray60"))
                widget.bind("<FocusIn>", lambda e, w=widget, p=placeholder: self._clear_placeholder(w, p))
                widget.bind("<FocusOut>", lambda e, w=widget, p=placeholder: self._restore_placeholder(w, p))
        else:
            widget = ctk.CTkEntry(
                self.scroll,
                height=38,
                corner_radius=CORNER_RADIUS,
                border_width=1,
                font=ctk.CTkFont(size=FONT_SIZE_S),
                placeholder_text=placeholder,
            )
            widget.pack(fill="x", padx=PADDING_XL, pady=(0, 4))

        self.fields[key] = widget

    def _clear_placeholder(self, widget, placeholder):
        if widget.get("1.0", "end-1c") == placeholder:
            widget.delete("1.0", "end")
            widget.configure(text_color=("black", "white"))

    def _restore_placeholder(self, widget, placeholder):
        if not widget.get("1.0", "end-1c").strip():
            widget.insert("1.0", placeholder)
            widget.configure(text_color=("gray50", "gray60"))

    def _get_value(self, widget) -> str:
        """Obtiene el valor de un widget (Entry o Textbox)."""
        if isinstance(widget, ctk.CTkTextbox):
            val = widget.get("1.0", "end-1c").strip()
            ph = widget.cget("fg_color")  # no, revisemos placeholder
            return val
        return widget.get().strip()

    def get_responses(self) -> dict:
        """Obtiene todas las respuestas del formulario."""
        return {k: self._get_value(v) for k, v in self.fields.items()}

    def _generate(self):
        """Llama al callback con los datos del formulario."""
        data = {
            "plantilla": "app",
            "respuestas": self.get_responses(),
        }
        self.on_generate(data)

    def clear(self):
        """Limpia todos los campos."""
        for widget in self.fields.values():
            if isinstance(widget, ctk.CTkTextbox):
                widget.delete("1.0", "end")
            else:
                widget.delete(0, "end")
