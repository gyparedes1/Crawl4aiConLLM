from crawl4ai import AsyncWebCrawler
import os

async def obtener_markdown(url):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url)
        if result.success:
            # Opcional: Guardar en carpeta /markdown para respaldo
            filename = url.split("//")[-1].replace("/", "_") + ".md"
            path = os.path.join("markdown", filename)
            
            os.makedirs("markdown", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(result.markdown)
                
            return result.markdown
        return None