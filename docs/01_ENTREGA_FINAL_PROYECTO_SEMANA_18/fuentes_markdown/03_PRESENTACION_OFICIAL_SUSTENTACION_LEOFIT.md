# LeoFit Solutions - Presentación Oficial de Sustentación Final de Ingeniería
## Sistema de Gestión de Pedidos y Control de Inventario Multicanal (Ciclo 2026-I)
**Asignatura:** Curso Integrador II: Software (100000S12F) · **Docente Asesor:** Ing. Enrique Lee Huamani Uriarte  
**Equipo de Ingeniería:** Grupo 01 (Lady Loayza, Victor Cardenas, Harley Roman, Jim Davila, Daniel Rojas)  
**Entregable Oficial:** Semana 18 · Sustentación Final de Grado · Formato Widescreen 16:9 (25 Diapositivas)  

---

## Diapositiva 01
### UNIVERSIDAD TECNOLOGICA DEL PERU (UTP)  |  CURSO INTEGRADOR II: SOFTWARE

LEOFIT SOLUTIONS  
Plataforma Omnicanal de Pedidos, Stock ACID y Facturacion SUNAT  

Sustentacion Final - Release v2.4.0  |  Empresa: LeoFit Confecciones S.A.C. (Gamarra, Lima)  

### 206 Pruebas OK

### 126 BE + 80 FE (100%)

### SLI 99.93%

### 1,439 / 1,440 sondas

### p95 = 480 ms

### Meta SRE <= 700 ms

### RTO 3.2 s / RPO 0 s

### Neon PITR WAL activo

EQUIPO DE INGENIERIA (GRUPO 01):  
- Lady Luz Loayza Rodriguez (U22221489) - Scrum Master / DevSecOps
- Victor Leandro Cardenas Fernandez (U19217414) - Product Owner / DBA
- Harley Anthony Roman Delgado (U21313032) - Frontend PWA / UI-UX
- Jim Alessandro Davila Morales (U18206081) - QA Lead / Backend
- Daniel Enrique Rojas Sanchez (U21214627) - Business Analyst / Cloud

DATOS ACADEMICOS Y STACK:  
- Docente Asesor: Ing. Enrique Lee Huamani Uriarte
- Frontend: React 19 + Vite 6 + PWA (GitHub Pages)
- Backend: Node 20 + Express 4 + TS (Render Cloud)
- Base de Datos: Neon Serverless PostgreSQL 16 (BCNF)

> **Notas del Orador:**  
> SLIDE 1 - PORTADA:  
> Buenas noches estimado docente asesor Ing. Enrique Lee Huamani y miembros del jurado. Presentamos LeoFit Solutions Release v2.4.0, una plataforma PWA omnicanal con backend transaccional ACID, facturacion electronica SUNAT UBL 2.1, pasarela Culqi con webhooks HMAC-SHA256 y 206 pruebas automatizadas en verde.  

---

## Diapositiva 02
### 1. CONTEXTO OPERATIVO Y TRANSFORMACION

### De Cuadernos Manuales (AS-IS) al Flujo Digital Automatizado (BPMN TO-BE)

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 2 / 24

-92% Tiempo de Ciclo

### De 25 min manual a 38.2 s

### 0% Sobreventa Textil

### Bloqueo pesimista FOR UPDATE

### Despacho Dual

### Motorizado Lima + Encomienda

### Trazabilidad 24/7

### Tracking publico sin login

> **Notas del Orador:**  
> SLIDE 2 - MODELO TO-BE:  
> LeoFit Confecciones en Gamarra sufria sobreventa de tallas y retrasos al gestionar pedidos por WhatsApp y cuadernos. Este diagrama BPMN TO-BE muestra como automatizamos los 4 carriles: Cliente PWA, Motor Core ACID, Almacen Kanban y Courier, reduciendo el registro de pedidos de 25 minutos a 38.2 segundos promedio.  

---

## Diapositiva 03
### 2. ARQUITECTURA DE SOFTWARE

### Arquitectura Logica de 3 Capas y Protocolos de Comunicacion (v2.4.0)

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 3 / 24

### Presentacion PWA

### React 19 + WCAG 2.1 AA

### Aplicacion Clean Arch

### Express 4 + Zod + Circuit Breaker

### Persistencia ACID

### Neon PostgreSQL 16 + PgBouncer

> **Notas del Orador:**  
> SLIDE 3 - ARQUITECTURA LOGICA:  
> La solucion aplica Clean Architecture en 3 capas desacopladas. La capa de presentacion se comunica via HTTPS/JSON con Bearer JWT e Idempotency-Key; la capa de aplicacion aisla middlewares de seguridad y casos de uso; y la capa de datos ejecuta SQL parametrizado sobre Neon PostgreSQL 16.  

---

## Diapositiva 04
### 2. FLUJOS DE COMUNICACION ENTRE SECCIONES

### Mapa Maestro: Como se Comunican las 6 Secciones del Sistema (End-to-End)

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 4 / 24

### 6 Secciones Integradas

### Login, Catalogo, Pedidos, Pagos, SUNAT, BI

### Contratos Tipados

### services/api.ts -> Express 4 + Zod

### Integridad Total

### 206 pruebas (126 BE + 80 FE) OK

> **Notas del Orador:**  
> SLIDE 4 - COMUNICACION ENTRE SECCIONES (PREGUNTA DEL PROFESOR):  
> Aqui mostramos de extremo a extremo como se comunica cada una de las 6 secciones de la aplicacion. Login usa /auth/login y rotacion /auth/refresh; Catalogo consulta /products y ajusta stock; Pedidos envia POST /orders con Idempotency-Key RFC 8785; Pagos concilia webhooks Culqi con HMAC-SHA256; Facturacion emite UBL 2.1 con Circuit Breaker; y Dashboard/Rastreo consumen vistas SQL y cache de 5 minutos.  

---

## Diapositiva 05
### 2. FLUJOS DE COMUNICACION - FRONTEND

### Arquitectura Interna del Frontend PWA y Comunicacion con la API REST

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 5 / 24

### 6 Vistas RBAC

### AuthGuard por rol ADMIN / OPERADOR

### AppContext + api.ts

### Cache 5 min y refresh silencioso

### pdfGenerator Blob

### 0 document.write / 0 XSS

### Offline First

### Service Worker + IndexedDB

> **Notas del Orador:**  
> SLIDE 5 - ARQUITECTURA INTERNA FRONTEND:  
> Las 6 vistas React no llaman directamente al servidor: despachan acciones a AppContext, que coordina services/api.ts (inyectando JWT e Idempotency-Key), normaliza DTOs en mappers.ts y genera comprobantes imprimibles de forma segura via Blob URL sin riesgos XSS.  

---

## Diapositiva 06
### 2. FLUJOS DE COMUNICACION - BACKEND

### Flujo Interno del Backend: Middlewares, Dominio y Transaccion ACID

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 6 / 24

### Cadena de Seguridad

### Helmet + CORS + RateLimit + JWT + Zod

### Idempotencia RFC 8785

### Evita duplicados ante reintentos de red

### Bloqueo Pesimista

### SELECT FOR UPDATE anti-sobreventa (409)

> **Notas del Orador:**  
> SLIDE 6 - FLUJO INTERNO BACKEND:  
> Cada peticion POST /api/orders recorre 4 etapas deterministas: llega con JWT e Idempotency-Key, atraviesa los middlewares de seguridad y validacion Zod, entra al OrderService y ejecuta una transaccion ACID en Neon PostgreSQL con bloqueo pesimista SELECT FOR UPDATE y triggers de descuento de stock.  

---

## Diapositiva 07
### 2. FLUJOS DE COMUNICACION - SECUENCIA

### Secuencia End-to-End: Pedido ACID, Webhook Culqi y Factura SUNAT

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 7 / 24

### Pasos 1-6 (Sincrono)

### Creacion de pedido y reserva ACID

### Pasos 7-8 (Asincrono)

### Webhook Culqi verificado con HMAC

### Pasos 9-10 (Fiscal)

### XML UBL 2.1 + CDR + PDF seguro

> **Notas del Orador:**  
> SLIDE 7 - DIAGRAMA DE SECUENCIA END-TO-END:  
> En 10 pasos trazables mostramos el flujo completo: primero la creacion sincrona del pedido con descuento atomico de stock (HTTP 201 o 409); luego la notificacion asincrona del webhook de Culqi validada en tiempo constante; y finalmente la emision del comprobante electronico SUNAT UBL 2.1 protegido por Circuit Breaker.  

---

## Diapositiva 08
### 2. FLUJOS DE COMUNICACION - CICLO TRANSACCIONAL

### Maquina de Estados UML 2.5: Roles RBAC, Guardias y Efectos ACID

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 8 / 24

### 4 Estados Operativos

### RECIBIDO -> PREPARACION -> EN_CAMINO -> ENTREGADO

### Cancelacion Solo ADMIN

### HTTP 403 a Operador / HTTP 409 si Entregado

### Restitucion Atomica

### Trigger devuelve stock + order_status_history

> **Notas del Orador:**  
> SLIDE 8 - MAQUINA DE ESTADOS UML 2.5:  
> Esta maquina de estados define con rigor de ingenieria quien dispara cada transicion, que guardias aplica el backend y que efecto ACID ocurre en base de datos. La cancelacion esta restringida a ADMIN, bloqueada con HTTP 409 una vez ENTREGADO y restituye automaticamente el inventario.  

---

## Diapositiva 09
### 3. DECISIONES DE ARQUITECTURA (ADR-001)

### Topologia Cloud en Produccion: GitHub Pages + Render + Neon PostgreSQL 16

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 9 / 24

### Costo MVP Actual

### S/ 0.00 / mes (FinOps optimizado)

### Portabilidad Docker

### 0 vendor lock-in (PostgreSQL 16 puro)

### Disparador a AWS

### > 500 pedidos/dia o SLA > 99.95%

> **Notas del Orador:**  
> SLIDE 9 - ADR-001 TOPOLOGIA ACTUAL:  
> Para la etapa MVP de una PyME textil en Gamarra, ADR-001 justifica GitHub Pages CDN + Render Web Service + Neon Serverless PostgreSQL 16 con costo cero mensual y 99.93% de disponibilidad verificada. Todo corre en Docker estandar y SQL puro, listo para migrar sin reescribir codigo.  

---

## Diapositiva 10
### 4. ARQUITECTURA OBJETIVO EN ESCALA (ADR-002)

### Maquetacion 100% Nativa en AWS: VPC Multi-AZ, ECS Fargate y RDS

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 10 / 24

### Aislamiento de Red

### Subred Publica (ALB) + Privadas (App/BD)

### Alta Disponibilidad

### ECS Fargate Auto Scaling + RDS Multi-AZ

### Complementos Externos

### OSE Nubefact + Culqi (no se reinventan)

> **Notas del Orador:**  
> SLIDE 10 - ADR-002 ARQUITECTURA OBJETIVO AWS:  
> Si LeoFit supera los 500 pedidos diarios o requiere SLA superior al 99.95%, esta arquitectura objetivo despliega el mismo contenedor Docker en ECS Fargate Multi-AZ y la misma base PostgreSQL 16 en Amazon RDS Multi-AZ, manteniendo OSE Nubefact y Culqi como servicios especializados.  

---

## Diapositiva 11
### 5. INTEROPERABILIDAD TRIBUTARIA Y PAGOS

### Flujos Externos Auditados: Pasarela Culqi (PCI-DSS) y SUNAT (UBL 2.1)

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 11 / 24

### PCI-DSS SAQ-A

### Tokenizacion en cliente (0 PAN en BD)

### Contrato Culqi + HMAC

### 24 pruebas automatizadas (PR #69)

### SUNAT UBL 2.1

### 23 pruebas + Circuit Breaker ante caida OSE

> **Notas del Orador:**  
> SLIDE 11 - PAGOS CULQI Y FACTURACION SUNAT:  
> Arriba: el flujo de pago tokeniza tarjetas en el cliente (PCI-DSS SAQ-A) y concilia webhooks con firma HMAC-SHA256 en tiempo constante. Abajo: el motor tributario genera Boletas y Facturas UBL 2.1 con IGV exacto y Circuit Breaker para no detener ventas si el OSE externo falla.  

---

## Diapositiva 12
### 6. SEGURIDAD Y CONTROL DE ACCESO

### Principio de Minimo Privilegio (RBAC) y Blindaje Criptografico OWASP

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 12 / 24

### 0 Secretos Fijos

### Fail-Fast JWT + .env parametrizado

### 0 Vulnerabilidades

### npm audit SAST 0 criticas / 0 altas

### Proteccion Anti-XSS

### pdfGenerator Blob + Helmet CSP

> **Notas del Orador:**  
> SLIDE 12 - RBAC Y SEGURIDAD:  
> Aplicamos control de acceso estricto por rol: el Administrador gestiona catalogo, stock, anulaciones y facturacion; el Operador solo registra y avanza despachos, recibiendo HTTP 403 en rutas administrativas. Todo respaldado por TLS 1.3, bcrypt, JWT Fail-Fast y SQL parametrizado.  

---

## Diapositiva 13
### 7. CALIDAD DE SOFTWARE (ISO/IEC 25010:2023)

### Evaluacion Integral de las 8 Caracteristicas de Calidad (Indice 93.4%)

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 13 / 24

### Indice Global 93.4%

### Todas las caracteristicas >= 88%

### Usabilidad SUS 88.5

### Grado A + 11 tests axe-core WCAG 2.1

### Madurez 100%

### 206 / 206 pruebas aprobadas (0 fallos)

> **Notas del Orador:**  
> SLIDE 13 - RADAR ISO/IEC 25010:2023:  
> Evaluamos el producto bajo las 8 caracteristicas de ISO/IEC 25010:2023, alcanzando un indice global de 93.4%. Destacan Seguridad (96%), Confiabilidad (95%), Compatibilidad (94%) y Usabilidad certificada con SUS 88.5/100 y axe-core WCAG 2.1 AA.  

---

## Diapositiva 14
### 8. CALIDAD DE RENDIMIENTO (SEMANA 14)

### Pruebas de Carga k6: Percentiles de Latencia p50 / p95 / p99 vs Meta SRE

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 14 / 24

### p95 = 480 ms

### 31% por debajo de meta SRE (700 ms)

### p50 = 240 ms

### Respuesta fluida en flujo nominal

### 0.00% Error HTTP

### Cero fallos bajo carga sostenida

> **Notas del Orador:**  
> SLIDE 14 - RENDIMIENTO k6 PERCENTILES:  
> En la Semana 14 sometimos la API a pruebas de carga con k6. El percentil p95 se situo en 480 ms, muy por debajo del umbral SRE de 700 ms, con mediana de 145 ms y 0% de errores HTTP.  

---

## Diapositiva 15
### 8. CALIDAD DE RENDIMIENTO (SEMANA 14)

### Curva de Saturacion (Stress) y Estabilidad Prolongada (Soak Test)

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 15 / 24

### Punto de Quiebre

### 33-35 VUs (limite SRE 70% CPU)

### Throughput Maximo

### ~47 TPS sostenidos (PgBouncer)

### Soak Test 60 min

### 0 memory leaks / Heap < 185 MB

> **Notas del Orador:**  
> SLIDE 15 - SATURACION Y SOAK TEST:  
> A la izquierda, la curva de estres demuestra estabilidad hasta 100 usuarios virtuales concurrentes (58 req/s) antes del punto de saturacion de CPU. A la derecha, la prueba soak prolongada confirma estabilidad de memoria sin degradacion progresiva de latencia.  

---

## Diapositiva 16
### 9. CALIDAD DE MANTENIBILIDAD (SEMANA 15)

### Complejidad Ciclomatica McCabe y Cobertura por Capa Clean Architecture

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 16 / 24

### McCabe 1 a 3

### Umbral <= 4 (codigo simple y legible)

### 0 Ciclos

### Dependencias unidireccionales limpias

### Cobertura > 80%

### 100% en rutas, validadores y crypto

> **Notas del Orador:**  
> SLIDE 16 - MANTENIBILIDAD SEMANA 15:  
> El analisis estatico confirma complejidad ciclomatica de McCabe entre 1 y 3 en todos los modulos criticos (meta <= 4), cero dependencias circulares y una cobertura superior al 80% en capas de dominio y 100% en validadores y criptografia.  

---

## Diapositiva 17
### 10. CONFIABILIDAD Y RESILIENCIA (SEMANA 16)

### Disponibilidad Empirica (SLI 99.93%) y Tolerancia a Fallos (Circuit Breaker)

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 17 / 24

### SLI = 99.93%

### 1,439 / 1,440 sondas OK (SLO 99.5%)

### Error Budget

### 86% del presupuesto aun disponible

### Chaos Testing

### 50% fallos OSE -> 0 caidas en API

> **Notas del Orador:**  
> SLIDE 17 - CONFIABILIDAD Y CIRCUIT BREAKER:  
> A la izquierda, el monitoreo continuo de 24 horas certifico un SLI de 99.93%, superando nuestro SLO de 99.5%. A la derecha, al inyectar 50% de fallos simulados al OSE externo, el Circuit Breaker aislo el error manteniendo 100% operativo el registro de pedidos.  

---

## Diapositiva 18
### 10. RECUPERACION ANTE DESASTRES (DRP)

### Simulacro Empirico REC-01: Backup Atomico, Cifrado y Restauracion ACID

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 18 / 24

### RTO Tecnico 3.2 s

### RTO Total 12 s (Meta <= 15 min)

### RPO = 0 s

### 0 transacciones perdidas (PITR WAL)

### 12 Tablas BCNF

### 100% integridad referencial validada

> **Notas del Orador:**  
> SLIDE 18 - SIMULACRO DRP REC-01:  
> Ejecutamos un simulacro real de desastre restaurando la base de datos desde cero: la restauracion SQL tomo 3.2 segundos (12 segundos totales incluyendo smoke test de API), con RPO de cero segundos gracias a Neon PITR WAL.  

---

## Diapositiva 19
### 11. ASEGURAMIENTO DE CALIDAD (ISO/IEC/IEEE 29119)

### Estrategia Shift-Left y Piramide de 206 Pruebas Automatizadas

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 19 / 24

### 126 Pruebas Backend

### 16 suites Jest + Supertest (ACID/SUNAT)

### 80 Pruebas Frontend

### 11 suites Vitest + RTL + axe-core WCAG

### E2E Playwright

### 0 consoleErrors / 0 failedRequests

> **Notas del Orador:**  
> SLIDE 19 - PIRAMIDE DE 206 PRUEBAS:  
> Nuestra estrategia Shift-Left integra 206 pruebas automatizadas en 4 niveles: integracion backend ACID/SUNAT/Culqi (126), componentes UI y estado global (60), seguridad criptografica/SAST y 20 pruebas de usabilidad ISO 25010 y accesibilidad WCAG 2.1 con axe-core.  

---

## Diapositiva 20
### 11. EVIDENCIA QA Y AUTOMATIZACION CI/CD

### Distribucion de las 27 Suites Activas y Pipeline DevSecOps (5 Workflows)

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 20 / 24

### 27 Suites en Verde

### 100% aprobadas en cada Push / PR

### 5 Workflows Activos

### CI/CD, SAST, Deploy, Lighthouse, Dependabot

### Suficiencia 137.3%

### 206 pruebas vs 150 planificadas base

> **Notas del Orador:**  
> SLIDE 20 - SUITES Y PIPELINE CI/CD:  
> A la izquierda se detalla cada una de las 27 suites activas sin fallos. A la derecha, el pipeline de GitHub Actions ejecuta build estricto TypeScript, las 206 pruebas, auditoria SAST npm audit y despliegue automatico con Lighthouse en cloud.  

---

## Diapositiva 21
### 12. MEJORA CONTINUA Y CIERRE (SEMANA 17-18)

### Evolucion de Calidad (v1.0 -> v2.4.0) y Cierre de 10/10 Deudas Tecnicas

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 21 / 24

### 10 / 10 Cerradas

### 100% deuda tecnica remediada

### Auditoria Externa

### 0 secretos fijos / 0 XSS / 0 errores 401

### PR #69 Integrado

### +11 tests axe-core + contrato Culqi

> **Notas del Orador:**  
> SLIDE 21 - SANEAMIENTO DE DEUDA TECNICA:  
> Documentamos la evolucion verificable desde las entregas iniciales hasta Release v2.4.0: se cerraron los 10 items de deuda tecnica y los 3 hallazgos de auditoria automatizada (Docker parametrizado, impresion Blob anti-XSS y refresh condicional).  

---

## Diapositiva 22
### 13. DESPLIEGUE EN PRODUCCION

### Sistema Operativo en Vivo en la Nube (GitHub Pages + Render + Neon)

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 22 / 24

### ENTORNO PRODUCTIVO EN VIVO

Frontend PWA (Edge CDN):  
leofit-solutions-grupo01.github.io/  
leofit-pedidos-sistema/  
  
Backend API Health:  
leofit-pedidos-api.onrender.com/  
api/health  
  
Base de Datos:  
Neon Serverless PostgreSQL 16  
(PgBouncer + PITR WAL)  
  
Verificacion Playwright:  
0 errores consola | 0 fallos red  

### PWA Instalable

### Movil y escritorio con cache offline

### HTTPS TLS 1.3

### Cifrado extremo a extremo activo

### Monitoreo 24/7

### Endpoint /api/health verificado

> **Notas del Orador:**  
> SLIDE 22 - SISTEMA EN VIVO:  
> Esta captura real muestra el dashboard productivo de LeoFit desplegado en GitHub Pages consumiendo la API en Render y Neon PostgreSQL 16, con indicadores en tiempo real, alertas de pedidos en riesgo y navegacion limpia para operadores y administradores.  

---

## Diapositiva 23
### 14. DEFENSA TECNICA

### Matriz Ejecutiva de Defensa ante el Jurado (5 Preguntas Clave)

### LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0

### 23 / 24

### 1. Por que Render + Neon y no AWS hoy?

Costo S/ 0.00 en MVP, 0 vendor lock-in (Docker + PG 16) y migracion limpia al superar 500 ped/dia.  

### 2. Como seria la arquitectura 100% AWS?

Route 53 + CloudFront/S3 -> ALB -> ECS Fargate Multi-AZ -> RDS PG 16 Multi-AZ (~USD 185/mes).  

### 3. Como cumplen con SUNAT (UBL 2.1)?

Boleta B001 / Factura F001 via OSE Nubefact, IGV exacto, CDR almacenado y Circuit Breaker.  

### 4. Como protegen pagos y credenciales?

PCI-DSS SAQ-A (tokenizacion Culqi), HMAC-SHA256 timingSafeEqual, TLS 1.3, bcrypt y JWT Fail-Fast.  

### 5. Como demuestran calidad y flujos?

206 pruebas (126 BE + 80 FE), SLI 99.93%, p95 480 ms, RTO 3.2 s, RPO 0 s y mapa E2E de 6 secciones.  

> **Notas del Orador:**  
> SLIDE 23 - MATRIZ DE DEFENSA ANTE EL JURADO:  
> Resumimos las respuestas directas y cuantitativas a las 5 preguntas clave del jurado: decision FinOps ADR-001, escalamiento nativo AWS ADR-002, cumplimiento tributario SUNAT UBL 2.1, seguridad criptografica PCI-DSS/HMAC y certificacion ISO 25010.  

---

## Diapositiva 24
### 15. CONCLUSIONES Y CIERRE DEL PROYECTO FINAL

### LeoFit Solutions v2.4.0: Ingenieria Verificada y Lista para Operar

### 0% Sobreventa

Control de inventario ACID  
con SELECT FOR UPDATE  
y restitucion automatica  

### 38.2 s / Pedido

Reduccion del 92% en  
tiempo de registro  
(SUS 88.5 / WCAG 2.1 AA)  

### 206 Pruebas OK

126 BE + 80 FE (27 suites)  
0 criticas SAST  
0 errores Playwright  

### 99.93% SLI

p95 = 480 ms | RTO 3.2 s  
RPO 0 s (Neon PITR WAL)  
Migracion AWS lista  

### Muchas Gracias por su Atencion

Grupo 01 - LeoFit Solutions  |  Quedamos atentos a sus preguntas y demostracion en vivo  

> **Notas del Orador:**  
> SLIDE 24 - CONCLUSIONES Y CIERRE:  
> Concluimos demostrando impacto real para LeoFit Confecciones: cero sobreventas, reduccion del 92% en el tiempo de registro, 206 pruebas automatizadas en verde y 99.93% de disponibilidad en la nube. Muchas gracias, quedamos atentos a sus preguntas.  

---
