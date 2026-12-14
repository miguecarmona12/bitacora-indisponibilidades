# Propuesta de trabajo de grado

## Título provisional

**Integración de inteligencia artificial, GLPI y Zabbix en una plataforma web para la gestión y trazabilidad de indisponibilidades de servicios TI**

> **Borrador para revisión académica.** Completar los campos entre corchetes y adaptar la estructura, extensión y formato a las normas de la institución.

| Campo | Información |
|---|---|
| Estudiantes | [Nombres de los estudiantes] |
| Programa académico | [Nombre del programa] |
| Institución | [Nombre de la institución] |
| Director(a) | [Nombre del director o directora] |
| Duración estimada | 16 semanas |
| Fecha de inicio | Por definir |

## Resumen

La gestión de indisponibilidades de servicios de tecnologías de información requiere relacionar los reportes y el seguimiento de incidentes con información de monitoreo y gestión de servicios. Cuando estos datos se mantienen en herramientas separadas, los equipos pueden tener que registrar información varias veces, correlacionar eventos manualmente y consultar distintas fuentes para reconstruir lo ocurrido.

Este trabajo propone evolucionar la plataforma web Bitácora de Indisponibilidades mediante tres líneas de integración: consolidar las capacidades existentes de inteligencia artificial para apoyar el análisis y registro de incidentes; sincronizar información de tickets con GLPI, incluyendo la aplicación automática de una plantilla de solución cuando se cierre en la bitácora un incidente asociado; e integrar eventos de Zabbix con las indisponibilidades. La solución conservará la bitácora como interfaz central de seguimiento, con validación humana de las recomendaciones de IA y trazabilidad de las operaciones de integración.

El desarrollo se organizará en 16 semanas: levantamiento y diseño, tres fases técnicas consecutivas, validación integrada y cierre documental. Como resultado se espera un prototipo funcional, documentado y evaluado en un entorno de pruebas controlado.

**Palabras clave:** gestión de incidentes, indisponibilidad, inteligencia artificial, GLPI, Zabbix, integración de sistemas, monitoreo TI.

## 1. Planteamiento del problema

La plataforma Bitácora de Indisponibilidades centraliza el registro y seguimiento de incidentes relacionados con servicios TI. Sin embargo, la información de soporte y operación puede encontrarse también en plataformas externas: GLPI para la gestión de servicios y tickets, y Zabbix para el monitoreo de infraestructura y la generación de eventos.

La falta de intercambio controlado entre estas fuentes puede ocasionar duplicidad de registros, demora en la correlación de eventos con incidentes, mayor esfuerzo de transcripción y dificultad para conservar un historial unificado. Adicionalmente, el análisis inicial de reportes puede requerir tareas repetitivas de lectura, clasificación y elaboración de resúmenes.

En el código actual del proyecto se identifican servicios de backend para análisis, conversación y registro asistidos por IA, con configuración para proveedores compatibles con Gemini y OpenAI. Estas capacidades requieren consolidación, configuración segura y validación dentro del flujo de usuario. En la revisión de la base de código no se encontraron integraciones implementadas con GLPI ni Zabbix; por tanto, estas se plantean como desarrollos del proyecto y su viabilidad dependerá de disponer de instancias de prueba, credenciales y permisos de API.

### Pregunta de investigación o desarrollo

¿Cómo integrar capacidades de inteligencia artificial, GLPI y Zabbix en la plataforma Bitácora de Indisponibilidades para facilitar el registro, la sincronización, la correlación y la trazabilidad de incidentes de servicios TI?

## 2. Justificación

La propuesta busca reducir la fragmentación del seguimiento de indisponibilidades mediante un punto de consulta que relacione la bitácora con los procesos de mesa de ayuda y los eventos de monitoreo. La asistencia de IA puede agilizar el análisis de descripciones y la preparación de registros; la sincronización con GLPI puede reflejar los cambios del ticket y aplicar una solución estandarizada cuando se cierre el incidente asociado; y Zabbix puede aportar contexto técnico al seguimiento.

El proyecto también ofrece un caso práctico de interoperabilidad entre aplicaciones web y servicios externos, aplicando autenticación de API, manejo de credenciales, transformación de datos, control de errores, registro de auditoría y pruebas de integración. La automatización propuesta será asistida y verificable; no pretende sustituir el criterio de los operadores ni convertir recomendaciones de IA en cambios autónomos de producción.

## 3. Objetivos

### Objetivo general

Integrar y validar capacidades de inteligencia artificial, GLPI y Zabbix en la plataforma Bitácora de Indisponibilidades para apoyar el registro, la sincronización, la correlación y la trazabilidad de incidentes de servicios TI.

### Objetivos específicos

1. Analizar los procesos actuales de registro y seguimiento de indisponibilidades, la arquitectura de la plataforma y las interfaces de integración disponibles en GLPI y Zabbix.
2. Consolidar el uso de los servicios existentes de IA para apoyar el análisis de descripciones y el registro asistido de incidentes, con revisión y confirmación por parte del usuario.
3. Implementar la sincronización bidireccional acordada entre la bitácora y GLPI, relacionar incidentes con tickets mediante el número de caso y aplicar una plantilla de solución al ticket cuando se cierre el incidente asociado en la bitácora.
4. Implementar la recepción y correlación de eventos de Zabbix con los incidentes registrados en la bitácora.
5. Evaluar las integraciones mediante pruebas funcionales, de interoperabilidad, seguridad básica y aceptación en un entorno controlado.

## 4. Alcance

### Incluye

- Levantamiento de requisitos, casos de uso, arquitectura y mapeo de datos.
- Configuración de la IA a través de variables de entorno y servicios del backend; protección de credenciales fuera del repositorio.
- Interfaz para solicitar análisis asistido de información relacionada con un incidente y presentar resultados editables antes de registrarlos.
- Conector con GLPI para asociar un incidente a un ticket existente mediante el número de caso, reflejar los campos de seguimiento acordados y aplicar una plantilla de solución cuando el incidente vinculado se cierre en la bitácora.
- Conector con Zabbix para recibir eventos seleccionados y asociarlos a servicios, hosts o incidentes mediante reglas configurables.
- Registro de resultados de integración, errores relevantes e identificadores externos necesarios para la trazabilidad.
- Pruebas con instancias y datos de demostración, documentación técnica y guía de uso.

### No incluye en esta versión

- Despliegue productivo en una organización o migración de datos de producción.
- Administración completa de GLPI o Zabbix desde la bitácora.
- Sincronización bidireccional irrestricta de todos los campos o entidades de esas plataformas.
- Decisiones automáticas de cierre, priorización definitiva o remediación de infraestructura basadas exclusivamente en IA o alertas.
- Garantía de disponibilidad de servicios externos, modelos de IA, licencias, redes o credenciales proporcionados por terceros.

El mapeo de campos, las reglas para resolver cambios simultáneos y el diseño de la plantilla de solución se acordarán en la fase de levantamiento, según las versiones instaladas, las API habilitadas y los permisos disponibles. El cierre automático en GLPI se disparará al cerrar en Bitácora un incidente con un número de caso asociado; no se disparará al capturar o guardar por primera vez dicho número.

## 5. Propuesta de solución

La plataforma mantendrá la arquitectura existente de frontend, backend y base de datos. El backend actuará como intermediario entre la interfaz, los modelos de IA, GLPI y Zabbix. Las credenciales de integración se gestionarán mediante configuración del entorno y no se expondrán al navegador.

```mermaid
flowchart LR
    U[Operador TI] --> F[Frontend Bitácora]
    F --> B[Backend API]
    B <--> DB[(Base de datos)]
    B <--> AI[Proveedor de IA]
    B <--> G[GLPI - tickets]
    Z[Zabbix - eventos] --> B
    B --> L[Auditoría y registros de integración]
    B --> F
```

### Flujo propuesto

1. El operador registra una indisponibilidad o consulta un evento recibido desde Zabbix.
2. Si lo desea, solicita a la IA un análisis o resumen; revisa y corrige la sugerencia antes de incorporarla a la bitácora.
3. El operador registra en la bitácora el número de un ticket existente de GLPI; la plataforma valida el ticket y lo vincula al incidente.
4. Los cambios en los campos de seguimiento acordados se reflejan entre GLPI y la bitácora conforme a reglas de sincronización definidas.
5. Cuando el operador cierra en la bitácora un incidente vinculado, el backend aplica al ticket de GLPI la plantilla de solución acordada y actualiza su estado. La operación es idempotente y su resultado queda registrado; si GLPI no está disponible o rechaza la operación, el sistema informa el fallo y permite reintentar sin indicar un cierre exitoso que no ocurrió.
6. Los eventos elegidos de Zabbix se reciben mediante el mecanismo disponible en la instancia, se validan y se correlacionan con los registros de la bitácora.
7. La plataforma conserva los identificadores externos, las marcas de tiempo y el resultado de las operaciones para facilitar el seguimiento.

## 6. Fases de desarrollo

### Fase 1. Consolidación de la integración con IA — semanas 3 a 6

Partiendo de los servicios de backend de IA ya presentes, se revisarán los contratos y el flujo de usuario, se validará la configuración de proveedor y modelo, se conectará o completará la experiencia en frontend y se incorporarán controles de error y validación humana. Las salidas serán sugerencias editables, no acciones automáticas.

**Entregables:** flujo de análisis asistido integrado; configuración documentada y segura; pruebas de los casos de análisis y registro asistido; evidencia de revisión humana.

### Fase 2. Integración bidireccional con GLPI — semanas 7 a 10

Se verificará la versión y API disponibles en el entorno de pruebas. Se acordarán el mapeo bidireccional de campos y la plantilla de solución; se desarrollará el conector autenticado para validar y vincular un ticket existente mediante el número de caso, reflejar cambios en los campos acordados y aplicar la solución al ticket cuando se cierre el incidente asociado en la bitácora. Se definirán idempotencia, reglas ante cambios simultáneos y respuestas ante fallos o indisponibilidad de GLPI, sin perder el registro local.

**Entregables:** configuración del conector; mapeo bidireccional aprobado; plantilla de solución acordada; asociación por número de caso; flujo de sincronización y cierre; pruebas de autorización, idempotencia, errores, reintentos y trazabilidad.

### Fase 3. Integración con Zabbix — semanas 11 a 14

Se verificará la versión y los métodos de recepción disponibles. Se seleccionarán los eventos pertinentes, se definirá su correspondencia con los datos de la bitácora y se implementará su recepción, validación y correlación. Se tratarán duplicados y eventos repetidos de acuerdo con una clave de correlación acordada.

**Entregables:** configuración del conector; criterios de selección y correlación; recepción de eventos de prueba; controles contra duplicados; pruebas de error y trazabilidad.

### Validación y cierre — semanas 15 y 16

Se ejecutarán pruebas de extremo a extremo, se corregirán defectos encontrados, se recopilará evidencia y se completarán la documentación, las conclusiones y la presentación del trabajo.

## 7. Metodología

Se propone un enfoque aplicado y de desarrollo tecnológico, con entregas iterativas. Cada fase tendrá una revisión de requisitos, una implementación incremental y una demostración en ambiente de pruebas. Antes de iniciar los conectores se verificarán las versiones de GLPI y Zabbix, el acceso a sus API y la disponibilidad de credenciales con permisos mínimos.

Las actividades incluirán:

1. Especificación de requisitos funcionales y no funcionales y criterios de aceptación.
2. Diseño de contratos, mapeos, secuencias y manejo de errores.
3. Implementación en ramas controladas y revisión de cambios.
4. Pruebas unitarias y de integración con datos no productivos.
5. Pruebas integradas de los flujos principales y registro de resultados.
6. Documentación de configuración, instalación, uso y limitaciones.

## 8. Cronograma y diagrama de Gantt

El cronograma es relativo y no fija fechas calendario. **S1** corresponde a la primera semana desde la fecha de inicio que acuerden estudiantes y dirección. Las barras indican semanas estimadas de trabajo.

```text
Actividad                         | 01  02  03  04  05  06  07  08  09  10  11  12  13  14  15  16
Levantamiento y diagnóstico       | ██  ██  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··
Diseño de arquitectura y pruebas  | ██  ██  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··
Fase 1: integración con IA        | ··  ··  ██  ██  ██  ██  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··
Fase 2: integración con GLPI      | ··  ··  ··  ··  ··  ··  ██  ██  ██  ██  ··  ··  ··  ··  ··  ··
Fase 3: integración con Zabbix     | ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ██  ██  ██  ██  ··  ··
Pruebas integradas y correcciones | ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ██  ··
Documentación y sustentación      | ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ··  ██  ██
Seguimiento y gestión de riesgos  | ██  ██  ██  ██  ██  ██  ██  ██  ██  ██  ██  ██  ██  ██  ██  ██
```

| Semana | Actividad principal | Hito / evidencia |
|---|---|---|
| 1–2 | Levantamiento, diagnóstico, alcance, mapeo de datos, arquitectura y plan de pruebas | Requisitos y diseño validados |
| 3–4 | Configuración, revisión de contratos e integración del flujo de IA | Primer flujo de análisis asistido |
| 5–6 | Validaciones, manejo de errores y pruebas de IA | Fase de IA demostrable |
| 7–8 | Verificación de API de GLPI, autenticación, mapeo bidireccional y diseño de plantilla | Conector inicial con GLPI |
| 9–10 | Asociación por número de caso, sincronización y cierre con plantilla; pruebas de GLPI | Fase de GLPI demostrable |
| 11–12 | Verificación de API de Zabbix, recepción y filtrado de eventos | Primer evento de prueba correlacionado |
| 13–14 | Reglas de correlación, control de duplicados y pruebas de Zabbix | Fase de Zabbix demostrable |
| 15 | Pruebas de extremo a extremo y correcciones prioritarias | Evidencias de aceptación |
| 16 | Documentación final, conclusiones y preparación de sustentación | Entrega académica y demostración |

La documentación y la gestión de riesgos se mantienen durante todo el ciclo. Si las API de prueba o las credenciales no están disponibles al inicio, el cronograma deberá revisarse junto con la dirección.

## 9. Criterios de aceptación propuestos

Los siguientes criterios son metas iniciales para acordar y medir en el entorno de prueba; no representan resultados ya obtenidos:

1. Los casos de uso acordados para las tres integraciones se ejecutan satisfactoriamente en el entorno de prueba, y cada uno cuenta con evidencia reproducible.
2. El resultado de IA se muestra como sugerencia editable y requiere confirmación humana antes de guardarse en la bitácora.
3. Un incidente puede vincularse con un ticket existente de GLPI mediante el número de caso y reflejar los campos y estados acordados en ambas plataformas.
4. Al cerrar en la bitácora un incidente vinculado, se aplica una sola vez la plantilla de solución acordada al ticket de GLPI. Si la operación falla, se reporta como pendiente o fallida y se puede reintentar; no se presenta falsamente como completada.
5. Los eventos de Zabbix seleccionados pueden recibirse y correlacionarse conforme a las reglas acordadas; las repeticiones no crean duplicados no deseados.
6. Una credencial inválida, una respuesta no disponible o un dato no válido producen un error controlado y dejan evidencia operativa útil para su diagnóstico.
7. Las credenciales no se incluyen en el frontend ni en el control de versiones.
8. Se entregan guía de configuración, instrucciones de ejecución, descripción de mapeos y resultados de pruebas.

## 10. Riesgos y mitigaciones

| Riesgo | Impacto posible | Mitigación propuesta |
|---|---|---|
| No disponer de instancias de prueba o credenciales de GLPI/Zabbix | Retraso o imposibilidad de probar el conector real | Gestionar accesos durante las semanas 1–2 y acordar un ambiente alternativo o simulador para pruebas de contrato |
| Diferencias de versión, permisos o configuración de API | Incompatibilidad de endpoints y datos | Confirmar versiones y probar autenticación/API antes de cerrar el diseño |
| Fallo al aplicar la solución en GLPI después del cierre en la bitácora | Diferencia entre el estado del incidente local y el ticket externo | Registrar explícitamente el estado de sincronización, informar el fallo y permitir reintento idempotente |
| Conflicto al modificarse el mismo campo en ambas plataformas | Sobrescritura de datos o estados inconsistentes | Acordar autoridad por campo, reglas de precedencia y auditoría de cambios durante el levantamiento |
| Límites de consumo, costo o disponibilidad del proveedor de IA | Fallos o restricciones del análisis asistido | Configurar límites, reportar fallas explícitamente y conservar el registro manual como alternativa |
| Eventos repetidos o datos insuficientes para correlacionar | Tickets o incidentes duplicados, asociaciones incorrectas | Definir una clave de idempotencia y reglas de correlación revisables en conjunto con los usuarios |
| Exposición de tokens o datos sensibles | Acceso no autorizado o divulgación | Usar variables de entorno/secretos, permisos mínimos, no registrar tokens y emplear datos de prueba |
| Crecimiento del alcance o demora en aprobaciones | Afectación al cronograma de 16 semanas | Priorizar flujos mínimos verificables y aprobar cambios de alcance con dirección |

## 11. Recursos y dependencias

- Repositorio y ambiente de desarrollo de Bitácora de Indisponibilidades.
- Docker Desktop o entorno equivalente para ejecutar la solución.
- Instancia de pruebas de GLPI con usuario/API token de alcance mínimo.
- Instancia de pruebas de Zabbix con API habilitada y eventos de demostración.
- Credencial de un proveedor de IA y condiciones de uso compatibles con los datos de prueba.
- Acompañamiento del director del trabajo y, de ser posible, un usuario técnico que valide los flujos.
- Tiempo de desarrollo, pruebas y documentación distribuido en las 16 semanas propuestas.

## 12. Consideraciones de seguridad, ética y privacidad

Las pruebas utilizarán datos sintéticos o autorizados. No se enviarán a proveedores de IA datos personales, credenciales ni información institucional sensible sin autorización y evaluación previa. La configuración mantendrá tokens y claves fuera del cliente web y del repositorio. Se aplicará el principio de mínimo privilegio a las cuentas de integración. Las recomendaciones de IA deberán ser verificadas por una persona y no se presentarán como diagnóstico definitivo.

## 13. Resultados esperados

- Una versión demostrable de Bitácora de Indisponibilidades con los tres flujos de integración propuestos.
- Integración asistida de IA que permita analizar información relevante y preparar datos de incidentes con validación humana.
- Relación trazable entre los incidentes de la bitácora y tickets de GLPI, con sincronización de campos acordados y aplicación de la plantilla de solución al cerrar el incidente desde la bitácora.
- Recepción y correlación controlada de eventos seleccionados de Zabbix.
- Pruebas, documentación técnica y guía de uso y configuración.
- Evidencias y análisis de resultados que permitan valorar el cumplimiento de los objetivos del trabajo.

## 14. Referencias técnicas iniciales

- Repositorio del proyecto: [Bitácora de Indisponibilidades](https://github.com/miguecarmona12/bitacora-indisponibilidades).
- Documentación oficial de GLPI: [https://glpi-user-documentation.readthedocs.io/](https://glpi-user-documentation.readthedocs.io/).
- Documentación oficial de la API de Zabbix: [https://www.zabbix.com/documentation/current/en/manual/api](https://www.zabbix.com/documentation/current/en/manual/api).
- Documentación del proveedor de IA seleccionado y de su API, por definir al confirmar proveedor y modelo.

> Antes de presentar la propuesta, confirmar con la dirección si el formato institucional exige antecedentes, marco teórico, presupuesto, bibliografía en una norma específica u otros apartados, y ajustar los criterios de aceptación al acceso real a GLPI y Zabbix.
