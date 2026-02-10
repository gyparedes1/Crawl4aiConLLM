import psycopg2
from psycopg2 import extras # Importante para manejar JSONB
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

def obtener_conexion():
    return psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )

def inicializar_db():
    """Crea la tabla Detalles si no existe (Migración inicial)"""
    query = """
    CREATE TABLE IF NOT EXISTS Detalles (
        id SERIAL PRIMARY KEY,
        nombre_tarjeta_madre TEXT,
        modelo TEXT,
        metadata JSONB,
        metadata_llm JSONB,
        url_source TEXT,
        time_processing TEXT,
        created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """
    try:
        conn = obtener_conexion()
        cur = conn.cursor()
        cur.execute(query)
        conn.commit()
        cur.close()
        conn.close()
        print("🚀 Base de datos sincronizada (Tabla Detalles lista).")
    except Exception as e:
        print(f"❌ Error al sincronizar la base de datos: {e}")

def guardar_en_db(nombre, modelo, metadata_web, metadata_llm, url_source, time_processing):
    try:
        conn = obtener_conexion()
        cur = conn.cursor()

        query = """
        INSERT INTO Detalles (
            nombre_tarjeta_madre, modelo, metadata, 
            metadata_llm, url_source, time_processing, 
            created, updated
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        ahora = datetime.now()
        
        cur.execute(query, (
            nombre, 
            modelo, 
            psycopg2.extras.Json(metadata_web), 
            psycopg2.extras.Json(metadata_llm), 
            url_source, 
            time_processing, 
            ahora, 
            ahora
        ))

        conn.commit()
        cur.close()
        conn.close()
        print("✅ Datos guardados en PostgreSQL exitosamente.")
    except Exception as e:
        print(f"❌ Error al guardar en DB: {e}")