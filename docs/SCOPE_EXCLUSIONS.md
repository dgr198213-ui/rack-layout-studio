# Exclusiones explícitas de alcance

Estado: `DOCUMENTADO_NO_VALIDADO`.

Rack Layout Studio se limita al diseño y configuración de layouts de estantería convencional. No incluye ITE ni UNE-EN 15635.

## Exclusiones confirmadas

1. Cálculo estructural certificado conforme a UNE-EN 15512 o Eurocódigos.
2. Firma electrónica, sello criptográfico o flujo de emisión firmado.
3. Persistencia en SQLite o motor relacional local.
4. Verificación automática de la vigencia de ediciones normativas.

El perfil normativo registra códigos, año y estado como metadatos declarados por el usuario; no consulta boletines ni catálogos de vigencia.

## Controles que sí mantiene

El motor conserva aislamiento por fabricante, `FieldMeta`, trazabilidad `source_ref`, Policy Gate, hashes SHA-256 de originales y exportadores DXF/BOM/placa. La placa de carga mantiene el aviso de no validación y ausencia de firma.

## Política de salida

El modo `DRAFT_INTERNAL` queda disponible con marca de agua. Toda emisión `FINAL_RELEASE` queda bloqueada por el Policy Gate en esta iteración, incluso si no existen incidencias geométricas, hasta que un técnico competente valide el proyecto y se amplíe explícitamente el alcance.
