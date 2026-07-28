"""
Plantilla 3: Asistente Personalizado — formulario guiado 7 pasos.
"""

import customtkinter as ctk
from src.ui.theme import (
    PADDING_XL, PADDING_M, PADDING_S, CORNER_RADIUS,
    FONT_SIZE_L, FONT_SIZE_S, FONT_SIZE_M,
)


class AssistantTemplateScreen(ctk.CTkFrame):
    """Formulario guiado para crear prompt de asistente personalizado."""

    def __init__(self, parent, on_generate_callback):
        super().__init__(parent, corner_radius=0, fg_color="transparent")
        self.on_generate = on_generate_callback

        self.scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll.pack(fill="both", expand=True)

        ctk.CTkLabel(
            self.scroll,
            text="🤖 Asistente Personalizado",
            font=ctk.CTkFont(size=FONT_SIZE_L, weight="bold"),
        ).pack(anchor="w", padx=PADDING_XL, pady=(PADDING_XL, 4))

        ctk.CTkLabel(
            self.scroll,
            text="Crea un asistente IA con personalidad, conocimientos y reglas a tu medida.",
            font=ctk.CTkFont(size=FONT_SIZE_S),
            text_color=("gray50", "gray60"),
        ).pack(anchor="w", padx=PADDING_XL, pady=(0, PADDING_M))

        self.fields = {}
        self._add_field("personalidad", "Paso 1 — ¿En qué debe ayudar?", "¿Cuál es el propósito principal del asistente?", multiline=False)
        self._add_field("quien_usuario", "Paso 2 — ¿Quién es el usuario?", "Describe a la persona que interactuará con el asistente.", multiline=False)
        self._add_field("personalidad_estilo", "Paso 3 — ¿Qué personalidad/estilo?", "Formal, informal, técnico, divulgativo, motivador...", multiline=False)
        self._add_field("conocimiento", "Paso 4 — ¿Qué debe conocer?", "Áreas de conocimiento, herramientas, contextos que debe dominar.", multiline=True)
        self._add_field("siempre", "Paso 5 — ¿Qué debe hacer SIEMPRE?", "Reglas de comportamiento obligatorias.", multiline=True)
        self._add_field("nunca", "Paso 6 — ¿Qué debe EVITAR?", "Lo que NUNCA debe hacer bajo ninguna circunstancia.", multiline=True)
        self._add_field("cuando_no_sepa", "Paso 7 — ¿Qué hacer cuando no sepa?", "Ej: 'Di que no lo sabes y ofrece buscar información actualizada.'", multiline=False)
        self._add_field("rol", "Nombre del rol (opcional)", "Ej: 'asesor financiero', 'coach de productividad'...", multiline=False)
        self._add_field("rules", "Restricciones adicionales (opcional)", "", multiline=True)

        # Botón
        btn_frame = ctk.CTkFrame(self.scroll, fg_color="transparent")
        btn_frame.pack(fill="x", padx=PADDING_XL, pady=(PADDING_M, PADDING_XL))

        ctk.CTkButton(
            btn_frame,
            text="✨ Generar Prompt",
            fg_color="#E07B3C",
            hover_color="#C56A30",
            corner_radius=CORNER_RADIUS,
            height=40,
            font=ctk.CTkFont(size=FONT_SIZE_M, weight="bold"),
            command=self._generate,
        ).pack(side="left")

    def _add_field(self, key: str, title: str, placeholder: str, multiline: bool = False):
        ctk.CTkLabel(
            self.scroll, text=title, font=ctk.CTkFont(size=FONT_SIZE_S, weight="bold"),
        ).pack(anchor="w", padx=PADDING_XL, pady=(PADDING_M, 2))

        if multiline:
            widget = ctk.CTkTextbox(self.scroll, height=90, corner_radius=CORNER_RADIUS,
                                    border_width=1, font=ctk.CTkFont(size=FONT_SIZE_S))
            widget.pack(fill="x", padx=PADDING_XL, pady=(0, 4))
            if placeholder:
                widget.insert("1.0", placeholder)
                widget.configure(text_color=("gray50", "gray60"))
                widget.bind("<FocusIn>", lambda e, w=widget, p=placeholder: self._clear_ph(w, p))
                widget.bind("<FocusOut>", lambda e, w=widget, p=placeholder: self._restore_ph(w, p))
        else:
            widget = ctk.CTkEntry(self.scroll, height=38, corner_radius=CORNER_RADIUS,
                                  border_width=1, font=ctk.CTkFont(size=FONT_SIZE_S),
                                  placeholder_text=placeholder)
            widget.pack(fill="x", padx=PADDING_XL, pady=(0, 4))
        self.fields[key] = widget

    def _clear_ph(self, widget, ph):
        if widget.get("1.0", "end-1c") == ph:
            widget.delete("1.0", "end")
            widget.configure(text_color=("black", "white"))

    def _restore_ph(self, widget, ph):
        if not widget.get("1.0", "end-1c").strip():
            widget.insert("1.0", ph)
            widget.configure(text_color=("gray50", "gray60"))

    def _get_val(self, widget) -> str:
        if isinstance(widget, ctk.CTkTextbox):
            return widget.get("1.0", "end-1c").strip()
        return widget.get().strip()

    def get_responses(self) -> dict:
        return {k: self._get_val(v) for k, v in self.fields.items()}

    def _generate(self):
        data = {"plantilla": "assistant", "respuestas": self.get_responses()}
        self.on_generate(data)

    def clear(self):
        for widget in self.fields.values():
            if isinstance(widget, ctk.CTkTextbox):
                widget.delete("1.0", "end")
            else:
                widget.delete(0, "end")
