"""
Pantalla de Historial — lista de prompts generados, búsqueda, filtros.
"""

import customtkinter as ctk
from src.ui.theme import (
    PADDING_XL, PADDING_M, PADDING_S, CORNER_RADIUS,
    FONT_SIZE_L, FONT_SIZE_S, FONT_SIZE_M, FONT_SIZE_XS,
)
from src.core.history_manager import get_prompts, delete_prompt, export_history
import tkinter.messagebox as mb

try:
    import pyperclip
    HAS_PYPERCLIP = True
except ImportError:
    HAS_PYPERCLIP = False


class HistoryScreen(ctk.CTkFrame):
    """Historial de prompts generados."""

    def __init__(self, parent, on_load_prompt=None):
        super().__init__(parent, corner_radius=0, fg_color="transparent")
        self.on_load_prompt = on_load_prompt

        # ── Header ──
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=PADDING_XL, pady=(PADDING_XL, PADDING_S))

        ctk.CTkLabel(
            header, text="📋 Historial",
            font=ctk.CTkFont(size=FONT_SIZE_L, weight="bold"),
        ).pack(side="left")

        # Botón exportar
        ctk.CTkButton(
            header, text="📥 Exportar JSON", fg_color="gray50", hover_color="gray45",
            corner_radius=CORNER_RADIUS, height=30,
            font=ctk.CTkFont(size=FONT_SIZE_XS),
            command=self._export,
        ).pack(side="right", padx=(PADDING_S, 0))

        # ── Búsqueda y filtro ──
        filter_frame = ctk.CTkFrame(self, fg_color="transparent")
        filter_frame.pack(fill="x", padx=PADDING_XL, pady=(0, PADDING_S))

        self.search_entry = ctk.CTkEntry(
            filter_frame, height=34, corner_radius=CORNER_RADIUS,
            border_width=1, font=ctk.CTkFont(size=FONT_SIZE_S),
            placeholder_text="🔍 Buscar en prompts...",
        )
        self.search_entry.pack(side="left", fill="x", expand=True, padx=(0, PADDING_S))
        self.search_entry.bind("<Return>", lambda e: self._refresh())

        self.filter_var = ctk.StringVar(value="todas")
        ctk.CTkOptionMenu(
            filter_frame, values=["todas", "app", "research", "assistant"],
            variable=self.filter_var, width=130, height=34,
            corner_radius=CORNER_RADIUS, font=ctk.CTkFont(size=FONT_SIZE_S),
            command=lambda _: self._refresh(),
        ).pack(side="right")

        ctk.CTkButton(
            filter_frame, text="🔍", width=34, height=34,
            corner_radius=CORNER_RADIUS, fg_color="#5B5BD6", hover_color="#4A4AC0",
            command=self._refresh,
        ).pack(side="right", padx=(0, PADDING_S))

        # ── Lista scrollable ──
        self.list_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.list_frame.pack(fill="both", expand=True, padx=PADDING_XL, pady=(0, PADDING_XL))

        self._refresh()

    def _refresh(self):
        for w in self.list_frame.winfo_children():
            w.destroy()

        plantilla = None if self.filter_var.get() == "todas" else self.filter_var.get()
        query = self.search_entry.get().strip() or None

        prompts = get_prompts(plantilla=plantilla, query=query, limit=200)

        if not prompts:
            ctk.CTkLabel(
                self.list_frame,
                text="No hay prompts guardados todavía.\nVe a una plantilla y genera tu primer prompt ✨",
                font=ctk.CTkFont(size=FONT_SIZE_S),
                text_color=("gray50", "gray60"),
                justify="center",
            ).pack(expand=True, pady=PADDING_XL)
            return

        plant_names = {"app": "🚀 App", "research": "🔬 Investigación", "assistant": "🤖 Asistente"}

        for p in prompts:
            item = ctk.CTkFrame(self.list_frame, corner_radius=CORNER_RADIUS, border_width=1)
            item.pack(fill="x", pady=(0, PADDING_S))

            # Info
            info = ctk.CTkFrame(item, fg_color="transparent")
            info.pack(fill="x", padx=PADDING_M, pady=(PADDING_S, 0))

            plant_name = plant_names.get(p["plantilla"], p["plantilla"])
            ctk.CTkLabel(
                info, text=f"{plant_name}  •  {p['fecha']}",
                font=ctk.CTkFont(size=FONT_SIZE_XS),
                text_color=("gray50", "gray60"),
            ).pack(side="left")

            # Preview
            preview = p["prompt_completo"][:120].replace("\n", " ")
            ctk.CTkLabel(
                item, text=preview + ("..." if len(p["prompt_completo"]) > 120 else ""),
                font=ctk.CTkFont(size=FONT_SIZE_S),
                anchor="w", wraplength=600,
            ).pack(fill="x", padx=PADDING_M, pady=(2, PADDING_S))

            # Botones
            btns = ctk.CTkFrame(item, fg_color="transparent")
            btns.pack(fill="x", padx=PADDING_M, pady=(0, PADDING_S))

            ctk.CTkButton(
                btns, text="📋 Copiar", width=70, height=26,
                fg_color="transparent", hover_color=("gray85", "gray25"),
                corner_radius=6, font=ctk.CTkFont(size=FONT_SIZE_XS),
                command=lambda txt=p["prompt_completo"]: self._copy(txt),
            ).pack(side="left", padx=(0, 4))

            if self.on_load_prompt:
                ctk.CTkButton(
                    btns, text="📤 Enviar a IA", width=80, height=26,
                    fg_color="transparent", hover_color=("gray85", "gray25"),
                    corner_radius=6, font=ctk.CTkFont(size=FONT_SIZE_XS),
                    command=lambda txt=p["prompt_completo"]: self.on_load_prompt(txt),
                ).pack(side="left", padx=(0, 4))

            ctk.CTkButton(
                btns, text="🗑", width=26, height=26,
                fg_color="transparent", hover_color=("#FEE", "#422"),
                corner_radius=6, font=ctk.CTkFont(size=12),
                command=lambda pid=p["id"]: self._delete(pid),
            ).pack(side="right")

    def _copy(self, text: str):
        if HAS_PYPERCLIP:
            pyperclip.copy(text)
        else:
            self.clipboard_clear()
            self.clipboard_append(text)
        mb.showinfo("Copiado", "Prompt copiado al portapapeles ✅")

    def _delete(self, prompt_id: int):
        if mb.askyesno("Eliminar", "¿Eliminar este prompt del historial?"):
            delete_prompt(prompt_id)
            self._refresh()

    def _export(self):
        from tkinter import filedialog
        import os

        path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON", "*.json")],
            initialfile="promptercillos_historial.json",
            title="Exportar historial",
        )
        if path:
            count = export_history(path)
            mb.showinfo("Exportado", f"{count} prompts exportados a:\n{path}")

    def refresh(self):
        self._refresh()
