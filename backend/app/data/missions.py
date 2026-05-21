"""Misiones semilla MVP — perfiles persona vs empresa."""

from typing import Any

MISSIONS: list[dict[str, Any]] = [
    {
        "id": "m_email_inbox",
        "title": "Bandeja en cero (versión realista)",
        "description": "Archiva o elimina 50 correos obsoletos y desactiva un boletín que no lees. Menos dark data, menos ansiedad.",
        "skill_code": "GDS01",
        "skill_name": "Gestión de Huella Digital",
        "duration_min": 5,
        "difficulty": 1,
        "profiles": ["person", "company"],
        "base_points": 40,
    },
    {
        "id": "m_drive_cleanup",
        "title": "Drive sin fantasmas",
        "description": "Identifica una carpeta de archivos duplicados o viejos y libera al menos 500 MB.",
        "skill_code": "GDS01",
        "skill_name": "Gestión de Huella Digital",
        "duration_min": 8,
        "difficulty": 2,
        "profiles": ["person", "company"],
        "base_points": 55,
    },
    {
        "id": "m_power_scheme",
        "title": "Modo eficiencia en tu pantalla",
        "description": "Activa brillo máximo 70%, modo oscuro donde aplique y suspensión antes de 5 min sin uso.",
        "skill_code": "GDS02",
        "skill_name": "Eficiencia Energética Digital",
        "duration_min": 4,
        "difficulty": 1,
        "profiles": ["person", "company"],
        "base_points": 35,
    },
    {
        "id": "m_streaming",
        "title": "Streaming con criterio",
        "description": "Para series esta semana: baja un nivel de calidad si tu red lo permite, o descarga en Wi‑Fi para no repetir streams.",
        "skill_code": "GDS04",
        "skill_name": "Consumo Digital Consciente",
        "duration_min": 5,
        "difficulty": 1,
        "profiles": ["person"],
        "base_points": 45,
    },
    {
        "id": "m_green_coding",
        "title": "Un PR más verde",
        "description": "Revisa un script o job CI: elimina un paso redundante o reduce el tamaño de un artefacto generado.",
        "skill_code": "GDS03",
        "skill_name": "Green Coding",
        "duration_min": 15,
        "difficulty": 3,
        "profiles": ["person", "company"],
        "base_points": 90,
    },
    {
        "id": "m_esg_note",
        "title": "Primera nota de transparencia",
        "description": "Documenta en 5 líneas qué prácticas digitales sostenibles adoptó tu equipo esta semana (formato libre).",
        "skill_code": "GDS05",
        "skill_name": "Reporte y Transparencia ESG",
        "duration_min": 10,
        "difficulty": 2,
        "profiles": ["company"],
        "base_points": 70,
    },
    {
        "id": "m_culture_ping",
        "title": "Micro hábito en el equipo",
        "description": "Comparte en tu canal interno un tip de huella digital (1 frase) y pide un ejemplo de buena práctica.",
        "skill_code": "GDS06",
        "skill_name": "Cultura Digital Sostenible",
        "duration_min": 6,
        "difficulty": 2,
        "profiles": ["company"],
        "base_points": 60,
    },
    {
        "id": "m_ai_prompts",
        "title": "IA con límite consciente",
        "description": "Agrupa en un solo prompt lo que antes harías en tres; evita re-generar la misma respuesta por perfeccionismo.",
        "skill_code": "GDS04",
        "skill_name": "Consumo Digital Consciente",
        "duration_min": 5,
        "difficulty": 2,
        "profiles": ["person", "company"],
        "base_points": 50,
    },
]


def mission_by_id(mid: str) -> dict[str, Any] | None:
    for m in MISSIONS:
        if m["id"] == mid:
            return m
    return None
