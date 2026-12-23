# Rack Layout Studio
## Informe de presentación de la aplicación

**Versión:** 0.1.0  
**Estado:** DOCUMENTADO_NO_VALIDADO  
**Repositorio:** https://github.com/dgr198213-ui/rack-layout-studio  
**Alcance:** diseño y configuración de layouts de estantería convencional

## 1. Resumen ejecutivo

Rack Layout Studio es una aplicación local-first para oficinas técnicas que diseñan layouts de estantería convencional. Permite definir vanos, calles, obstáculos, fabricantes y referencias de catálogo. El sistema comprueba reglas geométricas y de trazabilidad antes de generar entregables.

La aplicación separa el trabajo de diseño del proceso de emisión definitiva. Los proyectos pueden exportarse como borradores internos con marca de agua. La emisión final exige evidencias verificables de cálculo estructural, firma y comprobación normativa.

La primera versión no sustituye al técnico competente ni certifica por sí sola una instalación. Su función es ordenar la información, detectar inconsistencias y evitar que una salida incompleta se presente como definitiva.

## 2. Problema que resuelve

El diseño de una instalación de estantería combina geometría de nave, obstáculos, dimensiones de componentes, cargas, pasillos y referencias de fabricante. Cuando estos datos se gestionan en documentos aislados, aumentan los riesgos de:

- Mezclar componentes de fabricantes o series no equivalentes.
- Colocar un vano sobre un pilar u otra exclusión.
- Generar pasillos inferiores a la medida de trabajo definida.
- Perder el origen de un dato de carga o de capacidad de solera.
- Exportar un plano que contiene datos pendientes como si estuvieran verificados.

Rack Layout Studio concentra estas comprobaciones en un motor determinista y registra el estado de cada dato mediante `FieldMeta`.

## 3. Usuarios y contexto de uso

El usuario principal es la oficina técnica que prepara diseños preliminares, revisiones internas y paquetes de documentación para validación.

El flujo también sirve para el responsable que revisa el catálogo, el técnico competente que aporta evidencias de cálculo y el equipo que prepara la emisión documental. Cada rol puede trabajar sobre el mismo proyecto y conservar la trazabilidad de los cambios.

## 4. Funcionalidades disponibles

### Diseño 2D

La interfaz presenta una planta de la nave con vanos, calles y obstáculos. Las dimensiones se manejan en milímetros. La vista muestra capas diferenciadas para nave, exclusiones, bastidores, largueros y pasillos.

### Control de catálogo

Cada componente se identifica por la clave compuesta formada por:

```text
manufacturer_id + series_id + component_sku + catalog_version + source_ref
```

El motor detecta referencias inexistentes y mezcla de fabricantes dentro de una misma calle. La mezcla solo puede continuar si existe una autorización explícita de equivalencia.

### Validación geométrica

El motor comprueba:

- Retranqueos respecto al perímetro de la nave.
- Colisiones con pilares, puertas, muelles y exclusiones.
- Anchura mínima de pasillos operativos.
- Consistencia básica de la implantación.

### Trazabilidad por campo

Los valores relevantes se acompañan de:

- Tipo de fuente.
- Estado de validación.
- Referencia documental.
- Usuario que actualizó el dato.
- Fecha de actualización.

Los estados incluyen `VERIFICADO`, `DOCUMENTADO_NO_VALIDADO`, `PENDIENTE`, `CONTRADICTORIO`, `RECHAZADO` y `ESTIMADO`.

### Policy Gate

El Policy Gate centraliza la decisión de salida. En modo `DRAFT_INTERNAL`, el sistema permite exportar con marca de agua. En modo `FINAL_RELEASE`, exige:

- Evidencia de cálculo estructural con estado verificado, referencia y técnico responsable.
- Artefacto de firma o sello con hash e identidad del firmante.
- Comprobación normativa con estado verificado, fecha y fuente.
- Ausencia de campos bloqueantes y de incidencias de severidad `ERROR`.

La decisión se ejecuta en el backend, por lo que no depende únicamente de la interfaz.

### Exportaciones

La versión actual genera:

- **DXF normalizado:** geometría por capas y cajetín de proyecto.
- **BOM CSV:** relación de vanos, fabricantes, referencias, niveles y cargas.
- **Borrador de placa de carga JSON:** con advertencia de no validación y pendiente de firma.

### Persistencia y auditoría

El almacenamiento local usa SQLite para proyectos, revisiones, metadatos de campos y auditoría append-only. Los originales se guardan en una carpeta separada y se identifican con hash SHA-256.

## 5. Arquitectura técnica

```text
rack-layout-studio/
├── backend/
│   ├── app/main.py
│   ├── app/models.py
│   ├── app/storage.py
│   ├── app/engine/
│   │   ├── catalog_guard.py
│   │   ├── collision_verifier.py
│   │   ├── evidence_checks.py
│   │   └── policy_gate.py
│   ├── app/exporters/
│   │   ├── dxf_exporter.py
│   │   ├── bom_exporter.py
│   │   └── plaque_exporter.py
│   ├── schemas/project_v1.schema.json
│   └── tests/
└── frontend/
    ├── src/App.tsx
    ├── src/styles.css
    └── src/types.ts
```

El backend está construido con FastAPI. El DXF se genera con `ezdxf`. El frontend está construido con React, TypeScript y Vite.

## 6. Flujo operativo recomendado

1. Crear o abrir un proyecto.
2. Definir las dimensiones de la nave y sus exclusiones.
3. Cargar o registrar las referencias de catálogo.
4. Configurar los vanos, niveles, cargas y calles.
5. Completar `FieldMeta` y `source_ref` de los datos críticos.
6. Ejecutar el validador.
7. Corregir errores de fabricante, geometría o trazabilidad.
8. Exportar un paquete de borrador interno.
9. Incorporar las evidencias de cálculo, firma y normativa.
10. Ejecutar el Policy Gate para solicitar una emisión definitiva.

## 7. CI/CD y despliegue

GitHub Actions ejecuta los tests del backend y la compilación del frontend en cada Pull Request hacia `staging` o `main`.

La rama `staging` está preparada para desplegar automáticamente en un servidor configurado con Docker Compose. La rama `main` está preparada para desplegar en producción después de superar los mismos checks y, si se configura, una aprobación del entorno `production`.

El despliegue utiliza secretos separados por entorno:

```text
DEPLOY_SSH_KEY
DEPLOY_HOST
DEPLOY_USER
DEPLOY_PATH
APP_URL
```

El workflow ejecuta un smoke test contra `/api/health` después del despliegue.

## 8. Estado de validación actual

La implementación incluye seis tests automatizados que cubren:

- Mezcla de fabricantes.
- Colisión con un pilar.
- Campo `PENDIENTE`.
- Exportación de borrador con marca de agua.
- Ausencia de evidencias para una emisión final.
- Emisión final con evidencias estructural, de firma y normativa completas.

También se ha verificado la compilación de producción del frontend y la creación de tablas y registros de auditoría en SQLite.

El estado del producto es `DOCUMENTADO_NO_VALIDADO`. Las evidencias externas de cálculo, firma y normativa deben proceder de fuentes, herramientas o técnicos autorizados. La aplicación no las inventa ni las convierte en validaciones oficiales.

## 9. Límites de la primera versión

El alcance funcional está limitado al diseño de estantería convencional. No incluye módulos de ITE ni UNE-EN 15635.

El sistema no reemplaza una memoria de cálculo certificada, la firma de un técnico competente ni la decisión de cumplimiento normativo. Las dimensiones y cargas del proyecto de ejemplo son ilustrativas.

La comprobación normativa requiere una fuente trazable y accesible. La aplicación registra el resultado y su referencia, pero no determina por sí sola la responsabilidad profesional del proyecto.

## 10. Próximas fases recomendadas

- Conectar un proveedor o motor externo para cálculo estructural certificado.
- Integrar firma electrónica cualificada o sello verificable.
- Añadir gestión de usuarios y permisos por proyecto.
- Añadir importación de catálogos oficiales con control de versiones.
- Completar el paquete de auditoría con manifest de archivos y revisiones.
- Añadir pruebas de integración para almacenamiento, exportación y despliegue.
- Configurar los entornos reales de staging y producción.

## 10.1. Implementación de la siguiente fase

La base de código incorpora adaptadores configurables para un proveedor HTTP de cálculo estructural y para un proveedor de firma. Los adaptadores exigen respuestas con evidencia verificable y rechazan estados incompletos. No generan certificaciones por sí mismos.

También se ha añadido RBAC por proyecto con roles `VIEWER`, `DESIGNER`, `REVIEWER` y `ADMIN`; importación de catálogos CSV/JSON con hash y versión; tablas SQLite para usuarios, miembros y versiones de catálogo; y generación de un manifiesto de auditoría con hashes de archivos y revisión.

Las pruebas de integración cubren SQLite, originales, auditoría, catálogo versionado, permisos y exportación BOM. Los entornos reales de staging y producción requieren aún los hosts, las claves SSH y las URLs del operador.

## 11. Mensaje de presentación

Rack Layout Studio convierte un proceso disperso de diseño de layouts en un flujo trazable y verificable. La herramienta ayuda a la oficina técnica a detectar errores geométricos y de catálogo antes de exportar documentación. Mantiene separadas las salidas de borrador y las emisiones definitivas, y exige evidencia externa cuando el proyecto pretende avanzar a una emisión final.
