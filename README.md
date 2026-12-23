# Rack Layout Studio

Primera iteración operativa y verificable para el diseño de layouts de estantería convencional. El alcance es estrictamente de diseño: no incluye módulos ITE ni UNE-EN 15635.

## Incluye

- Backend FastAPI determinista con `catalog_guard`, verificador geométrico y Policy Gate.
- JSON Schema v1 con FieldMeta, trazabilidad y clave de catálogo por fabricante/serie/SKU/versión.
- Exportación real de DXF por capas, BOM CSV y borrador de placa de carga JSON.
- Frontend React/Vite en dark-mode con vista 2D, consola de incidencias, selector de modo y descargas.
- Tests unitarios para fabricantes mezclados, colisión con pilar y estados `PENDIENTE`.

## Exclusiones de alcance

Esta iteración excluye explícitamente el cálculo estructural certificado (UNE-EN 15512 / Eurocódigos), la firma electrónica, la persistencia SQLite y la verificación automática de ediciones normativas. El detalle está en [`docs/SCOPE_EXCLUSIONS.md`](docs/SCOPE_EXCLUSIONS.md) y `audit_manifest.json`.

El modo `DRAFT_INTERNAL` es el único modo de salida disponible. El `Policy Gate` bloquea toda emisión `FINAL_RELEASE` y conserva las advertencias `DOCUMENTADO_NO_VALIDADO` / `PENDIENTE`.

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

## Limitaciones deliberadas

No realiza cálculo estructural certificado, firma electrónica, persistencia SQLite ni verificación de ediciones normativas. Estas son fases posteriores y requieren una ampliación de alcance validada.
