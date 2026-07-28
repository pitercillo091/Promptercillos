"""
Pantalla de configuración de APIs — múltiples perfiles.
"""

import customtkinter as ctk
from src.ui.theme import (
    PADDING_XL, PADDING_M, PADDING_S, CORNER_RADIUS,
    FONT_SIZE_L, FONT_SIZE_S, FONT_SIZE_M,
)
from src.core.config import get_db
from src.core.api_client import test_connection


class ApiConfigScreen(ctk.CTkFrame):
    """Configuración de conexiones a APIs."""

    def __init__(self, parent):
        super().__init__(parent, corner_radius=0, fg_color="transparent")

        self.scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll.pack(fill="both", expand=True)

        ctk.CTkLabel(
            self.scroll,
            text="🔌 Configuración de APIs",
            font=ctk.CTkFont(size=FONT_SIZE_L, weight="bold"),
        ).pack(anchor="w", padx=PADDING_XL, pady=(PADDING_XL, 4))

        ctk.CTkLabel(
            self.scroll,
            text="Conecta cualquier API compatible con OpenAI (OpenAI, Ollama, Groq, xAI, Anthropic vía proxy...).",
            font=ctk.CTkFont(size=FONT_SIZE_S),
            text_color=("gray50", "gray60"),
        ).pack(anchor="w", padx=PADDING_XL, pady=(0, PADDING_M))

        # ── Formulario nueva API ──
        form_frame = ctk.CTkFrame(self.scroll, corner_radius=CORNER_RADIUS, border_width=1)
        form_frame.pack(fill="x", padx=PADDING_XL, pady=(0, PADDING_M))

        ctk.CTkLabel(
            form_frame, text="Nueva conexión",
            font=ctk.CTkFont(size=FONT_SIZE_M, weight="bold"),
        ).pack(anchor="w", padx=PADDING_M, pady=(PADDING_M, 4))

        campos = [
            ("name", "Nombre del proveedor", "ej: OpenAI, Ollama local, Groq..."),
            ("endpoint", "Endpoint URL", "ej: https://api.openai.com/v1"),
            ("api_key", "API Key", "Tu clave API"),
            ("model", "Modelo", "ej: gpt-4o, claude-sonnet-4, qwen2.5:7b"),
        ]

        self.form_fields = {}
        for key, label, placeholder in campos:
            ctk.CTkLabel(form_frame, text=label, font=ctk.CTkFont(size=FONT_SIZE_S)).pack(
                anchor="w", padx=PADDING_M, pady=(PADDING_S, 0))

            if key == "api_key":
                # Frame para key + toggle
                key_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
                key_frame.pack(fill="x", padx=PADDING_M, pady=(0, PADDING_S))

                entry = ctk.CTkEntry(key_frame, height=36, corner_radius=CORNER_RADIUS,
                                     border_width=1, font=ctk.CTkFont(size=FONT_SIZE_S),
                                     placeholder_text=placeholder, show="*")
                entry.pack(side="left", fill="x", expand=True, padx=(0, PADDING_S))

                show_var = ctk.BooleanVar(value=False)
                self.form_fields["api_key_show"] = show_var

                ctk.CTkCheckBox(
                    key_frame, text="👁", variable=show_var, width=40,
                    command=lambda: entry.configure(show="" if show_var.get() else "*"),
                ).pack(side="right")
                self.form_fields["api_key_entry"] = entry
            else:
                entry = ctk.CTkEntry(form_frame, height=36, corner_radius=CORNER_RADIUS,
                                     border_width=1, font=ctk.CTkFont(size=FONT_SIZE_S),
                                     placeholder_text=placeholder)
                entry.pack(fill="x", padx=PADDING_M, pady=(0, PADDING_S))
                self.form_fields[key] = entry

        # Botones
        btns = ctk.CTkFrame(form_frame, fg_color="transparent")
        btns.pack(fill="x", padx=PADDING_M, pady=(0, PADDING_M))

        ctk.CTkButton(
            btns, text="🧪 Probar conexión", fg_color="gray50", hover_color="gray45",
            corner_radius=CORNER_RADIUS, height=34, font=ctk.CTkFont(size=FONT_SIZE_S),
            command=self._test_connection,
        ).pack(side="left", padx=(0, PADDING_S))

        ctk.CTkButton(
            btns, text="💾 Guardar", fg_color="#5B5BD6", hover_color="#4A4AC0",
            corner_radius=CORNER_RADIUS, height=34, font=ctk.CTkFont(size=FONT_SIZE_S),
            command=self._save_config,
        ).pack(side="left")

        self.status_label = ctk.CTkLabel(
            btns, text="", font=ctk.CTkFont(size=FONT_SIZE_S),
        )
        self.status_label.pack(side="left", padx=PADDING_M)

        # ── Lista de APIs guardadas ──
        ctk.CTkLabel(
            self.scroll, text="Conexiones guardadas",
            font=ctk.CTkFont(size=FONT_SIZE_M, weight="bold"),
        ).pack(anchor="w", padx=PADDING_XL, pady=(PADDING_M, 4))

        self.api_list_frame = ctk.CTkFrame(self.scroll, corner_radius=CORNER_RADIUS, border_width=1)
        self.api_list_frame.pack(fill="x", padx=PADDING_XL, pady=(0, PADDING_XL))

        self._refresh_api_list()

    def _test_connection(self):
        endpoint = self.form_fields["endpoint"].get().strip()
        key_entry = self.form_fields.get("api_key_entry")
        api_key = key_entry.get().strip() if key_entry else ""
        model = self.form_fields["model"].get().strip()

        if not all([endpoint, api_key, model]):
            self.status_label.configure(text="❌ Rellena todos los campos", text_color="#FF6369")
            return

        self.status_label.configure(text="⏳ Probando...", text_color="gray60")
        self.update_idletasks()

        result = test_connection(endpoint, api_key, model)
        if result["ok"]:
            self.status_label.configure(text=f"✅ Conectado: {result['response']}",
                                        text_color="#3DD68C")
        else:
            self.status_label.configure(text=f"❌ Error: {result['error'][:60]}",
                                        text_color="#FF6369")

    def _save_config(self):
        name = self.form_fields["name"].get().strip()
        endpoint = self.form_fields["endpoint"].get().strip()
        key_entry = self.form_fields.get("api_key_entry")
        api_key = key_entry.get().strip() if key_entry else ""
        model = self.form_fields["model"].get().strip()

        if not all([name, endpoint, api_key, model]):
            self.status_label.configure(text="❌ Rellena todos los campos", text_color="#FF6369")
            return

        conn = get_db()
        # Unset previous defaults
        conn.execute("UPDATE api_configs SET is_default = 0")
        conn.execute(
            "INSERT INTO api_configs (name, endpoint, api_key, model, is_default) VALUES (?, ?, ?, ?, 1)",
            (name, endpoint, api_key, model),
        )
        conn.commit()
        conn.close()

        self.status_label.configure(text="✅ Guardado como predeterminado", text_color="#3DD68C")
        self._refresh_api_list()

    def _refresh_api_list(self):
        for w in self.api_list_frame.winfo_children():
            w.destroy()

        conn = get_db()
        rows = conn.execute("SELECT * FROM api_configs ORDER BY is_default DESC, id DESC").fetchall()
        conn.close()

        if not rows:
            ctk.CTkLabel(
                self.api_list_frame, text="  No hay conexiones guardadas aún.",
                font=ctk.CTkFont(size=FONT_SIZE_S),
                text_color=("gray50", "gray60"),
            ).pack(anchor="w", padx=PADDING_M, pady=PADDING_M)
            return

        for row in rows:
            row_dict = dict(row)
            item = ctk.CTkFrame(self.api_list_frame, fg_color="transparent")
            item.pack(fill="x", padx=PADDING_M, pady=(PADDING_S, 0))

            star = "⭐ " if row_dict["is_default"] else "   "
            ctk.CTkLabel(
                item,
                text=f"{star}{row_dict['name']}  —  {row_dict['model']}  —  {row_dict['endpoint'][:40]}...",
                font=ctk.CTkFont(size=FONT_SIZE_S),
                anchor="w",
            ).pack(side="left", fill="x", expand=True)

            ctk.CTkButton(
                item, text="🗑", width=30, height=28,
                fg_color="transparent", hover_color=("#FEE", "#422"),
                corner_radius=6, font=ctk.CTkFont(size=12),
                command=lambda rid=row_dict["id"]: self._delete_config(rid),
            ).pack(side="right", padx=(4, 0))

            ctk.CTkButton(
                item, text="✅", width=30, height=28,
                fg_color="transparent", hover_color=("#EFE", "#243"),
                corner_radius=6, font=ctk.CTkFont(size=12),
                command=lambda rid=row_dict["id"]: self._set_default(rid),
            ).pack(side="right", padx=4)

    def _delete_config(self, config_id):
        conn = get_db()
        conn.execute("DELETE FROM api_configs WHERE id = ?", (config_id,))
        conn.commit()
        conn.close()
        self._refresh_api_list()

    def _set_default(self, config_id):
        conn = get_db()
        conn.execute("UPDATE api_configs SET is_default = 0")
        conn.execute("UPDATE api_configs SET is_default = 1 WHERE id = ?", (config_id,))
        conn.commit()
        conn.close()
        self._refresh_api_list()
