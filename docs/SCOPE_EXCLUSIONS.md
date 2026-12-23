# Estado de alcance y controles reincorporados

Estado: `DOCUMENTADO_NO_VALIDADO`.

Rack Layout Studio se limita al diseño y configuración de layouts de estantería convencional. No incluye ITE ni UNE-EN 15635.

## Reincorporaciones confirmadas

1. Cálculo estructural certificado conforme a UNE-EN 15512 o Eurocódigos, como evidencia requerida.
2. Firma electrónica, sello criptográfico o flujo de emisión firmado, como artefacto requerido.
3. Persistencia en SQLite con audit_log append-only y originales con SHA-256.
4. Verificación automática de la vigencia de ediciones normativas, con fuente y fecha trazables.

El perfil normativo registra códigos, año y estado como metadatos declarados por el usuario; no consulta boletines ni catálogos de vigencia.

## Controles que sí mantiene

El motor conserva aislamiento por fabricante, `FieldMeta`, trazabilidad `source_ref`, Policy Gate, hashes SHA-256 de originales y exportadores DXF/BOM/placa. La placa de carga mantiene el aviso de no validación y ausencia de firma.

## Política de salida

El modo `DRAFT_INTERNAL` queda disponible con marca de agua. `FINAL_RELEASE` solo se libera cuando existen las tres evidencias verificables: cálculo estructural, firma y comprobación normativa; nunca se simulan como validaciones oficiales.
