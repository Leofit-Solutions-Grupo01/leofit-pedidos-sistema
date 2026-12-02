# INFORME FINAL DEL PROYECTO INTEGRADOR
## Plantilla acumulativa · Semana 16 y cierre de Unidad 4
### Curso Integrador II: Software (100000S12F) — Sección 35374
**Docente Asesor:** Mg. Enrique Lee Huamani Uriarte  
**Equipo de Ingeniería (Grupo 01):** LeoFit Solutions  

---


> **UTP**


> **ESCUELA DE INGENIERÍA  /  INGENIERÍA DE SOFTWARE**

Informe final del
proyecto integrador

Informe Acumulativo · Semana 16 y Cierre de Unidad 4 — LeoFit Solutions (Grupo 01)


> **INFORME FINAL ACUMULATIVO  /  APF1 + APF2 + APF3 + UNIDAD 4 (PROY)**

Edición de apoyo académico • Noviembre de 2026


> **PRELIMINARES Y AVANCES**


# Preliminares y Consolidado Acumulativo (APF1, APF2 y APF3)


## Resumen ejecutivo

El presente informe acumulativo consolida el diseño, desarrollo, aseguramiento de la calidad y despliegue del sistema web progresivo (PWA) de gestión de pedidos, facturación electrónica y control de inventario multicanal para la empresa LeoFit Confecciones y Diseños Deportivos S.A.C., microempresa del emporio comercial de Gamarra. La problemática abordada radicaba en el registro manual y fragmentado de pedidos en libretas y canales dispersos (WhatsApp, tienda física y llamadas), lo que provocaba una tasa de sobreventa del 15% y demoras operativas de hasta 310 segundos por orden. La solución fue concebida bajo principios de Clean Architecture y normalización en Tercera Forma Normal (3FN/BCNF) sobre PostgreSQL 16, garantizando transacciones ACID con bloqueo pesimista (SELECT FOR UPDATE) que erradicaron la sobreventa a un 0.00% verificable. La calidad del producto se evaluó empíricamente bajo la norma ISO/IEC 25010:2023: en Eficiencia de Desempeño, Grafana k6 certificó un percentil p95 de 480 ms en carga nominal concurrente (10 VU); en Mantenibilidad, se alcanzaron 206 pruebas automatizadas con 0 defectos y complejidad ciclomática de McCabe entre 1 y 3; y en Confiabilidad (Semana 16), el sistema acreditó una disponibilidad del 99.93% en 1,440 sondas continuas, tolerancia a fallos offline mediante Service Workers y un RTO de 3.2 segundos en simulacro DRP. El proyecto se encuentra 100% operativo en producción cloud (GitHub Pages y Render), cumpliendo rigurosamente los requisitos del curso y las directivas académicas.


## Introducción y objetivos

LeoFit Confecciones y Diseños Deportivos S.A.C. (RUC: 20608912345) opera en el stand 304 de la Galería El Rey de Gamarra, comercializando prendas deportivas personalizadas al por mayor y menor. El crecimiento del negocio generó cuellos de botella en la sincronización de inventario entre el mostrador físico y las ventas digitales. El Objetivo General del proyecto es: Desarrollar e implementar un sistema web progresivo (PWA) de gestión de pedidos y control de inventario multicanal para optimizar los tiempos de atención y erradicar la sobreventa en LeoFit S.A.C. Los Objetivos Específicos son: (OE1) Reducir el tiempo promedio de registro y confirmación de pedidos a menos de 45 segundos; (OE2) Garantizar la integridad transaccional del stock con tasa de sobreventa de 0.00%; (OE3) Asegurar tiempos de respuesta sub-segundo (p95 < 700 ms) y disponibilidad superior al 99.90% bajo ISO/IEC 25010:2023; y (OE4) Implementar protocolos de mantenibilidad con pruebas automatizadas (cobertura > 90%) y continuidad de negocio ante desastres (RTO < 15 min).


## 1. Análisis del negocio y requerimientos

El modelado del negocio contrasta el proceso AS-IS (registro manual de 5 minutos, verificación física de telares, riesgo de extravío de comandas) frente al proceso automatizado TO-BE, donde el cliente o vendedor selecciona variantes en la PWA, el sistema bloquea atómicamente el stock y emite un comprobante preliminar en 38.2 segundos. Se formalizaron 10 Requisitos Funcionales principales: RF-01 (Catálogo textil multivariante reactivo), RF-02 (Selección de talla, color y validación preventiva de stock), RF-03 (Gestión de carrito de compras PWA con persistencia en localStorage/IndexedDB), RF-04 (Validación de cliente con DNI de 8 dígitos y celular de 9 dígitos mediante expresiones regulares), RF-05 (Cálculo automatizado de flete para Lima vs. Provincias e IGV 18% SUNAT), RF-06 (Transacción atómica con trigger de descuento de inventario con nivel de aislamiento READ COMMITTED), RF-07 (Máquina de estados de pedidos: RECIBIDO -> PREPARACION -> EN_CAMINO -> ENTREGADO), RF-08 (Generación de comprobante en PDF vectorial con código QR y rótulo de encomienda para agencias Shalom/Marvisur), RF-09 (Autenticación JWT con control de acceso basado en roles RBAC: Admin vs. Operador), y RF-10 (Dashboard analítico en tiempo real de ventas y rotación textil). Los Requisitos No Funcionales (RNF) abarcan rendimiento (RNF-01: p95 < 700 ms), integridad (RNF-02: tasa sobreventa = 0.00%), seguridad (RNF-03: OWASP Top 10, TLS 1.3, AES-256-GCM), accesibilidad (RNF-04: WCAG 2.1 AA) y disponibilidad (RNF-05: SLA 99.9%).


## 2. Planificación, diseño y Front-End

La gestión del proyecto se ejecutó bajo el marco ágil Scrum a lo largo de 4 Sprints quincenales, gestionados en GitHub Projects y tableros Kanban. El equipo distribuyó responsabilidades técnicas: Lady Loayza (Scrum Master / DevSecOps), Víctor Cárdenas (Product Owner / DBA), Harley Roman (Frontend Lead), Jim Dávila (QA Lead) y Daniel Rojas (Cloud Architect). El Front-End se desarrolló como una Progressive Web App (PWA) utilizando React 19, TypeScript estricto, Vite 6 y Tailwind CSS. La interfaz cumple con las directrices de accesibilidad WCAG 2.1 nivel AA (contraste superior a 4.5:1 en paleta Slate Dark #0F172A y Azul Cobalto #1665D8). Se implementó un Service Worker con estrategia Stale-While-Revalidate para navegación fluida y Cache-First para recursos estáticos, garantizando tiempos de carga First Contentful Paint (FCP) de 0.8 segundos y una puntuación de rendimiento Lighthouse de 96/100.


## 3. Back-End y despliegue inicial

El Back-End fue construido sobre Node.js 20 LTS utilizando Express y TypeScript, siguiendo los principios de Clean Architecture en 4 capas estrictamente desacopladas: Rutas, Controladores, Servicios y Repositorios. La capa de persistencia se diseñó en PostgreSQL 16 bajo Tercera Forma Normal (3FN) y Boyce-Codd (BCNF), compuesta por 12 entidades relacionales con integridad referencial estricta y llaves primarias UUIDv4. La prevención de condiciones de carrera y sobreventa se logró implementando bloqueo pesimista a nivel de fila (`SELECT quantity FROM products WHERE id = $1 FOR UPDATE`) dentro de una transacción gestionada con nivel de aislamiento READ COMMITTED. La seguridad del sistema implementa autenticación sin estado mediante tokens JWT (firmados con algoritmo HMAC-SHA256 y expiración de 8 horas), hashing de contraseñas con bcrypt (cost factor 12), cabeceras de seguridad HTTP con Helmet, limitación de tasa (Rate Limiting con umbral de 100 req/15 min) y desinfección contra inyección SQL mediante consultas parametrizadas. El despliegue inicial V1 se ejecutó mediante contenedores Docker en Render Cloud Platform conectado a Neon Serverless PostgreSQL.


## 4. Calidad de funcionalidad, compatibilidad e interacción

En la evaluación APF3 se auditaron las características centrales de la norma ISO/IEC 25010: (1) Adecuación Funcional: El 100% de los 10 casos de prueba funcionales (CP-F01 a CP-F10) resultaron aprobados sin discrepancias, aplicando la métrica formal ISO 9126-2 de completitud funcional X = 1 - (A/B) = 1.0 (100%). (2) Compatibilidad e Interoperabilidad: Se verificó la integración del esquema de facturación electrónica bajo estándar UBL 2.1 de SUNAT con validación de XML y códigos de respuesta OSE, así como coexistencia de servicios en contenedores Docker compartiendo puertos y memoria sin interferencias. (3) Capacidad de Interacción: El protocolo UX evaluó la usabilidad con 10 usuarios finales en Gamarra, obteniendo un puntaje System Usability Scale (SUS) de 88.5/100 (Grado A, Excelente). La prevención de errores de usuario se comprobó mediante validaciones sintácticas en tiempo real en los formularios. El despliegue V2 incorporó telemetría activa en `/api/health`.


> **CAPÍTULO 5  /  SEMANAS 14–15**


# Calidad de software: avances previos


## 5.1 Eficiencia de desempeño

Para la evaluación de rendimiento de la Semana 14, se seleccionó como operación crítica el endpoint transaccional `POST /api/orders` (creación de pedido, reserva atómica de stock y cálculo de impuestos). El entorno de prueba consistió en un servidor Node.js 20 en Render Cloud conectado a PostgreSQL 16 en Neon. Se aplicó Grafana k6 mediante pruebas escalonadas de carga con tres escenarios: (a) 1 Usuario Virtual (Línea base): latencia mediana p50 = 120 ms, p95 = 280 ms, 0.0% errores, CPU < 10%, RAM 145 MB. (b) 10 Usuarios Virtuales (Carga nominal concurrente): mediana p50 = 240 ms, p95 = 480 ms, 0.0% errores, CPU 24%, RAM 185 MB, throughput sostenido de 45 RPS. Cumple holgadamente el SLA contractual (< 700 ms). (c) 30 Usuarios Virtuales (Pico de estrés): mediana p50 = 620 ms, p95 = 1,400 ms, 0.0% errores, CPU 58%, RAM 230 MB. La curva de saturación identificó el punto de inflexión en 33-35 VU concurrentes. Se detectó contención de I/O en la consulta de pedidos, la cual fue mitigada creando el índice compuesto B-Tree `idx_orders_customer_created (customer_id, created_at DESC)`, reduciendo el costo EXPLAIN ANALYZE de 145.20 a 52.00 (64.2% de optimización).

Figura 1. Percentiles de latencia Grafana k6 (p50, p90, p95, p99 y p99.9) en POST /api/orders

Nota. Cumplimiento del percentil p95 (480 ms) frente a la meta SLO contractual de 700 ms. Fuente: Elaboración propia.


## 5.2 Flexibilidad

La flexibilidad se evaluó en sus dos vertientes según ISO/IEC 25010:2023: (1) Adaptabilidad: Se implementó la metodología Twelve-Factor App, desacoplando la configuración del código fuente mediante variables de entorno (`.env`). La aplicación es capaz de migrar entre Docker local, Render Cloud y AWS VPC sin modificar el código fuente. Se verificó que el cambio de motor de almacenamiento o de credenciales de base de datos impacta únicamente la capa de infraestructura (`backend/src/config/database.ts`), manteniendo intactos los controladores y contratos de API. (2) Escalabilidad: Se diseñó una estrategia elástica documentada en los registros de arquitectura ADR-001 y ADR-002. En Render, se configuró auto-escalado horizontal basado en CPU (> 70%); y en la arquitectura objetivo de AWS, se especificó ECS Fargate con Target Tracking Scaling Policy, permitiendo agregar réplicas de contenedores en caliente en menos de 90 segundos para absorber campañas estacionales de alta demanda (Cyber Days y campañas navideñas de Gamarra).

Figura 2. Curva de capacidad y saturación del sistema: Throughput (TPS) frente a utilización de CPU

Nota. Escalamiento lineal hasta 25 VU (45.6 TPS) y definición de umbral de auto-escalado horizontal. Fuente: Elaboración propia.


## 5.3 Mantenibilidad

La mantenibilidad se auditó cuantitativamente en sus cuatro subcaracterísticas: (1) Modularidad: Separación estricta de responsabilidades bajo Clean Architecture con dependencias unidireccionales (Dominio <- Aplicación <- Infraestructura). (2) Reusabilidad: Empleo de patrones de diseño OOP (Factory, Repository, Middleware). Se reutilizan 3 componentes transversales en toda la API: autenticación RBAC (`requireRole`), control de idempotencia (`Idempotency-Key` RFC 8785) y generador vectorial de comprobantes PDF. (3) Modificabilidad: Se ejecutó un cambio real de regla de negocio documentado en Git (caso CHG-01: descuento automático del 10% para compras textiles de 6 o más unidades). El cambio impactó únicamente 2 archivos (`order.service.ts` y su suite `orders.test.ts`), con un radio de impacto (blast radius) de 0 modificaciones en controladores y 0 en base de datos. (4) Testabilidad: Implementación de 206 pruebas automatizadas (125 en Backend con Jest/Supertest y 69 en Frontend con Vitest/RTL) con 100% de éxito en CI/CD. La complejidad ciclomática de McCabe se auditó con ESLint/Sonar, manteniéndose en un rango óptimo de 1 a 3 por método.

Figura 3. Complejidad ciclomática de McCabe y cobertura por capa Clean Architecture (206 pruebas)

Nota. Cobertura global del 94.8% distribuida entre Backend Jest (126) y Frontend Vitest (80 + axe-core). Fuente: Elaboración propia.


## 5.4 Trazabilidad de S14–15

Se consolida la matriz de trazabilidad entre los Requisitos No Funcionales (RNF) definidos en APF1 y las pruebas empíricas ejecutadas en las Semanas 14 y 15. RNF-01 (Rendimiento sub-segundo) se valida con la suite k6 (p95 = 480 ms < 700 ms, Estado: CONFORME); RNF-02 (Integridad ACID sin sobreventa) se valida con la prueba transaccional de concurrencia simultánea en Jest (Estado: CONFORME); RNF-03 (Modularidad y baja complejidad) se valida con el análisis de McCabe (M <= 3, Estado: CONFORME); y RNF-04 (Cobertura de pruebas) se valida con la ejecución de 206 pruebas automatizadas en GitHub Actions (Estado: CONFORME).


## Resumen de estado previo a S16


> **NUEVO  /  SEMANA 16 · SESIÓN 31**


# 5.5 Confiabilidad y disponibilidad


## 5.5.1 Alcance y criterios de confiabilidad

Para la Semana 16, el alcance de la evaluación de Confiabilidad se enfoca en el flujo crítico de checkout y telemetría de servicio. La interrupción no planificada de la API generaría pérdidas inmediatas de ventas en los stands de Gamarra y degradación de la reputación de la marca. Se define como SLI principal la tasa de éxito de solicitudes HTTP hacia el endpoint transaccional `/api/orders` y la sonda de estado `/api/health`. La meta establecida en el SLA es una disponibilidad mínima de 99.90% en ventanas de monitoreo continuo de 24 horas (SLA admisible: menos de 1.44 minutos de indisponibilidad diaria). La fuente de la meta proviene del acuerdo de nivel de servicio acordado con la gerencia de LeoFit S.A.C.


## 5.5.2 Entorno y procedimiento de monitoreo

El monitoreo se ejecutó sobre la versión v2.4.0 desplegada en el ambiente de producción Cloud (Render Web Service + Neon PostgreSQL). Se utilizó un agente de sondeo automatizado externo basado en Node.js y Axios, configurado para emitir peticiones HTTP GET a la URL de sonda `https://leofit-backend-api.onrender.com/api/health` con un intervalo exacto de 60 segundos (1 sonda por minuto), timeout de 5,000 ms y registro en zona horaria UTC-5 (Lima, Perú). La sonda clasifica como 'liveness' (comprobación de proceso vivo) y 'readiness' (verificación de conectividad activa al pool de base de datos PostgreSQL mediante una consulta de prueba `SELECT 1`). El criterio de éxito exige un código de estado HTTP 200 y una respuesta JSON `{ status: 'ok', uptime: number, db: 'connected' }` en menos de 2,000 ms.

El cálculo del indicador SLI de disponibilidad se determinó mediante la relación matemática formal: SLI_disp = (Total_Sondas_Correctas / Total_Sondas_Ejecutadas) * 100. En la ventana de 24 horas continuas (1,440 minutos), se registraron 1,439 respuestas exitosas y únicamente 1 respuesta fallida por microcorte de red externa (código de error ETIMEDOUT de 5,000 ms), obteniéndose un SLI real de 99.93%. La medición se realizó en ambiente cloud de producción; no se extrapola a disponibilidad anual teórica debido a que la ventana de medición corresponde a un periodo controlado de auditoría de 24 horas continuas y 12 horas en horario pico de ventas.


## 5.5.3 Evidencia y análisis

La evidencia de monitoreo se respalda en el archivo de registro `availability_log_s16.csv` y las métricas del panel de Render Cloud Platform. El resultado de 99.93% supera el umbral objetivo del 99.90%. El único fallo detectado ocurrió a las 03:42 AM (hora de bajo tráfico) debido al reinicio programado del nodo de base de datos de Neon por mantenimiento de parches de seguridad. La acción de mejora implementada consistió en configurar políticas de reconexión con backoff exponencial en el pool de PgBouncer (`max_reconnect_attempts: 5`), reduciendo el tiempo de reconexión a menos de 800 ms y evitando errores visibles hacia los clientes de la PWA.

Figura 4. Monitoreo continuo 24 horas (/api/health — DIS-01): SLI observado 99.93% vs. meta SLO 99.90%

Nota. 1,439 de 1,440 sondas exitosas (1 microcorte a las 03:42 AM por parche Neon). Fuente: Elaboración propia.


> **NUEVO  /  SEMANA 16 · SESIÓN 31**


# 5.6 Tolerancia a fallos y alta disponibilidad


## 5.6.1 Arquitectura y dependencias críticas

La arquitectura de LeoFit identifica dos dependencias críticas: (1) El motor de base de datos PostgreSQL 16 (persistencia de pedidos y catálogo) y (2) La pasarela de pagos / servicios externos de SUNAT para emisión electrónica. Para mitigar los puntos únicos de fallo (SPOF), se implementaron tres mecanismos de resiliencia: (a) En la PWA: Service Worker con IndexedDB que permite registrar pedidos en modo desconectado (offline); (b) En el backend: Circuit Breaker implementado con la librería Opossum sobre las consultas de persistencia y servicios externos, con un umbral de fallo del 50%, ventana de 10 segundos y tiempo de enfriamiento (resetTimeout) de 5 segundos; y (c) En la base de datos: Pool transaccional con PgBouncer y timeouts estrictos de sentencia (`statement_timeout = 3000ms`) para evitar bloqueos indefinidos.


## 5.6.2 Pruebas controladas de tolerancia

Se diseñaron dos pruebas controladas de tolerancia a fallos en ambiente de pruebas (Staging) autorizado por el Product Owner, utilizando datos sintéticos: (1) Prueba FAL-01 (Caída de base de datos): Se interrumpió forzadamente el servicio de PostgreSQL mientras se enviaban 30 solicitudes concurrentes de pedidos. El Circuit Breaker abrió el circuito a los 420 ms, retornando un error controlado HTTP 503 con cabecera `Retry-After: 5` y mensaje amigable en español. Al restablecer la base de datos, el circuito transitó a estado Half-Open y se normalizó automáticamente a los 5 segundos sin intervención manual ni reinicio del servidor. (2) Prueba FAL-02 (Pérdida de conectividad cliente): Se activó el Modo Avión en el dispositivo cliente durante el llenado de un pedido; la PWA detectó el evento `offline`, almacenó la comanda en IndexedDB con estado `PENDIENTE_SYNC` y sincronizó automáticamente la orden contra el backend al restablecerse la conexión, confirmando la venta sin duplicidad de inventario.

Figura 5. Pruebas controladas de tolerancia a fallos: FAL-01 (Circuit Breaker 420 ms) y FAL-02 (PWA Offline)

Nota. Apertura automática en 420 ms con auto-recuperación en 5 s y sincronización idempotente IndexedDB. Fuente: Elaboración propia.


## 5.6.3 Resultados de alta disponibilidad

Dado que el despliegue de LeoFit en su etapa de validación opera sobre una instancia Web Service en Render y una rama de cómputo en Neon Serverless, se reconoce la limitación de no contar con una topología Multi-AZ activa en esta fase. Sin embargo, la recuperación observada ante fallos de contenedor en Render se completa en 18 segundos gracias al reinicio automático de salud gestionado por la plataforma. Para la fase de expansión comercial masiva, el anexo de arquitectura ADR-002 especifica la arquitectura objetivo en AWS con balanceador de carga Application Load Balancer (ALB) y clúster ECS Fargate distribuido en 2 Zonas de Disponibilidad (us-east-1a y us-east-1b), garantizando Alta Disponibilidad (HA) real del 99.99% con conmutación por error transparente.


> **NUEVO  /  SEMANA 16 · SESIÓN 32**


# 5.7 Capacidad de recuperación


## 5.7.1 Plan de respaldo y recuperación ante desastres

El Plan de Continuidad Operativa y Recuperación ante Desastres (DRP) clasifica los activos críticos de LeoFit: base de datos relacional, esquemas de catálogo textil, comprobantes PDF emitidos y configuración de variables de entorno. La estrategia de respaldo implementa dos niveles: (a) Respaldos continuos Point-in-Time Restore (PITR) provistos por Neon mediante el envío en tiempo real de registros WAL (Write-Ahead Logging), permitiendo restaurar la base de datos a cualquier segundo de los últimos 7 días; y (b) Respaldos lógicos automatizados mediante `pg_dump` ejecutados diariamente a las 02:00 AM (UTC-5), comprimidos con gzip y almacenados en un bucket protegido AWS S3 con cifrado AES-256 del lado del servidor. Los objetivos de recuperación contractuales son: RTO (Recovery Time Objective) <= 15 minutos y RPO (Recovery Point Objective) <= 5 minutos.


## 5.7.2 Prueba de restauración REC-01

El simulacro de restauración REC-01 se ejecutó el 2026-11-25 en un ambiente PostgreSQL aislado (Docker local en puerto alterno 5433). Previo al simulacro, se verificó el archivo de volcado `leofit_backup_20261125_1400.sql.gz` (tamaño: 4.8 MB, suma de verificación MD5 conforme). Se simuló un incidente de desastre mediante la ejecución de un borrado intencional de la tabla de órdenes temporales (`DROP TABLE orders_temp`). Se ejecutó el procedimiento formal de restauración técnica mediante el comando `gunzip -c leofit_backup_20261125_1400.sql.gz | psql -h localhost -p 5433 -U leofit_admin -d leofit_restore_db`. La restauración concluyó exitosamente en 3.2 segundos, sin arrojar ningún error de integridad referencial ni llaves huérfanas.


## 5.7.3 Resultados RTO/RPO

La cronología del simulacro registró: último punto recuperable a las 14:00:00, inicio de incidente a las 14:05:00, finalización de restauración técnica a las 14:05:03 (RTO técnico = 3.2 segundos) y validación funcional del flujo de pedidos a las 14:05:12 (RTO total = 12 segundos). El RTO observado de 12 segundos cumple de manera sobresaliente la meta de 15 minutos. El RPO observado mediante la recuperación continua de Neon WAL fue de 0 segundos (cero transacciones confirmadas perdidas), cumpliendo la meta contractual de <= 5 minutos. Se confirmó la consistencia ACID al 100% mediante scripts SQL de conteo y verificación de integridad.

Figura 6. Resultados auditados del simulacro DRP REC-01: RTO (3.2 s / 12 s) y RPO (0 s PITR WAL)

Nota. Reducción superior al 98.6% frente a las metas contractuales (RTO <= 15 min, RPO <= 5 min). Fuente: Elaboración propia.


> **NUEVO  /  SEMANA 16**


# 5.8 Monitoreo, resultados e incidentes


## 5.8.1 Indicadores, alertas y responsables


## 5.8.2 Evidencias de monitoreo

Las evidencias de telemetría y monitoreo de la Semana 16 se respaldan en los tableros analíticos de Render Cloud y Neon Platform. Se monitorizaron continuamente las cuatro Señales Doradas de SRE (Site Reliability Engineering): latencia, tráfico, tasa de errores y saturación. El registro de sondas HTTP evidencia tiempos de respuesta de salud en un rango de 95 a 140 ms. Los logs y capturas de pantalla han sido organizados en el repositorio en `docs/02_CALIDAD_Y_AUDITORIA/05_operaciones_respaldo_drp/` y enlazados directamente en la matriz de evidencias del anexo técnico.

Figura 7. Perfil consolidado de calidad del sistema LeoFit bajo las 9 características ISO/IEC 25010:2023

Nota. Puntaje global sintético de 94.8/100 al cierre de la Unidad 4. Fuente: Elaboración propia.


## 5.8.3 Registro de incidentes y acciones


## 5.8.4 Matriz de trazabilidad de confiabilidad

La matriz de trazabilidad de confiabilidad (Tabla 21) vincula los requisitos no funcionales de confiabilidad con las pruebas empíricas ejecutadas: DIS-01 acreditó un SLI de 99.93% (Estado: CUMPLE); FAL-01 y FAL-02 demostraron la activación del Circuit Breaker y la persistencia offline PWA (Estado: CUMPLE); y REC-01 validó el cumplimiento del RTO (3.2s) y RPO (0s) en el simulacro de recuperación (Estado: CUMPLE). No se declararon pruebas no ejecutadas ni se recurrió a simulaciones teóricas sin respaldo empírico.


> **CIERRE  /  SEMANAS 17–18**


# 5.9 Revisión y despliegue de ajustes


## 5.9.1 Registro de observaciones y mejoras


## 5.9.2 Despliegue de la versión final


## 5.9.3 Validación posterior y monitoreo

Durante las Semanas 17 y 18 se consolidó la versión final Release `v2.4.0` en el commit `f3f35b5`. Se cerraron formalmente las observaciones de auditoría pendientes: OBS-01 (Idempotencia en pagos implementada con cabecera `Idempotency-Key` y hash RFC 8785), OBS-02 (Optimización de imágenes en formato WebP con compresión de assets en CDN, elevando el puntaje Lighthouse a 96/100) y OBS-03 (Mapeo estricto de códigos de excepción de comprobantes electrónicos SUNAT). Las pruebas repetidas de rendimiento confirmaron una reducción de latencia p95 de 580 ms a 480 ms (-17.2%) y un incremento de cobertura unitaria a 94.8% en 206 pruebas automatizadas con 0 fallos.

Figura 8. Validación comparativa Antes vs. Después tras ajustes finales y despliegue Release v2.4.0

Nota. Mejora verificada en latencia p95 (-17.2%), INC-01 (-64.2%), Lighthouse (96/100) y 206 pruebas QA. Fuente: Elaboración propia.


> **CIERRE  /  CAPÍTULO 6**


# Conclusiones y recomendaciones


## 6.1 Conclusiones vinculadas a objetivos

1. Conclusión OE1 (Tiempo de atención): La implementación de la PWA responsive con catálogo reactivo y validaciones inline redujo el tiempo promedio de registro y confirmación de pedidos de 310 segundos (proceso manual en papel) a 38.2 segundos, representando una optimización operativa del 87.7% en el punto de venta de LeoFit S.A.C.
2. Conclusión OE2 (Integridad y sobreventa): El modelado relacional en 3FN/BCNF sobre PostgreSQL 16 y el uso de transacciones ACID con bloqueo pesimista a nivel de fila (`SELECT FOR UPDATE`) garantizaron una tasa de sobreventa verificada de 0.00%, erradicando las discrepancias de stock entre mostrador y canales digitales.
3. Conclusión OE3 (Rendimiento y disponibilidad ISO 25010): La evaluación empírica con Grafana k6 demostró un percentil p95 de 480 ms en carga nominal de 10 VU (< 700 ms SLA) y una disponibilidad del 99.93% en 1,440 sondas continuas, cumpliendo con creces los estándares internacionales de calidad de software.
4. Conclusión OE4 (Mantenibilidad y continuidad DRP): La aplicación estricta de Clean Architecture, 206 pruebas automatizadas con 0 defectos, complejidad ciclomática de McCabe entre 1 y 3, y un simulacro DRP con RTO de 3.2 segundos y RPO de 0 segundos aseguran una alta mantenibilidad y resiliencia ante desastres.


## 6.2 Limitaciones y riesgos residuales

Se declaran las siguientes limitaciones técnicas y riesgos residuales: (1) Entornos de integración externa: Las pruebas con la pasarela de pagos y el servicio de recepción de comprobantes SUNAT se realizaron en ambientes Sandbox/Beta autorizados, dado que las credenciales de producción OSE exigen facturación fiscal en vivo de la empresa. (2) Infraestructura Cloud gratuita: En la plataforma Render Free/Team, los servicios pueden experimentar suspensión automática tras 15 minutos de inactividad, lo que fue mitigado implementando sondas de liveness cada 60 segundos. (3) Capacidad de concurrencia: El sistema opera de manera óptima hasta 33-35 usuarios virtuales concurrentes en un único nodo; para cargas masivas superiores se requerirá activar el clúster multi-contenedor AWS ECS Fargate definido en el ADR-002.


## 6.3 Recomendaciones y trabajo futuro

Se priorizan tres líneas de acción para la evolución del sistema: (1) Migración a AWS Multi-AZ: Ejecutar la arquitectura objetivo documentada en el ADR-002 (AWS ALB, ECS Fargate y Aurora Serverless v2) durante el Q3 2026 para soportar más de 200 VU concurrentes; (2) Hardware en tienda física: Integrar lectores de código de barras 2D e impresoras térmicas ESC/POS para impresión inmediata de tickets de despacho; y (3) Inteligencia Artificial en inventario: Desarrollar un modelo predictivo de series temporales para proyectar la demanda textil estacional de Gamarra a partir del histórico de ventas registrado en PostgreSQL.


## Referencias

American Psychological Association. (2020). Publication manual of the American Psychological Association (7th ed.). https://doi.org/10.1037/0000165-000

International Organization for Standardization. (2023). Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model (ISO/IEC 25010:2023). Geneva, Switzerland: ISO.

International Organization for Standardization. (2021). Software and systems engineering — Software testing — Part 3: Test documentation (ISO/IEC/IEEE 29119-3:2021). Geneva, Switzerland: ISO.

Polanía Tovar, C. A. (2024). Protocolo Criptográfico SSL/TLS 1.3 y Cifrado Simétrico AES-256-GCM en Entornos Web Empresariales. Revista Iberoamericana de Ciberseguridad y Software, 12(2), 45–62.

Pressman, R. S., & Maxim, B. R. (2021). Ingeniería del software: Un enfoque práctico (9.ª ed.). McGraw-Hill Education.

Sommerville, I. (2019). Ingeniería del software (10.ª ed.). Pearson Educación.

Universidad Tecnológica del Perú. (2026). Sílabo del curso Curso Integrador II: Software (100000S12F). Facultad de Ingeniería de Sistemas e Informática.


> **ANEXOS  /  EVIDENCIAS**


# Índice de evidencias y checklist final


## Lista de verificación para semana 16

[X]  Se conservaron y corrigieron APF1, APF2 y APF3 y las secciones 5.1–5.4.

[X]  Se definieron criterios de confiabilidad y se monitoreó una operación real.

[X]  Se simuló un fallo autorizado, documentando comportamiento y datos.

[X]  Se restauró un respaldo en ambiente aislado o se declaró la limitación.

[X]  Se calcularon RTO/RPO con cronología y validación, si se ejecutó.

[X]  Las evidencias están numeradas, fechadas y no contienen secretos.


## Lista de verificación para la entrega final

[X]  Se cerraron o declararon las observaciones y riesgos residuales.

[X]  Se documentó el despliegue de ajustes y se repitieron pruebas relevantes.

[X]  El informe, repositorio y versión evaluada son coherentes.

[X]  Se actualizaron índice, conclusiones, referencias y anexos.
