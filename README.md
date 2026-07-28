# Promptercillos ⚡

**Generador de Prompts con el Método Copiloto** — aplicación de escritorio portable para Windows.

Crea prompts profesionales para cualquier inteligencia artificial respondiendo preguntas guiadas. Sin conocimientos técnicos necesarios.

---

## 🚀 Modos de uso

| Modo | Descripción |
|------|------------|
| **Offline** | Genera prompts sin conexión — copia y pega donde quieras |
| **API** | Conecta cualquier proveedor OpenAI-compatible y envía prompts directamente |

---

## 📝 Plantillas incluidas (Método Copiloto)

1. **Crear Aplicación/Herramienta** — Define qué construir, para quién, con qué funciones
2. **Investigación Profunda** — Separa hechos, opiniones, riesgos y limitaciones
3. **Asistente Personalizado** — Crea un asistente IA con personalidad, reglas y conocimientos

---

## 🔌 APIs compatibles

Cualquier proveedor con endpoint compatible con OpenAI:
- OpenAI, Anthropic (vía proxy), Groq, xAI, Ollama, LM Studio, etc.

---

## 💻 Instalación

### Desde el código fuente
```bash
pip install -r requirements.txt
python src/main.py
```

### Ejecutable portable (.exe)
1. Ejecuta `build.bat` para compilar
2. El .exe estará en `dist/Promptercillos.exe`
3. Copia el .exe a donde quieras — sin instalar

---

## 🛠 Stack técnico

- **Python 3.11+**
- **CustomTkinter** — UI moderna (temas claro/oscuro)
- **SQLite3** — Historial local
- **OpenAI SDK** — Cliente universal para APIs
- **PyInstaller** — Empaquetado .exe portable

---

## 📁 Estructura

```
Promptercillos/
├── src/
│   ├── main.py              # Entry point
│   ├── ui/                   # Pantallas de la app
│   ├── core/                 # Lógica de prompts, API, historial
│   └── data/                 # Plantillas maestras
├── assets/                   # Iconos
├── build.bat                 # Compilar .exe
└── README.md
```

---

## ⚡ Atajos

| Acción | Cómo |
|--------|------|
| Generar prompt | Elige plantilla → responde preguntas → click en "Generar" |
| Copiar prompt | En la vista previa, click en "Copiar" |
| Enviar a IA | Configura API en 🔌 API → genera prompt → "Enviar a IA" |
| Ver historial | 📋 Historial → busca, filtra, copia o reenvía |
| Exportar | 📋 Historial → "Exportar JSON" |

---

**v1.0** — Hecho con ❤️ y Python
