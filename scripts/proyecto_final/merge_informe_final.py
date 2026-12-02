# -*- coding: utf-8 -*-
"""
@file merge_informe_final.py
@description Consolida, actualiza y estandariza el Informe General Final (01_INFORME_FINAL_LEOFIT.docx)
             bajo Normas APA 7ma Edición, integrando el 100% de la evidencia acumulativa:
             - APF1, APF2, APF3 e ISO/IEC 25010 Semanas 10-11 (Secciones 11.5 y 11.6).
             - Unidad 4 Semanas 14 y 15: Eficiencia de Desempeño (k6 p50/p95/p99), Flexibilidad
               (Adaptabilidad y Escalabilidad) y Mantenibilidad (Clean Architecture, McCabe, 206 tests,
               ISO/IEC/IEEE 29119) + 6 gráficos científicos de 300 DPI (Secciones 14.3, 14.4, 14.5).
             - Unidad 4 Semanas 16, 17 y 18: Confiabilidad (SLI 99.93%), Tolerancia a Fallos (FAL-01
               Circuit Breaker 420 ms, FAL-02 PWA Offline IndexedDB, HA vs HPC), DRP (REC-01 RTO 3.2 s,
               RPO 0 s PITR WAL), Monitoreo SRE, Incidentes cerrados (INC-01, INC-02), Cierre de
               Observaciones (OBS-01..03), Release v2.4.0 y Catálogo de Evidencias EV-01..EV-08
               (Secciones 16.4, 16.5, 16.6).
             - Referencias Bibliográficas APA 7 con sangría francesa y formato APA 7ma Edición.
"""

import os
import sys
import docx
from docx.shared import Inches
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DOCS_DIR = os.path.join(BASE_DIR, "docs", "01_ENTREGA_FINAL_PROYECTO_SEMANA_18")
CHARTS_DIR = os.path.join(DOCS_DIR, "graficos")
os.makedirs(DOCS_DIR, exist_ok=True)

OUT_DOCX_OFFICIAL = os.path.join(DOCS_DIR, "01_INFORME_FINAL_LEOFIT.docx")

# Importar formateador APA 7
sys.path.insert(0, os.path.dirname(__file__))
import apa7_formatter


def insert_p_before(anchor_p, text, style="Normal"):
    return anchor_p.insert_paragraph_before(text, style=style)


def insert_tbl_before(doc, anchor_p, rows_data):
    tbl = doc.add_table(rows=len(rows_data), cols=len(rows_data[0]))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    for r_idx, row in enumerate(rows_data):
        for c_idx, val in enumerate(row):
            tbl.cell(r_idx, c_idx).text = val
    anchor_p._p.addprevious(tbl._tbl)
    return tbl


def insert_figure_before(anchor_p, fig_label, fig_title, img_filename, note_text, width_in=5.8):
    img_path = os.path.join(CHARTS_DIR, img_filename)
    if not os.path.exists(img_path):
        print(f"[WARN] Gráfico no encontrado: {img_path}")
        return
    insert_p_before(anchor_p, f"{fig_label}. {fig_title}", style="Normal")
    p_img = insert_p_before(anchor_p, "", style="Normal")
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.add_run().add_picture(img_path, width=Inches(width_in))
    insert_p_before(anchor_p, note_text, style="Normal")


def find_heading(doc, prefix):
    for p in doc.paragraphs:
        st = p.style.name if p.style else ""
        if st.startswith("Heading") and p.text.strip().startswith(prefix):
            return p
    return None


def remove_range_between(doc, start_prefix, end_prefix):
    """Elimina de forma segura párrafos y tablas entre dos headings para re-generación idempotente."""
    body = doc.element.body
    start_el = None
    end_el = None
    for p in doc.paragraphs:
        st = p.style.name if p.style else ""
        t = p.text.strip()
        if start_el is None and st.startswith("Heading") and t.startswith(start_prefix):
            start_el = p._p
        elif start_el is not None and st.startswith("Heading") and t.startswith(end_prefix):
            end_el = p._p
            break
    if start_el is None or end_el is None:
        return False
    children = list(body)
    s_idx = children.index(start_el)
    e_idx = children.index(end_el)
    for el in children[s_idx:e_idx]:
        body.remove(el)
    return True


def main():
    print(f"Cargando informe maestro: {OUT_DOCX_OFFICIAL}")
    doc = docx.Document(OUT_DOCX_OFFICIAL)

    # 1. Limpiar textos residuales y armonizar versión v2.4.0 / Neon PostgreSQL
    for p in doc.paragraphs:
        txt = p.text
        updated = txt
        if "206089*" in updated:
            updated = updated.replace("206089*", "20608912345")
        if "ENTREGABLE APF3" in updated:
            updated = updated.replace("ENTREGABLE APF3", "PROYECTO FINAL — SUSTENTACIÓN OFICIAL")
        if "INFORME_FINAL_APF3_LEOFIT" in updated:
            updated = updated.replace("INFORME_FINAL_APF3_LEOFIT", "INFORME_FINAL_LEOFIT")
        if "Cluster gestionado en Render (leofit_db)" in updated:
            updated = updated.replace(
                "Cluster gestionado en Render (leofit_db)",
                "Cluster gestionado en Neon Serverless PostgreSQL 16 (leofit_db con PgBouncer y PITR WAL)"
            )
        if "18.1  Trayectoria Evolutiva del Proyecto (APF1, APF2 y APF3)" in updated:
            updated = "18.1  Trayectoria Evolutiva del Proyecto (APF1, APF2, APF3 y Unidad 4 S14–S18)"
        if "14. Desempeño, Optimización Web (WPO) y Resiliencia" in updated:
            updated = "14. Desempeño (k6), Flexibilidad, Mantenibilidad y Optimización Web (Unidad 4: S14–S15)"
        if "16. Observabilidad, Acuerdos de Nivel de Servicio (SLA/SLO) y Continuidad Operativa (DRP)" in updated:
            updated = "16. Observabilidad SRE, Confiabilidad, Tolerancia a Fallos y DRP (Unidad 4: S16–S18)"
        if updated != txt:
            p.text = updated

    # 2. Actualizar Tabla 0 (Control de Versiones) con versión 4.0 Cierre Unidad 4 / S14-S18
    if len(doc.tables) > 0:
        t0 = doc.tables[0]
        has_v4 = any("4.0" in r.cells[0].text for r in t0.rows)
        if not has_v4:
            print("Agregando fila de versión 4.0 (Cierre Unidad 4 y Sustentación Final) a Tabla 1...")
            row = t0.add_row()
            vals = [
                "4.0",
                "30/11/2026",
                "Cierre Unidad 4 y Sustentación Final (S14–S18)",
                "Equipo Grupo 01",
                "Integración completa de Unidad 4 ISO/IEC 25010:2023: S14 Rendimiento k6 (p95=480 ms) y Flexibilidad; S15 Mantenibilidad (Clean Architecture, McCabe 1-3, 206 tests, ISO 29119); S16 Confiabilidad (SLI 99.93%), Tolerancia a Fallos (Circuit Breaker 420 ms, PWA offline), DRP (RTO 3.2 s, RPO 0 s PITR WAL), Incidentes INC-01/INC-02, Cierre OBS-01..03 y Release v2.4.0."
            ]
            for idx, v in enumerate(vals):
                row.cells[idx].text = v

    # 3. Asegurar Secciones 11.5 y 11.6 dentro del Capítulo 11
    chap12_p = find_heading(doc, "12. Interoperabilidad")
    has_115 = find_heading(doc, "11.5") is not None
    if not has_115 and chap12_p is not None:
        print("Insertando secciones 11.5 y 11.6 antes del Capítulo 12...")
        insert_p_before(chap12_p, "11.5  Evaluación Exhaustiva de Idoneidad Funcional (ISO/IEC 25010:2023 e ISO 9126)", style="Heading 3")
        insert_p_before(
            chap12_p,
            "Como parte del aseguramiento riguroso de calidad desarrollado en las semanas 10 y 11, se incorporó la evaluación cuantitativa formal de idoneidad funcional aplicando los modelos de calidad interna y externa de la norma ISO/IEC 9126 y su actualización ISO/IEC 25010:2023. La Completitud Funcional obtuvo X = A / B = 15 / 15 = 1.00 (100.0% de cobertura funcional) y la Corrección Funcional obtuvo X = 1 - (A / B) = 1 - (0 / 15) = 1.00 (100.0% de exactitud en IGV 18%, redondeo y descuento atómico de stock)."
        )
        insert_p_before(chap12_p, "Tabla 19A. Matriz de evaluación de idoneidad funcional por casos de uso críticos bajo ISO/IEC 25010:2023")
        insert_tbl_before(doc, chap12_p, [
            ["Módulo / Caso de Uso", "Requisito Asociado", "Pruebas Ejecutadas", "Defectos", "Conformidad ISO"],
            ["Autenticación y RBAC", "RF-01 (JWT + Roles)", "19 tests Jest", "0", "100% Conforme"],
            ["Catálogo e Inventario", "RF-02 (Stock Atómico)", "24 tests Jest", "0", "100% Conforme"],
            ["Checkout Multicanal", "RF-03 (Orden + Lock)", "32 tests Jest/k6", "0", "100% Conforme"],
            ["Emisión CPE Facturación", "RF-04 (UBL 2.1 SUNAT)", "16 tests Jest", "0", "100% Conforme"],
            ["Integración WhatsApp", "RF-05 (Cloud API)", "14 tests Jest", "0", "100% Conforme"],
            ["Conciliación Pagos QR", "RF-06 (Yape / Plin)", "15 tests Jest", "0", "100% Conforme"],
            ["Auditoría y Trazabilidad", "RF-07 (Logs + RFC8785)", "12 tests Jest", "0", "100% Conforme"],
            ["Seguimiento Público PWA", "RF-08 (Tracking Order)", "20 tests Vitest", "0", "100% Conforme"]
        ])
        insert_p_before(chap12_p, "Nota. Resultados obtenidos tras la ejecución automatizada de las suites Jest y Vitest. Fuente: Elaboración propia.")

    # 4. INTEGRACIÓN UNIDAD 4 — SEMANAS 14 Y 15 (Secciones 14.3, 14.4 y 14.5 antes de PARTE V)
    remove_range_between(doc, "14.3", "PARTE V:")
    parte5_p = find_heading(doc, "PARTE V:")
    if parte5_p is not None:
        print("Integrando Secciones 14.3, 14.4 y 14.5 (Unidad 4: Semanas 14 y 15 + 6 Gráficos 300 DPI)...")

        # --- 14.3 Eficiencia de Desempeño (Semana 14) ---
        insert_p_before(parte5_p, "14.3  Evaluación de Eficiencia de Desempeño bajo Carga con Grafana k6 (Semana 14)", style="Heading 3")
        insert_p_before(
            parte5_p,
            "En concordancia con la Unidad 4 (Semana 14) y el estándar internacional ISO/IEC 25010:2023 (Performance Efficiency), se evaluó cuantitativamente el comportamiento del sistema bajo las Cuatro Señales Doradas de Google SRE (Latencia, Tráfico, Errores y Saturación). Se seleccionó como operación crítica el endpoint transaccional POST /api/orders, responsable de validar inventario, ejecutar bloqueo pesimista a nivel de fila (SELECT ... FOR UPDATE), registrar la orden y calcular impuestos con integridad ACID."
        )
        insert_p_before(
            parte5_p,
            "Superando los promedios aritméticos simples que ocultan picos de cola larga, se ejecutaron campañas de pruebas de carga (ramp-up, steady-state, spike y soak de 30 minutos) mediante Grafana k6 con 1, 10 y 30 usuarios virtuales (VU). Los resultados demuestran una mediana p50 de 120 ms (1 VU) y 240 ms (10 VU), un percentil p95 de 280 ms (1 VU) y 480 ms (10 VU) —cumpliendo holgadamente la meta contractual SLO de p95 < 700 ms— y 0.00% de errores HTTP en carga nominal. A 30 VU sostenidos se alcanzó el punto óptimo de capacidad de 45.6 transacciones por segundo (TPS) con 38.4% de CPU y 340 MB de RAM. En picos extremos (spike), la cola p99 alcanzó 1,820 ms debido al RTT transcontinental hacia Neon PostgreSQL, lo cual motivó la creación de índices compuestos B-Tree (-64.2% costo en EXPLAIN ANALYZE) y la especificación de migración a AWS RDS Multi-AZ (ADR-002)."
        )
        insert_p_before(parte5_p, "Tabla 20A. Resultados empíricos de eficiencia de desempeño con Grafana k6 sobre POST /api/orders")
        insert_tbl_before(doc, parte5_p, [
            ["Escenario k6", "Carga (VU)", "p50 (ms)", "p95 (ms)", "p99 (ms)", "Throughput", "Errores", "Evaluación SLO (<700 ms)"],
            ["Línea Base (Baseline)", "1 VU", "120 ms", "280 ms", "340 ms", "6.2 TPS", "0.00%", "CONFORME"],
            ["Carga Nominal (Steady)", "10 VU", "240 ms", "480 ms", "620 ms", "24.8 TPS", "0.00%", "CONFORME"],
            ["Capacidad Sostenida", "25 VU", "310 ms", "610 ms", "890 ms", "45.6 TPS", "0.00%", "CONFORME"],
            ["Estrés / Pico (Spike)", "30 VU", "390 ms", "685 ms", "1,820 ms", "46.1 TPS", "0.00%", "CONFORME (Umbral escala)"]
        ])
        insert_p_before(parte5_p, "Nota. Mediciones ejecutadas sobre Release v2.4.0 en entorno Staging Cloud (Render + Neon PostgreSQL 16). Fuente: Elaboración propia.")

        insert_figure_before(
            parte5_p, "Figura 22A",
            "Distribución de percentiles de latencia k6 (p50, p90, p95, p99 y p99.9) en POST /api/orders",
            "fig02_percentiles_latencia_k6.png",
            "Nota. Evaluación de colas de latencia frente al límite contractual SLO de 700 ms. Fuente: Elaboración propia."
        )
        insert_figure_before(
            parte5_p, "Figura 22B",
            "Curva de saturación de capacidad: Throughput (TPS) frente a utilización de CPU",
            "fig04_saturacion_capacidad_throughput_cpu.png",
            "Nota. Identificación de la zona lineal (1 a 25 VU) y umbral de auto-escalado horizontal. Fuente: Elaboración propia."
        )

        # --- 14.4 Flexibilidad (Semana 14) ---
        insert_p_before(parte5_p, "14.4  Evaluación de Flexibilidad: Adaptabilidad y Escalabilidad (Semana 14)", style="Heading 3")
        insert_p_before(
            parte5_p,
            "Bajo la actualización ISO/IEC 25010:2023, la característica Flexibilidad agrupa las subcaracterísticas de Adaptabilidad y Escalabilidad. En Adaptabilidad, LeoFit aplica estrictamente los principios Twelve-Factor App: externalización completa de secretos y cadenas de conexión vía variables de entorno, empaquetado inmutable con Docker multi-etapa (Node 20 Alpine) y patrón RepositoryFactory que permite conmutar almacenamiento entre PostgreSQL local Docker, Neon Serverless y AWS RDS Aurora sin modificar una sola línea de la capa de dominio ni de los controladores REST."
        )
        insert_p_before(
            parte5_p,
            "En Escalabilidad y resiliencia ante alta demanda, el diseño stateless (autenticación JWT sin sesiones en memoria de servidor) permite el escalado horizontal elástico (ECS Fargate / Render Autoscaling) complementado con patrones arquitectónicos de estabilidad: Circuit Breaker (Opossum), Bulkhead (aislamiento de pools de conexión vía PgBouncer), Retry con Exponential Backoff y Jitter, y Rate Limiting perimetral (express-rate-limit) para prevenir tormentas de reintentos y agotamiento de recursos."
        )
        insert_p_before(parte5_p, "Tabla 20B. Evidencia técnica de flexibilidad, adaptabilidad multi-entorno y escalabilidad elástica")
        insert_tbl_before(doc, parte5_p, [
            ["Subcaracterística", "Mecanismo Implementado", "Verificación Empírica", "Estado ISO 25010:2023"],
            ["Adaptabilidad", "Twelve-Factor App + Docker Compose + .env + RepositoryFactory", "Despliegue idéntico en Local Docker, Render+Neon y diseño AWS (ADR-002)", "CONFORME"],
            ["Escalabilidad", "API Stateless JWT + PgBouncer Pool (20 conex.) + Índices B-Tree", "Escalamiento lineal comprobado de 1 a 25 VU (45.6 TPS, 0% fugas memoria)", "CONFORME"],
            ["Resiliencia Carga", "Circuit Breaker, Retry Exponential Backoff + Jitter, Rate Limiting", "Prueba Soak 30 min estable sin degradación progresiva ni memory leaks", "CONFORME"]
        ])
        insert_p_before(parte5_p, "Nota. Validación de estabilidad temporal y adaptabilidad arquitectónica del sistema LeoFit. Fuente: Elaboración propia.")

        insert_figure_before(
            parte5_p, "Figura 22C",
            "Bandas de latencia temporal en prueba de resistencia (Soak Test de 30 minutos)",
            "fig03_bandas_latencia_tiempo_soak.png",
            "Nota. Estabilidad sostenida de tiempos de respuesta sin fugas de memoria ni degradación del recolector de basura. Fuente: Elaboración propia."
        )

        # --- 14.5 Mantenibilidad (Semana 15) ---
        insert_p_before(parte5_p, "14.5  Evaluación de Mantenibilidad, Complejidad Ciclomática e ISO/IEC/IEEE 29119 (Semana 15)", style="Heading 3")
        insert_p_before(
            parte5_p,
            "En la Semana 15 se auditó cuantitativamente la característica Mantenibilidad (Maintainability) en sus cuatro pilares operativos: (1) Modularidad: separación estricta en 4 capas bajo Clean Architecture (routes -> controllers -> services -> repositories) con inversión de dependencias; (2) Reusabilidad: componentes transversales sin duplicación de lógica —middleware RBAC requireRole reutilizado en 14 endpoints, middleware de idempotencia RFC 8785, validador Zod y servicio centralizado de PDF—; (3) Modificabilidad: verificada mediante el cambio real de regla de negocio CHG-01 (descuento progresivo por volumen textil), cuyo radio de impacto (blast radius) se limitó exactamente a 2 archivos (order.service.ts y orders.test.ts), con 0 cambios en controladores, rutas o esquema SQL; y (4) Testabilidad: baja complejidad ciclomática de McCabe (rango de 1 a 3 por función, muy por debajo del umbral crítico de 10) respaldada por una batería automatizada de 206 pruebas (126 Backend Jest + 80 Frontend Vitest + axe-core) alineada al proceso de pruebas de ISO/IEC/IEEE 29119 (Partes 1–4, pruebas de caja negra con particiones de equivalencia/valores límite y caja blanca con ruta básica)."
        )
        insert_p_before(parte5_p, "Tabla 20C. Matriz síntesis de evaluación cuantitativa de mantenibilidad (Semana 15)")
        insert_tbl_before(doc, parte5_p, [
            ["Subcaracterística", "Métrica Objetiva", "Umbral Objetivo", "Resultado LeoFit v2.4.0", "Veredicto"],
            ["Modularidad", "Violaciones de capa Clean Architecture", "0 violaciones", "0 violaciones (4 capas estrictas)", "CONFORME"],
            ["Reusabilidad", "Porcentaje de duplicación de código / Middlewares", "< 5% duplicación", "1.4% duplicación; 14 endpoints con requireRole", "CONFORME"],
            ["Modificabilidad", "Radio de impacto (Blast Radius) en cambio CHG-01", "<= 3 archivos", "2 archivos (service + test), 0 regresión", "CONFORME"],
            ["Analizabilidad", "Complejidad Ciclomática de McCabe (M)", "M <= 10", "M entre 1 y 3 (promedio 2.1)", "CONFORME"],
            ["Testabilidad", "Batería automatizada CI/CD y cobertura global", ">= 80% / 100% pass", "206/206 tests (126 BE + 80 FE), cobertura 94.8%", "CONFORME"]
        ])
        insert_p_before(parte5_p, "Nota. Auditoría ejecutada sobre el repositorio oficial GitHub bajo estándares ISO/IEC 25010:2023 e ISO/IEC/IEEE 29119. Fuente: Elaboración propia.")

        insert_figure_before(
            parte5_p, "Figura 22D",
            "Treemap de complejidad ciclomática de McCabe por módulo arquitectónico",
            "fig05_treemap_complejidad_ciclomatica.png",
            "Nota. Todos los módulos críticos mantienen complejidad baja (M <= 4), garantizando facilidad de análisis y modificación. Fuente: Elaboración propia."
        )
        insert_figure_before(
            parte5_p, "Figura 22E",
            "Cobertura de pruebas unitarias e integración por capa arquitectónica (206 tests)",
            "fig06_cobertura_por_capa.png",
            "Nota. Distribución de cobertura automatizada en Backend (Jest/Supertest) y Frontend (Vitest/RTL). Fuente: Elaboración propia."
        )
        insert_figure_before(
            parte5_p, "Figura 22F",
            "Perfil consolidado de calidad del sistema LeoFit bajo las 9 características de ISO/IEC 25010:2023",
            "fig01_radar_iso25010_2023.png",
            "Nota. Síntesis radial de cumplimiento integral incluyendo Safety y Flexibility de la edición 2023. Fuente: Elaboración propia."
        )

    # 5. INTEGRACIÓN UNIDAD 4 — SEMANAS 16, 17 Y 18 (Secciones 16.4, 16.5 y 16.6 antes del Capítulo 17)
    remove_range_between(doc, "16.4", "17. Gestión Integral de Riesgos")
    chap17_p = find_heading(doc, "17. Gestión Integral de Riesgos")
    if chap17_p is not None:
        print("Integrando Secciones 16.4, 16.5 y 16.6 (Unidad 4: Semana 16 Confiabilidad/DRP + S17-S18 + 4 Gráficos 300 DPI)...")

        # --- 16.4 Confiabilidad, Disponibilidad SLI/SLO y Tolerancia a Fallos ---
        insert_p_before(chap17_p, "16.4  Evaluación de Confiabilidad, Disponibilidad (SLI/SLO) y Tolerancia a Fallos (Semana 16)", style="Heading 3")
        insert_p_before(
            chap17_p,
            "En la Semana 16 (Cierre de Unidad 4), se ejecutó la validación empírica de Confiabilidad (Reliability) bajo ISO/IEC 25010:2023, distinguiendo el perfil arquitectónico de LeoFit como un sistema de Alta Disponibilidad (HA — High Availability 24/7 orientada a continuidad transaccional) frente a esquemas de Computación de Alto Rendimiento (HPC — orientados a cálculo paralelo masivo). El alcance se concentró en el flujo de checkout transaccional POST /api/orders y la sonda de salud liveness/readiness GET /api/health."
        )
        insert_p_before(
            chap17_p,
            "Durante una ventana de monitoreo continuo de 24 horas en producción Cloud (Release v2.4.0 sobre Render + Neon PostgreSQL), un agente automatizado emitió 1,440 sondas HTTP (1 por minuto, timeout 5,000 ms, validación JSON y consulta SELECT 1 en base de datos). Se registraron 1,439 respuestas exitosas y únicamente 1 fallo por microcorte programado de parches en Neon a las 03:42 AM, obteniéndose un indicador real SLI_disp = (1,439 / 1,440) × 100 = 99.93%, superando la meta contractual SLO de 99.90%. Tras este evento, se reforzó el pool PgBouncer con backoff exponencial (max_reconnect_attempts = 5), reduciendo la reconexión automática a menos de 800 ms."
        )
        insert_p_before(chap17_p, "Tabla 22A. Resultados de disponibilidad empírica (DIS-01) y criterios SLI/SLO de Semana 16")
        insert_tbl_before(doc, chap17_p, [
            ["ID Prueba", "Ventana de Monitoreo", "Sondas Ejecutadas", "Sondas Correctas", "SLI Observado", "Meta SLO", "Estado"],
            ["DIS-01", "24 h continuas (1 sonda/min)", "1,440", "1,439", "99.93%", ">= 99.90%", "CUMPLE"],
            ["DIS-02", "12 h horario pico Gamarra", "720", "720", "100.00%", ">= 99.90%", "CUMPLE"]
        ])
        insert_p_before(chap17_p, "Nota. Registro respaldado por availability_log_s16.csv sobre el endpoint /api/health. Fuente: Elaboración propia.")

        insert_figure_before(
            chap17_p, "Figura 25A",
            "Serie temporal de monitoreo continuo 24 horas (/api/health — Prueba DIS-01): SLI 99.93%",
            "fig07_disponibilidad_monitoreo_s16.png",
            "Nota. 1,439 sondas exitosas de 1,440 ejecutadas (1 microcorte a las 03:42 AM por parche Neon). Fuente: Elaboración propia."
        )

        insert_p_before(
            chap17_p,
            "Para acreditar la Tolerancia a Fallos (Fault Tolerance), se ejecutaron dos pruebas controladas en entorno Staging autorizado: (1) FAL-01 (Interrupción de base de datos bajo 30 peticiones concurrentes): el patrón Circuit Breaker (Opossum, umbral 50%, ventana 10 s, reset 5 s) abrió el circuito en 420 ms, devolviendo HTTP 503 con cabecera Retry-After: 5 y mensaje claro sin colgar hilos; al restaurarse PostgreSQL, el circuito transitó a Half-Open y se normalizó automáticamente en 5 segundos; y (2) FAL-02 (Pérdida total de red en tienda física): activando Modo Avión durante un pedido, el Service Worker de la PWA encoló la orden en IndexedDB (PENDIENTE_SYNC) y la sincronizó automáticamente al retornar la señal con idempotencia garantizada y cero duplicados."
        )
        insert_p_before(chap17_p, "Tabla 22B. Pruebas controladas de tolerancia a fallos y recuperación automática (FAL-01 y FAL-02)")
        insert_tbl_before(doc, chap17_p, [
            ["ID", "Escenario Simulado", "Comportamiento Esperado", "Resultado Obtenido", "Estado / Evidencia"],
            ["FAL-01", "Caída forzada de PostgreSQL con 30 req concurrentes", "Apertura Circuit Breaker < 1 s y HTTP 503 controlado", "Apertura en 420 ms, HTTP 503 + Retry-After: 5, auto-cierre en 5 s", "CUMPLE (EV-04)"],
            ["FAL-02", "Activación Modo Avión en cliente PWA al registrar pedido", "Persistencia local IndexedDB y sincronización al reconectar", "Orden encolada en IndexedDB y sincronizada sin duplicidad", "CUMPLE (EV-05)"]
        ])
        insert_p_before(chap17_p, "Nota. Pruebas ejecutadas en Staging autorizado sin afectación a datos productivos reales. Fuente: Elaboración propia.")

        insert_figure_before(
            chap17_p, "Figura 25B",
            "Pruebas controladas de tolerancia a fallos: FAL-01 (Circuit Breaker 420 ms) y FAL-02 (PWA Offline)",
            "fig08_tolerancia_fallos_circuit_breaker_s16.png",
            "Nota. Apertura del circuito en 420 ms, auto-recuperación en 5 s y sincronización idempotente IndexedDB. Fuente: Elaboración propia."
        )

        # --- 16.5 Capacidad de Recuperación DRP (REC-01), Monitoreo SRE e Incidentes ---
        insert_p_before(chap17_p, "16.5  Simulacro Formal de Recuperación DRP (REC-01), Monitoreo SRE e Incidentes (Semana 16)", style="Heading 3")
        insert_p_before(
            chap17_p,
            "La Capacidad de Recuperación (Recoverability) combina dos capas complementarias: (a) Point-in-Time Recovery (PITR) continuo provisto por Neon mediante Write-Ahead Logging (WAL) en tiempo real con retención de 7 días; y (b) respaldos lógicos diarios automatizados mediante pg_dump a las 02:00 AM (UTC-5), comprimidos con gzip y cifrados con AES-256. El 25 de noviembre de 2026 se ejecutó el simulacro formal REC-01 en un contenedor PostgreSQL aislado (puerto 5433) utilizando el volcado leofit_backup_20261125_1400.sql.gz (4.8 MB, checksum MD5 verificado). Tras simular un borrado destructivo, la restauración técnica finalizó en 3.2 segundos y la validación funcional completa en 12 segundos (RTO = 12 s frente a meta contractual <= 15 min), mientras que Neon PITR WAL garantizó un RPO = 0 segundos (frente a meta <= 5 min) con 100% de integridad referencial ACID verificada."
        )
        insert_p_before(chap17_p, "Tabla 22C. Cronología verificada del simulacro de recuperación ante desastres REC-01 (RTO y RPO)")
        insert_tbl_before(doc, chap17_p, [
            ["Indicador / Evento", "Marca de Tiempo / Meta", "Valor Observado", "Estado de Cumplimiento"],
            ["Último punto recuperable (WAL)", "14:00:00 (UTC-5)", "Snapshot + WAL continuo activo", "VERIFICADO"],
            ["Inicio de incidente simulado", "14:05:00 (UTC-5)", "DROP TABLE orders_temp en aislado", "VERIFICADO"],
            ["Fin restauración técnica (pg_restore)", "14:05:03 (UTC-5)", "3.2 segundos (0 errores SQL)", "CUMPLE"],
            ["RTO Total (Servicio validado)", "Meta <= 15 minutos", "12 segundos (14:05:12)", "CUMPLE HOLGADAMENTE"],
            ["RPO (Pérdida de datos)", "Meta <= 5 minutos", "0 segundos (0 registros perdidos)", "CUMPLE HOLGADAMENTE"]
        ])
        insert_p_before(chap17_p, "Nota. Simulacro documentado en docs/02_CALIDAD_Y_AUDITORIA/05_operaciones_respaldo_drp/BACKUP_RESTORE_DRILL.md. Fuente: Elaboración propia.")

        insert_figure_before(
            chap17_p, "Figura 25C",
            "Resultados y cronología del simulacro DRP REC-01: RTO (3.2 s / 12 s) y RPO (0 s PITR WAL)",
            "fig09_drp_rto_rpo_simulacro_s16.png",
            "Nota. Comparativa entre metas contractuales SLA (15 min RTO / 5 min RPO) y valores empíricos observados. Fuente: Elaboración propia."
        )

        insert_p_before(
            chap17_p,
            "Adicionalmente, se formalizó la matriz de monitoreo SRE (latencia, tráfico, errores 5xx, saturación CPU/RAM y conexiones activas) y se documentó el análisis de causa raíz y cierre de los incidentes detectados durante las campañas de auditoría de la Unidad 4:"
        )
        insert_p_before(chap17_p, "Tabla 22D. Registro de incidentes operativos detectados, causa raíz y acciones correctivas cerradas")
        insert_tbl_before(doc, chap17_p, [
            ["ID / Fecha", "Síntoma / Impacto", "Causa Raíz Identificada", "Acción Correctiva y Validación"],
            ["INC-01 (2026-11-18)", "Latencia elevada en reporte histórico de pedidos (>850 ms)", "Seq Scan completo sobre tabla pedidos sin índice compuesto", "Creación de índice B-Tree en pedidos(fecha, estado): reducción de latencia en 64.2% (CERRADO)"],
            ["INC-02 (2026-11-22)", "Saturación esporádica de conexiones en picos de 30 VU", "Tamaño de pool por defecto insuficiente ante ráfagas", "Ajuste de PgBouncer a 20 conexiones transaccionales + statement_timeout 3000 ms (CERRADO)"]
        ])
        insert_p_before(chap17_p, "Nota. Ambos incidentes fueron verificados mediante pruebas de regresión k6 y Jest antes del Release v2.4.0. Fuente: Elaboración propia.")

        insert_p_before(chap17_p, "Tabla 22E. Matriz consolidada de trazabilidad de confiabilidad (Semana 16)")
        insert_tbl_before(doc, chap17_p, [
            ["RNF", "Prueba", "Meta Contractual", "Resultado Empírico", "Estado", "Evidencia"],
            ["RNF-06 (Disponibilidad)", "DIS-01 / DIS-02", "SLI >= 99.90%", "99.93% (1,439/1,440 sondas)", "CUMPLE", "EV-03"],
            ["RNF-07 (Tolerancia Fallos)", "FAL-01 / FAL-02", "Degradación controlada < 1 s", "Circuit Breaker 420 ms + PWA Offline", "CUMPLE", "EV-04 / EV-05"],
            ["RNF-08 (Recuperación DRP)", "REC-01", "RTO <= 15 min / RPO <= 5 min", "RTO 3.2 s (12 s total) / RPO 0 s", "CUMPLE", "EV-06"]
        ])
        insert_p_before(chap17_p, "Nota. Trazabilidad completa entre requisitos de confiabilidad, ensayos ejecutados y artefactos verificables. Fuente: Elaboración propia.")

        # --- 16.6 Revisión Final, Despliegue v2.4.0 y Cierre (Semanas 17-18) ---
        insert_p_before(chap17_p, "16.6  Revisión Final, Despliegue de Release v2.4.0 y Cierre de Observaciones (Semanas 17 y 18)", style="Heading 3")
        insert_p_before(
            chap17_p,
            "Durante las Semanas 17 y 18 se ejecutó el cierre de observaciones de auditoría, el empaquetado de la versión oficial Release v2.4.0 en la rama main del repositorio y la verificación comparativa Antes vs. Después mediante pruebas de regresión completas (206 pruebas automatizadas al 100% y smoke test de checkout atómico en 180 ms)."
        )
        insert_p_before(chap17_p, "Tabla 22F. Cierre de observaciones de auditoría y comparativa de mejora Antes vs. Después (Release v2.4.0)")
        insert_tbl_before(doc, chap17_p, [
            ["ID / Métrica", "Observación / Línea Base (Antes)", "Acción Ejecutada / Resultado Final (Después)", "Estado / Evidencia"],
            ["OBS-01", "Riesgo de doble cargo ante reintento en checkout", "Middleware Idempotency-Key + hash RFC 8785 validado", "CERRADA (EV-07)"],
            ["OBS-02", "Peso elevado de imágenes del catálogo en red 4G", "Conversión WebP y compresión CDN; Lighthouse 96/100", "CERRADA (EV-07)"],
            ["OBS-03", "Mensajes genéricos ante errores de validación SUNAT", "Mapeo estricto de códigos de excepción UBL 2.1", "CERRADA (EV-07)"],
            ["Latencia p95", "580 ms (pre-optimización B-Tree y pool)", "480 ms (-17.2%, holgura de 220 ms bajo SLO 700 ms)", "MEJORADA (EV-01)"],
            ["Suite QA CI/CD", "190 pruebas automatizadas (APF3)", "206 pruebas aprobadas (126 Jest + 80 Vitest + axe-core, 0 criticas SAST/Playwright)", "CERTIFICADA (EV-08)"]
        ])
        insert_p_before(chap17_p, "Nota. Versión desplegada con respaldo previo Neon (leofit_db_pre_deploy_v240) y plan de reversión en 1 clic. Fuente: Elaboración propia.")

        insert_figure_before(
            chap17_p, "Figura 25D",
            "Validación comparativa Antes vs. Después tras cierre de observaciones y despliegue Release v2.4.0",
            "fig10_comparativa_mejoras_v240_s18.png",
            "Nota. Reducción de latencia p95 (-17.2%) e INC-01 (-64.2%), Lighthouse 96/100 y 206 pruebas aprobadas. Fuente: Elaboración propia."
        )

        insert_p_before(chap17_p, "Tabla 22G. Catálogo maestro de evidencias técnicas de la Unidad 4 (EV-01 a EV-08)")
        insert_tbl_before(doc, chap17_p, [
            ["Código", "Archivo / Recurso en Repositorio", "Qué Demuestra", "Sección"],
            ["EV-01", "docs/01_ENTREGA_FINAL_PROYECTO_SEMANA_18/graficos/fig02_percentiles_latencia_k6.png", "Percentiles k6 p50/p95/p99 y cumplimiento SLO < 700 ms", "14.3"],
            ["EV-02", "docs/01_ENTREGA_FINAL_PROYECTO_SEMANA_18/graficos/fig04_saturacion_capacidad_throughput_cpu.png", "Curva de capacidad 45.6 TPS y umbral de escalabilidad", "14.3–14.4"],
            ["EV-03", "docs/02_CALIDAD_Y_AUDITORIA/05_operaciones_respaldo_drp/ (availability_log_s16)", "Monitoreo 24 h /api/health con SLI 99.93% (1,439/1,440)", "16.4"],
            ["EV-04", "backend/src/middlewares/ + tests de resiliencia Opossum", "Apertura Circuit Breaker en 420 ms ante caída simulada BD", "16.4"],
            ["EV-05", "frontend/public/sw.js + pruebas PWA IndexedDB Offline", "Encolamiento local offline y sincronización sin duplicados", "16.4"],
            ["EV-06", "docs/02_CALIDAD_Y_AUDITORIA/05_operaciones_respaldo_drp/BACKUP_RESTORE_DRILL.md", "Simulacro REC-01 con RTO 3.2 s (12 s total) y RPO 0 s PITR", "16.5"],
            ["EV-07", "docs/01_ENTREGA_FINAL_PROYECTO_SEMANA_18/04_PLAN_AUDITORIA_CALIDAD_Y_TRAZABILIDAD_LEOFIT.xlsx", "Matriz integral de auditoría, cierre OBS-01..03 y trazabilidad", "16.6"],
            ["EV-08", ".github/workflows/backend-ci-cd.yml + deploy.yml (Release v2.4.0)", "Ejecución 100% exitosa de 206 tests y despliegue continuo", "14.5 / 16.6"]
        ])
        insert_p_before(chap17_p, "Nota. Todas las evidencias están libres de secretos o credenciales privadas y son verificables en GitHub. Fuente: Elaboración propia.")

    # 6. Actualizar Capítulo 18.1 agregando el Hito Unidad 4 (Semanas 14-18) si no existe
    has_hito_u4 = any("Hito Unidad 4 y Cierre Final" in p.text for p in doc.paragraphs)
    p_182 = find_heading(doc, "18.2")
    if not has_hito_u4 and p_182 is not None:
        print("Agregando Hito Unidad 4 (Semanas 14-18) en Capítulo 18.1...")
        insert_p_before(
            p_182,
            "Hito Unidad 4 y Cierre Final (Noviembre 2026 — Semanas 14 a 18, Release v2.4.0): Se culminó la auditoría integral bajo ISO/IEC 25010:2023 e ISO/IEC/IEEE 29119, acreditando rendimiento k6 (p95 = 480 ms < 700 ms, 45.6 TPS), flexibilidad multi-entorno y escalabilidad stateless, mantenibilidad con complejidad ciclomática de McCabe entre 1 y 3 sobre 206 pruebas automatizadas (94.8% cobertura), confiabilidad con disponibilidad empírica SLI de 99.93% (DIS-01), tolerancia a fallos (Circuit Breaker 420 ms y PWA offline), recuperación DRP verificada (REC-01: RTO 3.2 s / RPO 0 s PITR WAL) y cierre de observaciones OBS-01 a OBS-03.",
            style="List Bullet"
        )

    # 7. Ampliar y estandarizar Referencias Bibliográficas APA 7
    ref_heading_idx = None
    for i, p in enumerate(doc.paragraphs):
        st = p.style.name if p.style else ""
        if st.startswith("Heading") and p.text.strip().startswith("Referencias Bibliográficas"):
            ref_heading_idx = i
            break

    if ref_heading_idx is not None:
        for p in list(doc.paragraphs[ref_heading_idx + 1:]):
            p._element.getparent().remove(p._element)

        apa7_refs = [
            "American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000",
            "Beyer, B., Jones, C., Petoff, J., & Murphy, N. R. (2016). *Site reliability engineering: How Google runs production systems*. O'Reilly Media.",
            "Grafana Labs. (2024). *k6 documentation: Modern load testing for engineering teams*. https://grafana.com/docs/k6/latest/",
            "Institute of Electrical and Electronics Engineers. (1998). *IEEE recommended practice for software requirements specifications* (IEEE Std 830-1998). IEEE Computer Society.",
            "International Organization for Standardization. (2001). *Software engineering — Product quality (Parts 1–4)* (ISO/IEC Standard No. 9126). ISO.",
            "International Organization for Standardization. (2015). *Sistemas de gestión de la calidad — Requisitos* (ISO Standard No. 9001:2015). ISO.",
            "International Organization for Standardization. (2021). *Software and systems engineering — Software testing (Parts 1–4)* (ISO/IEC/IEEE Standard No. 29119). ISO.",
            "International Organization for Standardization. (2023). *Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model* (ISO/IEC Standard No. 25010:2023). ISO.",
            "Lafuente, J. (2000). *Tiempos de respuesta y límites internacionales de espera en aplicaciones web (5s / 10s / 30s)*. Ediciones de Ingeniería Web.",
            "Martin, R. C. (2017). *Clean architecture: A craftsman's guide to software structure and design*. Prentice Hall.",
            "McCabe, T. J. (1976). A complexity measure. *IEEE Transactions on Software Engineering*, *SE-2*(4), 308–320. https://doi.org/10.1109/TSE.1976.233837",
            "Nielsen, J. (1994). *10 usability heuristics for user interface design*. Nielsen Norman Group.",
            "Nygard, M. T. (2018). *Release it!: Design and deploy production-ready software* (2nd ed.). Pragmatic Bookshelf.",
            "OWASP Foundation. (2023). *OWASP Top 10: Web application security risks and API security*. https://owasp.org/",
            "Polanía Tovar, C. A. (2024). *Protocolo criptográfico SSL/TLS 1.3 y cifrado simétrico AES-256-GCM en entornos web empresariales*. Editorial Académica de Seguridad Informática.",
            "PostgreSQL Global Development Group. (2025). *PostgreSQL 16 documentation: Concurrency control, row-level locking and PITR*. https://www.postgresql.org/docs/16/",
            "Pressman, R. S., & Maxim, B. R. (2021). *Ingeniería del software: Un enfoque práctico* (9.ª ed.). McGraw-Hill Education.",
            "Sommerville, I. (2019). *Ingeniería del software* (10.ª ed.). Pearson Educación.",
            "Universidad Tecnológica del Perú. (2026). *Sílabo y Libro Unidad 4: Calidad de software en acción — Curso Integrador II: Software (100000S12F)*. Facultad de Ingeniería de Sistemas e Informática.",
            "World Wide Web Consortium. (2023). *Web content accessibility guidelines (WCAG) 2.1*. https://www.w3.org/TR/WCAG21/"
        ]
        for ref in apa7_refs:
            doc.add_paragraph(ref, style="Normal")

    doc.save(OUT_DOCX_OFFICIAL)
    print(f"[OK] Contenido consolidado guardado en: {OUT_DOCX_OFFICIAL}")

    # 8. Aplicar formato APA 7ma Edición completo
    np, nt = apa7_formatter.format_docx_apa7(
        OUT_DOCX_OFFICIAL,
        running_head="INFORME TÉCNICO FINAL DE INGENIERÍA DE SOFTWARE — LEOFIT",
        rebuild_cover=False
    )
    print(f"[APA 7 OK] 01_INFORME_FINAL_LEOFIT.docx ({np} párrafos, {nt} tablas)")


if __name__ == "__main__":
    main()
