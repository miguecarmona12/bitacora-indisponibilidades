# GLPI 12 para pruebas de BITA

Este entorno independiente levanta GLPI `12.0.3` y MySQL `8.4` en Docker
Desktop. No modifica el `docker-compose.yml` principal de BITA ni comparte su
base de datos.

## Iniciar

Desde la raíz del repositorio:

```powershell
Copy-Item glpi-test\.env.example glpi-test\.env
docker compose -f glpi-test\compose.yaml --env-file glpi-test\.env up -d
```

GLPI quedará disponible en <http://localhost:8081>. La instancia instala la
base de datos automáticamente al iniciar por primera vez. Para las pruebas
locales, el usuario inicial de GLPI es `glpi`; la contraseña inicial es
`glpi`. Cambia la contraseña al ingresar. La contraseña de MySQL es solo para
la base de datos del entorno de prueba y no es la contraseña de GLPI.

## Conectar BITA

En Ajustes de BITA, configura la integración con la URL base
`http://host.docker.internal:8081` si el backend de BITA corre en Docker
Desktop; usa `http://localhost:8081` si el backend corre directamente en
Windows. Crea en GLPI el cliente OAuth2 y un usuario de servicio con perfil y
permisos para consultar tickets y publicar seguimientos/soluciones. Usa esos
datos en los campos OAuth2 de BITA y prueba la conexión antes de sincronizar
un ticket de prueba.

La integración de BITA usa OAuth2 Password Grant y la API v2 de GLPI. No uses
esta configuración de pruebas en producción. La contraseña de base de datos
tiene un valor predeterminado local; para otras configuraciones, copia
`.env.example` a `.env` y cambia `GLPI_DB_PASSWORD`.

## Detener

```powershell
docker compose -f glpi-test\compose.yaml --env-file glpi-test\.env down
```

Los datos persisten en volúmenes de Docker al detener los contenedores.
`down -v` elimina también esos volúmenes y borra la instalación de prueba.
