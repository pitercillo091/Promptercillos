"""
Promptercillos — Generador de Prompts con el Método Copiloto.
App de escritorio con CustomTkinter, portable vía PyInstaller.
"""

import sys
import os

# Asegurar que src está en el path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import customtkinter as ctk
from PIL import Image, ImageEnhance
import io

from src.ui.theme import (
    CLARO, OSCURO, SIDEBAR_WIDTH, CORNER_RADIUS,
    PADDING_M, FONT_SIZE_M,
)
from src.ui.sidebar import Sidebar
from src.ui.home import HomeScreen
from src.ui.app_template import AppTemplateScreen
from src.ui.research_template import ResearchTemplateScreen
from src.ui.assistant_template import AssistantTemplateScreen
from src.ui.api_config import ApiConfigScreen
from src.ui.api_chat import ApiChatScreen
from src.ui.history import HistoryScreen
from src.ui.settings import SettingsScreen
from src.core.prompt_builder import build_prompt
from src.core.history_manager import save_prompt
from src.core.config import get_theme, set_theme, get_config, set_config
import tkinter.messagebox as mb


def _resource_path(relative_path: str) -> str:
    """Obtiene la ruta a un recurso, compatible con dev y PyInstaller."""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)


class PromptercillosApp:
    """Aplicación principal."""

    def __init__(self):
        self.window = ctk.CTk()
        self.window.title("Promptercillos — Método Copiloto")
        self.window.geometry("1100x700")
        self.window.minsize(900, 550)

        # Centrar ventana
        self.window.update_idletasks()
        sw = self.window.winfo_screenwidth()
        sh = self.window.winfo_screenheight()
        w = 1100
        h = 700
        x = (sw - w) // 2
        y = (sh - h) // 2
        self.window.geometry(f"{w}x{h}+{x}+{y}")

        # Tema inicial
        self.current_theme = get_theme()
        ctk.set_appearance_mode(self.current_theme)
        ctk.set_default_color_theme("blue")

        # ── Fondo decorativo ──
        self.bg_image_original = None
        self.bg_label = None
        self._load_background_image()

        # ── Layout principal ──
        self.main_container = ctk.CTkFrame(self.window, corner_radius=0, fg_color="transparent")
        self.main_container.pack(fill="both", expand=True)

        # Sidebar
        self.sidebar = Sidebar(
            self.main_container,
            navigate_callback=self.navigate,
            toggle_theme_callback=self.toggle_theme,
        )
        self.sidebar.pack(side="left", fill="y")

        # Separador vertical
        self.separator = ctk.CTkFrame(
            self.main_container, width=1, fg_color=("gray85", "gray25"),
        )
        self.separator.pack(side="left", fill="y")

        # Contenido
        self.content_area = ctk.CTkFrame(self.main_container, corner_radius=0, fg_color="transparent")
        self.content_area.pack(side="left", fill="both", expand=True)

        # ── Pantallas ──
        self.screens = {}
        self.current_screen = None

        # Pantalla de vista previa (overlay)
        self.preview_window = None

        # Crear pantallas
        self._create_screens()

        # Ir a inicio
        self.navigate("home")

        # Aplicar tema guardado
        self.sidebar.apply_theme(self.current_theme)

        # ── Fondo: mostrar si está activado ──
        if get_config("bg_enabled", "1") == "1":
            self._show_background()

        # ── Protocolo de cierre ──
        self.window.protocol("WM_DELETE_WINDOW", self._on_close)

    # ── Fondo decorativo ─────────────────────────────────────

    def _load_background_image(self):
        """Carga la imagen de fondo desde assets/."""
        img_paths = [
            _resource_path("assets/bg_image.png"),
            _resource_path("assets/bzqsstULRXuYxu4v1ukb8g.jfif"),
            os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "bg_image.png"),
            os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "bzqsstULRXuYxu4v1ukb8g.jfif"),
        ]
        for p in img_paths:
            if os.path.exists(p):
                try:
                    img = Image.open(p).convert("RGBA")
                    self.bg_image_original = img
                    return
                except Exception:
                    continue

    def _create_dimmed_background(self, width: int, height: int) -> ctk.CTkImage | None:
        """Crea una versión atenuada de la imagen de fondo al tamaño dado."""
        if not self.bg_image_original:
            return None
        try:
            img = self.bg_image_original.copy()
            # Redimensionar manteniendo proporción (cover)
            iw, ih = img.size
            scale = max(width / iw, height / ih)
            new_w = int(iw * scale)
            new_h = int(ih * scale)
            img = img.resize((new_w, new_h), Image.LANCZOS)
            # Recortar centro
            left = (new_w - width) // 2
            top = (new_h - height) // 2
            img = img.crop((left, top, left + width, top + height))
            # Reducir opacidad
            enhancer = ImageEnhance.Brightness(img)
            img = enhancer.enhance(1.4)
            # Aplicar alpha bajo
            import numpy as np
            arr = np.array(img)
            arr[:, :, 3] = (arr[:, :, 3] * 0.07).astype(np.uint8)
            img = Image.fromarray(arr)
            return ctk.CTkImage(light_image=img, dark_image=img, size=(width, height))
        except Exception:
            return None

    def _show_background(self):
        """Muestra la imagen de fondo con opacidad reducida."""
        if not self.bg_image_original:
            return
        self.window.update_idletasks()
        w = self.window.winfo_width()
        h = self.window.winfo_height()
        ctk_img = self._create_dimmed_background(w, h)
        if ctk_img:
            if self.bg_label is None:
                self.bg_label = ctk.CTkLabel(self.window, text="", image=ctk_img)
                self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
                self.bg_label.lower()
            else:
                self.bg_label.configure(image=ctk_img)
                self.bg_label.lower()

    def hide_background(self):
        """Oculta la imagen de fondo."""
        if self.bg_label:
            self.bg_label.place_forget()

    def toggle_background(self, enabled: bool):
        """Activa o desactiva el fondo decorativo."""
        if enabled:
            set_config("bg_enabled", "1")
            self._show_background()
        else:
            set_config("bg_enabled", "0")
            self.hide_background()

    # ─────────────────────────────────────────────────────────

    def _create_screens(self):
        """Crea todas las pantallas y las guarda en self.screens."""
        self.screens["home"] = HomeScreen(self.content_area, navigate_callback=self.navigate)
        self.screens["app"] = AppTemplateScreen(self.content_area, on_generate_callback=self._on_generate)
        self.screens["research"] = ResearchTemplateScreen(self.content_area, on_generate_callback=self._on_generate)
        self.screens["assistant"] = AssistantTemplateScreen(self.content_area, on_generate_callback=self._on_generate)
        self.screens["api"] = ApiConfigScreen(self.content_area)
        self.screens["api_chat"] = ApiChatScreen(self.content_area)
        self.screens["history"] = HistoryScreen(
            self.content_area,
            on_load_prompt=lambda txt: self._load_prompt_to_chat(txt),
        )
        self.screens["settings"] = SettingsScreen(
            self.content_area,
            theme_callback=self.toggle_theme,
            bg_toggle_callback=self.toggle_background,
        )

    def navigate(self, screen_key: str):
        """Navega a la pantalla indicada."""
        if self.current_screen:
            self.current_screen.pack_forget()

        screen = self.screens.get(screen_key)
        if screen:
            screen.pack(fill="both", expand=True)
            self.current_screen = screen
            self.sidebar.highlight(screen_key)

        # Si vamos a historial, refrescar
        if screen_key == "history":
            self.screens["history"].refresh()

    def _on_generate(self, data: dict):
        """Callback cuando se pulsa 'Generar Prompt' en una plantilla."""
        plantilla = data["plantilla"]
        respuestas = data["respuestas"]

        # Construir el prompt
        prompt = build_prompt(plantilla, respuestas)

        # Guardar en historial
        plant_names = {"app": "app", "research": "research", "assistant": "assistant"}
        save_prompt(
            plantilla=plant_names.get(plantilla, plantilla),
            prompt_completo=prompt,
            respuestas=respuestas,
        )

        # Mostrar vista previa
        self._show_preview(prompt, plantilla)

    def _show_preview(self, prompt: str, plantilla: str):
        """Muestra el prompt generado en una ventana de vista previa."""
        if self.preview_window and self.preview_window.winfo_exists():
            self.preview_window.destroy()

        self.preview_window = ctk.CTkToplevel(self.window)
        self.preview_window.title("✨ Prompt Generado")
        self.preview_window.geometry("700x600")
        self.preview_window.minsize(500, 400)
        self.preview_window.transient(self.window)
        self.preview_window.grab_set()

        # Centrar
        self.preview_window.update_idletasks()
        pw = 700
        ph = 600
        px = self.window.winfo_x() + (self.window.winfo_width() - pw) // 2
        py = self.window.winfo_y() + (self.window.winfo_height() - ph) // 2
        self.preview_window.geometry(f"{pw}x{ph}+{px}+{py}")

        # Header
        header = ctk.CTkFrame(self.preview_window, fg_color="transparent")
        header.pack(fill="x", padx=PADDING_M, pady=(PADDING_M, 0))

        plant_icons = {"app": "🚀", "research": "🔬", "assistant": "🤖"}
        ctk.CTkLabel(
            header,
            text=f"{plant_icons.get(plantilla, '✨')} Prompt generado — listo para usar",
            font=ctk.CTkFont(size=FONT_SIZE_M, weight="bold"),
        ).pack(side="left")

        # Área de texto del prompt
        text_frame = ctk.CTkFrame(self.preview_window, corner_radius=CORNER_RADIUS)
        text_frame.pack(fill="both", expand=True, padx=PADDING_M, pady=PADDING_M)

        prompt_text = ctk.CTkTextbox(
            text_frame,
            corner_radius=CORNER_RADIUS,
            font=ctk.CTkFont(family="Consolas", size=12),
            wrap="word",
        )
        prompt_text.pack(fill="both", expand=True, padx=2, pady=2)
        prompt_text.insert("1.0", prompt)
        prompt_text.configure(state="disabled")

        # Botones
        btn_frame = ctk.CTkFrame(self.preview_window, fg_color="transparent")
        btn_frame.pack(fill="x", padx=PADDING_M, pady=(0, PADDING_M))

        ctk.CTkButton(
            btn_frame, text="📋 Copiar", fg_color="gray50", hover_color="gray45",
            corner_radius=CORNER_RADIUS, height=34,
            font=ctk.CTkFont(size=13),
            command=lambda: self._copy_to_clipboard(prompt),
        ).pack(side="left", padx=(0, PADDING_M // 2))

        ctk.CTkButton(
            btn_frame, text="📤 Enviar a IA", fg_color="#30A46C", hover_color="#258B58",
            corner_radius=CORNER_RADIUS, height=34,
            font=ctk.CTkFont(size=13),
            command=lambda: self._send_to_api(prompt),
        ).pack(side="left", padx=(0, PADDING_M // 2))

        ctk.CTkButton(
            btn_frame, text="✕ Cerrar", fg_color="transparent",
            hover_color=("gray85", "gray25"),
            corner_radius=CORNER_RADIUS, height=34,
            font=ctk.CTkFont(size=13),
            border_width=1,
            command=self.preview_window.destroy,
        ).pack(side="right")

    def _copy_to_clipboard(self, text: str):
        """Copia el texto al portapapeles."""
        try:
            self.window.clipboard_clear()
            self.window.clipboard_append(text)
            mb.showinfo("Copiado ✅", "Prompt copiado al portapapeles.\nPégalo en cualquier IA.")
        except Exception as e:
            mb.showerror("Error", f"No se pudo copiar: {e}")

    def _send_to_api(self, prompt: str):
        """Carga el prompt en el chat de API y navega allí."""
        self.screens["api_chat"].set_prompt(prompt)
        self.navigate("api_chat")
        if self.preview_window:
            self.preview_window.destroy()

    def _load_prompt_to_chat(self, text: str):
        """Carga un prompt del historial al chat API."""
        self.screens["api_chat"].set_prompt(text)
        self.navigate("api_chat")

    def toggle_theme(self, theme: str):
        """Cambia entre tema claro y oscuro."""
        self.current_theme = theme
        ctk.set_appearance_mode(theme)
        set_theme(theme)
        self.sidebar.apply_theme(theme)

    def _on_close(self):
        """Cierra la aplicación."""
        self.window.destroy()

    def run(self):
        """Inicia el loop principal."""
        self.window.mainloop()


def main():
    app = PromptercillosApp()
    app.run()


if __name__ == "__main__":
    main()
