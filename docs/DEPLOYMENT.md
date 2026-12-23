# Staging y producción

## Preparación del servidor

En cada servidor instala Docker, Docker Compose y Git. Clona el repositorio en el directorio que usarás como `DEPLOY_PATH`. El servidor debe exponer `/api/health` mediante HTTPS.

Configura estos valores como secretos del entorno GitHub:

- `DEPLOY_SSH_KEY`: clave privada de despliegue.
- `DEPLOY_HOST`: hostname o IP.
- `DEPLOY_USER`: usuario SSH.
- `DEPLOY_PATH`: ruta del checkout, por ejemplo `/opt/rack-layout-studio`.

Configura `APP_URL` como variable del entorno, por ejemplo `https://staging.example.com`.

## Flujo

1. Los PR se validan, pero no despliegan.
2. El merge a `staging` actualiza automáticamente el servidor de staging.
3. Se ejecuta un smoke test contra `/api/health`.
4. Se abre un PR de `staging` hacia `main` después de validar staging.
5. El merge a `main` ejecuta de nuevo los checks.
6. El entorno `production` puede exigir aprobación manual antes del despliegue.

No reutilices secretos, bases de datos ni carpetas de originales entre staging y producción.

## Integraciones externas

El backend admite proveedores HTTP configurables mediante:

- `STRUCTURAL_PROVIDER_URL` y `STRUCTURAL_PROVIDER_TOKEN`.
- `SIGNATURE_PROVIDER_URL` y `SIGNATURE_PROVIDER_TOKEN`.

El proveedor estructural debe devolver `state=VERIFICADO`, `source_ref`, `verified_by` y `provider`. El proveedor de firma debe devolver `state=VERIFICADA`, `artifact_sha256` y `signer_id`. Una respuesta incompleta bloquea `FINAL_RELEASE`.
