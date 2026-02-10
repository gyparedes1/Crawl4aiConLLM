import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
#client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

async def procesar_con_gemini(contenido_md):
    model = genai.GenerativeModel("gemini-2.5-flash") # Tu versión actual
    
    prompt = f"Extrae de la URL de Placas madre el nombre, modelo y especificaciones técnicas de cada una de ellas en JSON de: {contenido_md}"

    response = model.generate_content(
        prompt,
        generation_config={"response_mime_type": "application/json"}
    )

    # Extraer metadatos de tokens
    metadata_llm = {
        "tokens_entrada": response.usage_metadata.prompt_token_count,
        "tokens_salida": response.usage_metadata.candidates_token_count,
        "model": "gemini-2.0-flash"
    }

    return response.text, metadata_llm