# Manual técnico — Bitácora de Indisponibilidades

## Arquitectura

Aplicación web de tres capas:

1. **Frontend:** SPA en React 19 y Vite 5.
2. **Backend:** API REST y WebSocket con FastAPI, Python 3.12 y SQLAlchemy 2.
3. **Datos:** PostgreSQL 15.

Docker Compose coordina los servicios `frontend`, `backend` y `db`. El frontend se sirve por el puerto 5173, la API por el 8000 y PostgreSQL por el 5432.

## Componentes principales

- `backend/main.py`: inicialización, configuración/migraciones, endpoints y lógica de negocio.
- `backend/models.py`: entidades SQLAlchemy.
- `backend/schemas.py`: contratos de entrada/salida Pydantic.
- `backend/auth.py`: emisión y verificación JWT, hash de contraseñas y autorización por rol.
- `backend/database.py`: conexión y sesiones de PostgreSQL.
- `backend/glpi_service.py`: OAuth2 y publicación de documentación en tickets GLPI.
- `frontend/src/App.jsx`: rutas protegidas y componentes globales.
- `frontend/src/pages/`: login, dashboard, bitácora, catálogos, usuarios y ajustes.
- `frontend/src/services/api.js`: cliente Axios y servicios HTTP.

## Funcionalidades

Gestión de incidentes y catálogos; dashboards y exportación; adjuntos; usuarios/roles; notificaciones internas y SMTP; eventos WebSocket; asistente IA opcional; configuración de integraciones GLPI.

## Modelo de datos

Entidades principales: `empresas`, `aplicaciones`, `empresa_aplicacion`, `categorias`, `productos`, `usuarios`, `incidentes`, `adjuntos`, `feature_flags`, `notificaciones`, `preferencias_notificacion`, `token_blacklist` y `configuracion`.

La relación empresa-aplicación es muchos-a-muchos. Los incidentes referencian empresa, aplicación, categoría, producto y usuario. La configuración operativa se almacena como pares clave-valor en `configuracion`; los valores de base de datos prevalecen sobre variables de entorno.

## Roles y API

- `admin`: administra usuarios, catálogos y configuración.
- `tecnico`: registra y actualiza incidentes; puede estar limitado a una empresa.
- `cliente`: accede a las vistas/datos permitidos para su empresa.

La API agrupa rutas de autenticación (`/token`, `/refresh`, `/logout`), usuarios y catálogos, incidentes (`/incidentes`), archivos, configuración (`/configuracion`), notificaciones y asistente IA (`/api/ai/analizar`, `/api/ai/chat`, `/api/ai/registrar`). El backend es la autoridad para validar sesión y rol.

## Configuración de IA y control de tokens

En **Ajustes → Configuración del sistema → Inteligencia Artificial**, el administrador puede configurar proveedor, clave, URL base, modelo y **Tokens máximos por respuesta**.

`AI_MAX_TOKENS` establece el máximo de tokens de salida solicitado al proveedor tanto para el chat como para el análisis estructurado. El rango admitido es 1–32768; si no se define, el valor predeterminado es 4000. Se aplica como `max_output_tokens` en Gemini y `max_tokens` en API compatibles con OpenAI.

El límite controla la generación de salida por respuesta; **no** limita tokens de entrada, consumo mensual acumulado ni el costo total de la cuenta del proveedor. El proveedor/modelo puede aplicar límites menores. Valores inválidos se rechazan al guardar y generan un error explícito si están mal definidos en el entorno.

Precedencia de configuración: valor guardado en `configuracion` → variable de entorno → valor predeterminado. Docker Compose define `AI_MAX_TOKENS=4000` por defecto; se puede proporcionar otro valor en el `.env` del despliegue. Los secretos de IA deben mantenerse fuera del repositorio.

## Seguridad y operación

- JWT HS256 con expiración de ocho horas y lista de revocación.
- Contraseñas con hash bcrypt y solicitud de cambio inicial.
- Configuración restringida a administradores; claves secretas enmascaradas en la respuesta del panel.
- Healthcheck de API disponible en `GET /health`; prueba conexión a la base de datos.
- Logs backend en stdout y archivo rotativo.
- WebSocket `/ws` difunde eventos de cambios. Revisar autenticación del canal antes de exponerlo a redes no confiables.

## Despliegue y comandos

Requisito de desarrollo/despliegue: Docker con Docker Compose.

```powershell
docker compose up -d --build
docker compose ps
docker compose logs -f backend
```

Configurar los valores sensibles y específicos del ambiente en un `.env` local protegido. Revisar el volumen de PostgreSQL y respaldar también los archivos adjuntos. Para pruebas del backend:

```powershell
docker compose exec backend pytest
```

El frontend ofrece `npm run build` y `npm run lint`. No se identificaron suites automatizadas frontend en el árbol inspeccionado.

## Pruebas y mantenimiento

El backend contiene pruebas pytest para health/flags y la integración GLPI. Se recomienda ampliar pruebas para autorización por rol/empresa, configuración de IA, límites de tokens e integraciones con proveedores reales en un ambiente aislado.

La inicialización usa `create_all` y sentencias SQL manuales en el arranque; no se identificó un sistema de migraciones versionadas. Para cambios de esquema, adoptar migraciones controladas y probar compatibilidad/backups antes de producción.

## Referencias

- Documento técnico detallado: [documento_tecnico.docx](./documento_tecnico.docx).
- Guía de instalación: [manual_de_instalacion.md](./manual_de_instalacion.md).
- Código: `backend/` y `frontend/src/`.
