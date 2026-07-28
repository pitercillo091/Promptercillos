"""
Panel de chat con IA — envía prompts y muestra respuestas.
"""

import customtkinter as ctk
from src.ui.theme import (
    PADDING_XL, PADDING_M, PADDING_S, CORNER_RADIUS,
    FONT_SIZE_L, FONT_SIZE_S, FONT_SIZE_M, FONT_SIZE_XS,
)
from src.core.config import get_db
from src.core.api_client import send_prompt
import threading


class ApiChatScreen(ctk.CTkFrame):
    """Chat integrado para enviar prompts a cualquier API."""

    def __init__(self, parent):
        super().__init__(parent, corner_radius=0, fg_color="transparent")

        ctk.CTkLabel(
            self, text="💬 Chat con IA",
            font=ctk.CTkFont(size=FONT_SIZE_L, weight="bold"),
        ).pack(anchor="w", padx=PADDING_XL, pady=(PADDING_XL, 8))

        # ── Área de chat ──
        self.chat_area = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.chat_area.pack(fill="both", expand=True, padx=PADDING_XL, pady=(0, PADDING_S))

        self._add_system_message(
            "Envía un prompt generado desde las plantillas o escribe directamente.\n"
            "Asegúrate de tener una API configurada en la pestaña 🔌 API."
        )

        # ── Barra inferior ──
        input_frame = ctk.CTkFrame(self, fg_color="transparent")
        input_frame.pack(fill="x", padx=PADDING_XL, pady=(0, PADDING_XL))

        self.input_box = ctk.CTkTextbox(
            input_frame, height=80, corner_radius=CORNER_RADIUS,
            border_width=1, font=ctk.CTkFont(size=FONT_SIZE_S),
        )
        self.input_box.pack(fill="x", pady=(0, PADDING_S))

        send_frame = ctk.CTkFrame(input_frame, fg_color="transparent")
        send_frame.pack(fill="x")

        self.status_label = ctk.CTkLabel(
            send_frame, text="", font=ctk.CTkFont(size=FONT_SIZE_XS),
            text_color=("gray50", "gray60"),
        )
        self.status_label.pack(side="left")

        ctk.CTkButton(
            send_frame, text="📤 Enviar", fg_color="#5B5BD6", hover_color="#4A4AC0",
            corner_radius=CORNER_RADIUS, height=34,
            font=ctk.CTkFont(size=FONT_SIZE_S),
            command=self._send,
        ).pack(side="right")

    def _add_system_message(self, text: str):
        frame = ctk.CTkFrame(self.chat_area, fg_color="transparent")
        frame.pack(fill="x", pady=(0, PADDING_M))

        ctk.CTkLabel(
            frame, text=text, font=ctk.CTkFont(size=FONT_SIZE_S),
            text_color=("gray50", "gray60"), wraplength=600, justify="left",
        ).pack(anchor="w", padx=PADDING_S, pady=PADDING_S)

    def _add_user_message(self, text: str):
        frame = ctk.CTkFrame(
            self.chat_area, fg_color=("#E8E8FF", "#2A2A3E"),
            corner_radius=CORNER_RADIUS,
        )
        frame.pack(fill="x", pady=(PADDING_S, 0), anchor="e")

        ctk.CTkLabel(
            frame, text="👤 Tú", font=ctk.CTkFont(size=FONT_SIZE_XS, weight="bold"),
        ).pack(anchor="w", padx=PADDING_S, pady=(PADDING_S, 0))

        ctk.CTkLabel(
            frame, text=text[:2000], font=ctk.CTkFont(size=FONT_SIZE_S),
            wraplength=550, justify="left",
        ).pack(anchor="w", padx=PADDING_S, pady=PADDING_S)

    def _add_ai_message(self, text: str):
        frame = ctk.CTkFrame(
            self.chat_area, fg_color=("#F7F7F8", "#232323"),
            corner_radius=CORNER_RADIUS,
        )
        frame.pack(fill="x", pady=(PADDING_S, 0), anchor="w")

        ctk.CTkLabel(
            frame, text="🤖 IA", font=ctk.CTkFont(size=FONT_SIZE_XS, weight="bold"),
        ).pack(anchor="w", padx=PADDING_S, pady=(PADDING_S, 0))

        ctk.CTkLabel(
            frame, text=text[:3000], font=ctk.CTkFont(size=FONT_SIZE_S),
            wraplength=550, justify="left",
        ).pack(anchor="w", padx=PADDING_S, pady=PADDING_S)

    def _get_default_api(self) -> dict | None:
        conn = get_db()
        row = conn.execute(
            "SELECT * FROM api_configs WHERE is_default = 1 LIMIT 1"
        ).fetchone()
        conn.close()
        return dict(row) if row else None

    def _send(self):
        text = self.input_box.get("1.0", "end-1c").strip()
        if not text:
            return

        api = self._get_default_api()
        if not api:
            self.status_label.configure(
                text="❌ No hay API configurada. Ve a 🔌 API para configurar una.",
                text_color="#FF6369",
            )
            return

        self._add_user_message(text)
        self.input_box.delete("1.0", "end")
        self.status_label.configure(text="⏳ Enviando...", text_color="gray60")

        # Enviar en thread para no bloquear UI
        def _do_send():
            result = send_prompt(
                api["endpoint"], api["api_key"], api["model"],
                system_prompt=text,
            )
            self.after(0, lambda: self._handle_response(result))

        threading.Thread(target=_do_send, daemon=True).start()

    def _handle_response(self, result: dict):
        if result["ok"]:
            self._add_ai_message(result["response"])
            self.status_label.configure(text="✅ Listo", text_color="#3DD68C")
        else:
            self._add_ai_message(f"❌ Error: {result['error']}")
            self.status_label.configure(text="❌ Error en la conexión", text_color="#FF6369")

    def set_prompt(self, text: str):
        """Carga un prompt en el input para enviar."""
        self.input_box.delete("1.0", "end")
        self.input_box.insert("1.0", text)
