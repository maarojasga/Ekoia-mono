# EkoIA MVP

Green Digital Skills — huella digital educativa, misiones gamificadas y certificado Open Badge.

## Estructura del proyecto

```
Ekoia/
├── backend/
│   ├── app/
│   │   ├── main.py              # Entrada FastAPI (CORS, estáticos, routers)
│   │   ├── config.py            # Constantes y rutas
│   │   ├── api/                 # Capa HTTP
│   │   │   ├── deps.py          # Dependencias compartidas (usuario 404)
│   │   │   ├── router.py        # Agrupa routers bajo /api
│   │   │   └── routers/         # users, scanner, missions, certificate, insights
│   │   ├── core/                # Infraestructura (SQLite + sesiones)
│   │   ├── models/              # Entidades SQLModel
│   │   ├── schemas/             # Contratos Pydantic (request/response)
│   │   ├── data/                # Datos estáticos (misiones semilla)
│   │   └── services/            # Lógica de negocio
│   ├── requirements.txt
│   └── ekoia.db                 # SQLite (se crea al arrancar)
└── frontend/
    ├── index.html
    ├── styles.css
    └── js/                      # Módulos ES (por vista/dominio)
        ├── main.js
        ├── api.js
        ├── state.js
        ├── ui.js
        └── … (onboard, scanner, missions, alerts, wrapped, cert)
```

## Arranque local

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Abre [http://127.0.0.1:8000](http://127.0.0.1:8000) — la API y el frontend se sirven desde el mismo proceso.

Documentación interactiva: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Capas (backend)

| Capa | Responsabilidad |
|------|-----------------|
| **api/routers** | Rutas HTTP, validación de entrada, códigos de error |
| **services** | Reglas de negocio (huella, rachas, badges, alertas) |
| **models** | Persistencia |
| **schemas** | DTOs API |
| **data** | Contenido estático versionable |
