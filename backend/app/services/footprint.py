"""Estimaciones educativas para el 'Aha! moment' (no auditoría de carbono)."""

import json

from ..schemas import ScannerInputs

HOURS_CHARGER_PER_EMAIL = 312 / 4200
CO2_EMAIL_UNREAD_G_PER_YEAR = 4
CO2_G_PER_GB_CLOUD_YEAR = 2.0
CO2_STREAMING_KG_PER_HOUR = {"baja": 0.02, "media": 0.04, "alta": 0.08, "4k": 0.15}
CO2_AI_PROMPT_G = 0.5


def analyze_scanner(data: ScannerInputs) -> dict:
    emails = data.unread_emails
    charger_hours = round(emails * HOURS_CHARGER_PER_EMAIL, 1)

    cloud_gb = data.cloud_storage_gb + data.old_files_gb_estimate
    water_liters_equiv = round(cloud_gb * 5 * 0.2, 1)

    q = data.streaming_quality
    stream_kg_week = round(
        data.streaming_hours_week * CO2_STREAMING_KG_PER_HOUR.get(q, 0.04), 3
    )

    ai_g_week = data.ai_prompts_week * CO2_AI_PROMPT_G

    email_kg_year = emails * CO2_EMAIL_UNREAD_G_PER_YEAR / 1_000_000 * 52 / 52
    cloud_kg_week = (cloud_gb * CO2_G_PER_GB_CLOUD_YEAR / 52) / 1000
    total_kg_week = round(
        stream_kg_week + cloud_kg_week + (ai_g_week / 1000) + (email_kg_year * 0.01),
        4,
    )

    highlights = [
        {
            "emoji": "📧",
            "title": "Correos sin leer",
            "value": f"{emails:,}".replace(",", "."),
            "comparison": f"≈ dejar un cargador enchufado {charger_hours} h (metáfora educativa)",
        },
        {
            "emoji": "☁️",
            "title": "Datos en la nube (estimado)",
            "value": f"{cloud_gb:.1f} GB",
            "comparison": f"Dark data y archivos viejos — metáfora agua ~{water_liters_equiv} L/año (orden de magnitud)",
        },
        {
            "emoji": "🎬",
            "title": "Streaming (semana)",
            "value": f"{data.streaming_hours_week:.1f} h en calidad {q}",
            "comparison": f"≈ {stream_kg_week * 1000:.0f} g CO₂e/semana (estimación simple)",
        },
        {
            "emoji": "🤖",
            "title": "Prompts de IA (semana)",
            "value": str(data.ai_prompts_week),
            "comparison": f"≈ {ai_g_week:.0f} g CO₂e/semana (orden de magnitud, no medición real)",
        },
    ]

    return {
        "inputs": json.loads(data.model_dump_json()),
        "summary": {
            "total_kg_co2e_week_estimate": total_kg_week,
            "message": "Tu peso digital es invisible hasta que lo ves. Pequeños cambios de hábito reducen costo, ruido y huella.",
        },
        "highlights": highlights,
        "tips": [
            "Reduce calidad de video si no estás en pantalla grande.",
            "Vacía archivos duplicados antes de subir más a la nube.",
            "Desactiva notificaciones de correo y revisa en bloques.",
        ],
    }
