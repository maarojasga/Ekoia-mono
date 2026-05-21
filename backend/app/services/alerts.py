import json

from ..models import ScannerRun, User


def build_alerts(user: User, last_scan: ScannerRun | None) -> list[dict]:
    out: list[dict] = []
    if user.streak_current and user.streak_current >= 3:
        out.append(
            {
                "id": "streak",
                "severity": "info",
                "title": f"Racha de {user.streak_current} días",
                "body": "Una misión corta mantiene el hábito.",
            }
        )
    if last_scan:
        try:
            inputs = json.loads(last_scan.inputs_json)
            hrs = float(inputs.get("streaming_hours_week", 0))
            qual = inputs.get("streaming_quality", "media")
            if hrs >= 8 and qual in ("alta", "4k"):
                out.append(
                    {
                        "id": "streaming",
                        "severity": "warn",
                        "title": "Streaming en alta calidad",
                        "body": f"~{hrs:.0f} h/semana en {qual}. Probar un nivel menos reduce carga en dispositivo y red.",
                    }
                )
            if int(inputs.get("unread_emails", 0)) >= 2000:
                out.append(
                    {
                        "id": "inbox",
                        "severity": "warn",
                        "title": "Bandeja muy pesada",
                        "body": "Miles de correos sin leer suman dark data y ruido. 5 minutos de limpieza = misión ganada.",
                    }
                )
        except (json.JSONDecodeError, TypeError, ValueError):
            pass
    if not out:
        out.append(
            {
                "id": "default",
                "severity": "info",
                "title": "Tip del día",
                "body": "Agrupa revisiones de correo: menos sincronizaciones y menos ansiedad.",
            }
        )
    return out[:5]
