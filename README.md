# Rack Layout Studio

Primera iteración operativa y verificable para el diseño de layouts de estantería convencional. El alcance es estrictamente de diseño: no incluye módulos ITE ni UNE-EN 15635.

## Incluye

- Backend FastAPI determinista con `catalog_guard`, verificador geométrico y Policy Gate.
- JSON Schema v1 con FieldMeta, trazabilidad y clave de catálogo por fabricante/serie/SKU/versión.
- Exportación real de DXF por capas, BOM CSV y borrador de placa de carga JSON.
- Frontend React/Vite en dark-mode con vista 2D, consola de incidencias, selector de modo y descargas.
- Tests unitarios para fabricantes mezclados, colisión con pilar y estados `PENDIENTE`.

## Alcance y controles reincorporados

El alcance sigue limitado al diseño de estantería convencional, sin ITE ni UNE-EN 15635. El cálculo estructural certificado, la firma electrónica, la persistencia SQLite y la verificación automática de ediciones normativas están reincorporados como controles/evidencias requeridos, sin simular validaciones oficiales. El detalle está en [`docs/SCOPE_EXCLUSIONS.md`](docs/SCOPE_EXCLUSIONS.md) y `audit_manifest.json`.

El modo `DRAFT_INTERNAL` permanece disponible con marca de agua. `FINAL_RELEASE` requiere evidencia estructural, firma verificable y comprobación normativa trazable; si falta cualquiera, el `Policy Gate` bloquea la salida.

## Ejecución local

```bash
cd backend
python3 -m venv .venv && source .venv/bin/activate
pip install -e '.[dev]'
pytest
uvicorn app.main:app --reload --port 8000
```

En otra terminal:

```bash
cd frontend
npm install
npm run dev
```

La UI usa el API en `http://localhost:8000`. La primera iteración está marcada como `DOCUMENTADO_NO_VALIDADO`; las dimensiones y cargas del ejemplo son ilustrativas y requieren validación de técnico competente.

## CI/CD con GitHub Actions

El workflow `.github/workflows/ci.yml` se ejecuta automáticamente en cada `pull_request` hacia `staging` o `main`, y en cada push a ambas ramas. Ejecuta en paralelo los tests del backend (`pytest`), valida los JSON y compila el frontend (`npm run build`).

También incluye dos despliegues:

- Push a `staging`: despliegue automático al entorno `staging` y smoke test de `/api/health`.
- Push a `main`: despliegue al entorno `production`, protegido por aprobaciones de GitHub si se configuran.

Ambos despliegues usan `scripts/deploy-ssh.sh`, que espera un servidor con Docker Compose y el repositorio clonado. En cada entorno configura los secretos `DEPLOY_SSH_KEY`, `DEPLOY_HOST`, `DEPLOY_USER` y `DEPLOY_PATH`, además de la variable `APP_URL`. Consulta [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md) para el procedimiento completo.

Para exigir que todos los PR pasen estas comprobaciones, activa en GitHub: **Settings → Branches → Branch protection rules → main → Require status checks to pass before merging** y selecciona `Backend tests` y `Frontend build`.

Protege también `staging` y `main` en **Settings → Environments**. Añade revisores requeridos al entorno `production`; así un merge a `main` ejecuta los tests, pausa el job de producción para aprobación y solo después actualiza el servidor.

## Limitaciones deliberadas

La ejecución real de cálculo certificado, firma criptográfica y verificación frente a fuentes oficiales requiere motores, credenciales o servicios externos; el sistema solo acepta sus evidencias verificables. SQLite local y el almacén SHA-256 están incluidos en esta iteración.
