"""Configuración y constantes de la aplicación."""

from pathlib import Path

APP_ROOT = Path(__file__).resolve().parent.parent
FRONTEND_DIR = APP_ROOT.parent / "frontend"

# Criterios del certificado GDS (MVP)
CERT_MIN_MISSIONS = 3
CERT_MIN_SKILLS = 2
CERT_MIN_POINTS = 400

# Open Badges
BADGE_BASE_URL = "https://ekoia.app"
BADGE_SALT = "ekoia-mvp-salt"
