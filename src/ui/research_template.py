"""
Plantilla 2: Investigación Profunda — formulario guiado 5 pasos.
"""

import customtkinter as ctk
from src.ui.theme import (
    PADDING_XL, PADDING_M, PADDING_S, CORNER_RADIUS,
    FONT_SIZE_L, FONT_SIZE_S, FONT_SIZE_M,
)


class ResearchTemplateScreen(ctk.CTkFrame):
    """Formulario guiado para crear prompt de investigación."""

    def __init__(self, parent, on_generate_callback):
        super().__init__(parent, corner_radius=0, fg_color="transparent")
        self.on_generate = on_generate_callback

        self.scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll.pack(fill="both", expand=True)

        ctk.CTkLabel(
            self.scroll,
            text="🔬 Investigación Profunda",
            font=ctk.CTkFont(size=FONT_SIZE_L, weight="bold"),
        ).pack(anchor="w", padx=PADDING_XL, pady=(PADDING_XL, 4))

        ctk.CTkLabel(
            self.scroll,
            text="Investiga cualquier tema con rigor, separando hechos de opiniones.",
            font=ctk.CTkFont(size=FONT_SIZE_S),
            text_color=("gray50", "gray60"),
        ).pack(anchor="w", padx=PADDING_XL, pady=(0, PADDING_M))

        self.fields = {}
        self._add_field("tema", "Paso 1 — ¿Sobre qué tema?", "Describe el tema a investigar.", multiline=False)
        self._add_field("objetivo", "Paso 2 — ¿Cuál es tu objetivo?", "¿Qué quieres conseguir con esta investigación?", multiline=False)
        self._add_field("contexto_uso", "Paso 3 — ¿Contexto de uso?", "¿Para qué usarás los resultados? (decisión de negocio, estudio académico, etc.)", multiline=False)

        # ── Dimensiones (checkboxes) ──
        ctk.CTkLabel(
            self.scroll,
            text="Paso 4 — ¿Qué necesitas separar?",
            font=ctk.CTkFont(size=FONT_SIZE_S, weight="bold"),
        ).pack(anchor="w", padx=PADDING_XL, pady=(PADDING_M, 2))

        self.dim_vars = {}
        dims = [
            ("hechos", "Hechos / Datos objetivos"),
            ("opiniones", "Opiniones / Interpretaciones"),
            ("marketing", "Marketing / Exageraciones"),
            ("limitaciones", "Limitaciones / Desventajas"),
            ("riesgos", "Riesgos / Incertidumbres"),
            ("dudas", "Dudas / Preguntas abiertas"),
        ]
        dim_frame = ctk.CTkFrame(self.scroll, fg_color="transparent")
        dim_frame.pack(fill="x", padx=PADDING_XL, pady=(0, 8))

        for key, label in dims:
            var = ctk.BooleanVar(value=True)
            cb = ctk.CTkCheckBox(
                dim_frame,
                text=label,
                variable=var,
                font=ctk.CTkFont(size=FONT_SIZE_S),
                corner_radius=4,
            )
            cb.pack(anchor="w", pady=1)
            self.dim_vars[key] = var

        # ── Formato ──
        ctk.CTkLabel(
            self.scroll,
            text="Paso 5 — ¿Formato del resultado?",
            font=ctk.CTkFont(size=FONT_SIZE_S, weight="bold"),
        ).pack(anchor="w", padx=PADDING_XL, pady=(PADDING_M, 2))

        self.formato_var = ctk.StringVar(value="informe")
        formatos = ["informe", "comparativa", "briefing", "lista de conclusiones"]
        fmt_frame = ctk.CTkFrame(self.scroll, fg_color="transparent")
        fmt_frame.pack(fill="x", padx=PADDING_XL, pady=(0, 8))

        for fmt in formatos:
            ctk.CTkRadioButton(
                fmt_frame,
                text=fmt.capitalize(),
                variable=self.formato_var,
                value=fmt,
                font=ctk.CTkFont(size=FONT_SIZE_S),
            ).pack(anchor="w", pady=1)

        # ── Campos extra ──
        self._add_field("rol", "Rol del investigador (opcional)", "Ej: investigador científico, analista de negocios...", multiline=False)
        self._add_field("rules", "Restricciones adicionales (opcional)", "Reglas extra para el prompt.", multiline=True)

        # ── Botón ──
        btn_frame = ctk.CTkFrame(self.scroll, fg_color="transparent")
        btn_frame.pack(fill="x", padx=PADDING_XL, pady=(PADDING_M, PADDING_XL))

        ctk.CTkButton(
            btn_frame,
            text="✨ Generar Prompt",
            fg_color="#30A46C",
            hover_color="#258B58",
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
            widget = ctk.CTkTextbox(self.scroll, height=80, corner_radius=CORNER_RADIUS,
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
        # Construir dimensiones
        dims_activas = [k for k, v in self.dim_vars.items() if v.get()]
        dims_text = "\n".join([f"- {d}" for d in dims_activas]) if dims_activas else "- (sin separación)"

        data = {k: self._get_val(v) for k, v in self.fields.items()}
        data["dimensiones"] = dims_text
        data["formato"] = self.formato_var.get()
        return data

    def _generate(self):
        data = {"plantilla": "research", "respuestas": self.get_responses()}
        self.on_generate(data)

    def clear(self):
        for widget in self.fields.values():
            if isinstance(widget, ctk.CTkTextbox):
                widget.delete("1.0", "end")
            else:
                widget.delete(0, "end")
