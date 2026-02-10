# 🕸️ Web Scraper Inteligente con Crawl4AI y Gemini LLM

Este proyecto es un extractor de datos web automatizado que utiliza **Crawl4AI** para convertir sitios web en Markdown y la API de **Gemini** para procesar esa información y devolverla en un formato JSON estructurado.

## 🚀 Características

- **Extracción Eficiente**: Convierte HTML complejo a Markdown limpio.
- **Inteligencia Artificial**: Usa Gemini 1.5/2.0 Flash para identificar campos clave como nombres, marcas y especificaciones.
- **Salida Estructurada**: Resultados guardados automáticamente en archivos `.json`.
- **Arquitectura Modular**: Código separado en recolector, procesador y orquestador.

## 📁 Estructura del Proyecto

```text.
Proyecto
    ├── .env
    ├── .venv/
    ├── requirements.txt
    ├── main.py
    ├── recolector.py
    ├── llm_generation.py
    ├── markdown/
    └── json/
```

- `/markdown`: Almacena el contenido crudo extraído de la web.
- `/json`: Almacena el resultado final procesado por la IA.
- `main.py`: Punto de entrada que coordina el flujo de datos.
- `recolector.py`: Maneja la lógica de rastreo web con Crawl4AI.
- `llm_generation.py`: Gestiona la comunicación con la API de Google Gemini.
- `.env`: Almacena la API Key de forma segura.
- `requirements.txt`: Almacena la API Key de forma segura.

## 🛠️ Requisitos Técnicos

- **Python 3.12** (Versión recomendada para estabilidad de librerías).
- **Google Gemini API Key** (Obtenida en Google AI Studio).
- **Herramientas de Compilación de C++** (Necesarias para dependencias de procesamiento de texto).

Desarrollado con ❤️ usando Python, Crawl4AI y Google Gemini.
