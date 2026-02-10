import asyncio
import time
import json
from recolector import obtener_markdown
from llm_generation import procesar_con_gemini
from database import guardar_en_db, inicializar_db

async def iniciar_extraccion(url):
    inicializar_db()

    start_time = time.time() # Inicio del cronómetro
    
    # 1. Scraping
    markdown = await obtener_markdown(url)
    
    # 2. IA
    print("🤖 Procesando con Gemini...")
    json_str, metadata_llm = await procesar_con_gemini(markdown)
    data_raw = json.loads(json_str)
    #guardar json en carpetas
    print("RESULTADO",data_raw)
    # 3. Preparar datos para DB
    processing_time = f"{round(time.time() - start_time, 2)}s"
    
    # Si la IA devuelve una lista, tomamos el primer elemento
    if isinstance(data_raw, list):
        data = data_raw[0] if len(data_raw) > 0 else {}
    else:
        data = data_raw

    # Ahora .get() funcionará correctamente
    nombre = data.get("nombre", "N/A")
    modelo = data.get("modelo", "N/A")
    # El resto del JSON va a la columna metadata (jsonb)
    metadata_web = {k: v for k, v in data.items() if k not in ["nombre", "modelo"]}

    # 4. Guardar en PostgreSQL
    guardar_en_db(
        nombre=nombre,
        modelo=modelo,
        metadata_web=metadata_web,
        metadata_llm=metadata_llm,
        url_source=url,
        time_processing=processing_time
    )

if __name__ == "__main__":
    target_url = "https://www.asus.com/latin/motherboards-components/motherboards/all-series/"
    #target_url = "https://www.msi.com/Motherboards"
    asyncio.run(iniciar_extraccion(target_url))