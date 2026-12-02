# -*- coding: utf-8 -*-
"""
@file generate_sustentacion_pptx.py
@description Generador maestro de la Presentación Oficial de Sustentación (Semana 18)
             con diseño Visual-First (24 diapositivas, 21 con diagramas/gráficos 300 DPI
             o capturas reales en vivo, menos texto en pantalla y 24/24 notas de orador).
@project LeoFit Pedidos Sistema (UTP - Curso Integrador II)
@author Grupo 01 - UTP
"""

import os
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OFFICIAL_PPTX_DIR = os.path.join(BASE_DIR, "docs", "01_ENTREGA_FINAL_PROYECTO_SEMANA_18")
os.makedirs(OFFICIAL_PPTX_DIR, exist_ok=True)
OFFICIAL_PPTX = os.path.join(OFFICIAL_PPTX_DIR, "03_PRESENTACION_OFICIAL_SUSTENTACION_LEOFIT.pptx")


def C(h):
    return RGBColor.from_string(h)


# Paleta Corporativa LeoFit (Alto Contraste WCAG AA/AAA - Cero Emojis)
NAVY = "0F172A"
BLUE = "1665D8"
INDIGO = "1E3A8A"
ACCENT = "C2410C"
GREEN = "15803D"
DARK = "1E293B"
GRAY = "475569"
LGRAY = "F8FAFC"
LBLUE = "EFF6FF"
LGREEN = "F0FDF4"
LORANGE = "FFF7ED"
BORDER = "CBD5E1"
WHITE = "FFFFFF"

FONT_MAIN = "Calibri"
TOTAL_SLIDES = 24


def p(*parts):
    return os.path.join(BASE_DIR, *parts)


def create_deck():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    BLANK = prs.slide_layouts[6]
    slide_counter = [0]

    def new_slide():
        slide_counter[0] += 1
        return prs.slides.add_slide(BLANK)

    def box(s, x, y, w, h, fill=None, line=None, lw=1.0, radius=True):
        shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
        sh = s.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
        if radius:
            try:
                sh.adjustments[0] = 0.06
            except Exception:
                pass
        if fill:
            sh.fill.solid()
            sh.fill.fore_color.rgb = C(fill)
        else:
            sh.fill.background()
        if line:
            sh.line.color.rgb = C(line)
            sh.line.width = Pt(lw)
        else:
            sh.line.fill.background()
        return sh

    def txt(s, x, y, w, h, text, size=13, bold=False, color=DARK, align="l", anchor="t", italic=False):
        tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.06)
        tf.margin_top = tf.margin_bottom = Inches(0.03)
        tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
        al = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[align]
        for i, line_t in enumerate(str(text).split("\n")):
            para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            para.alignment = al
            run = para.add_run()
            run.text = line_t
            run.font.name = FONT_MAIN
            run.font.size = Pt(size)
            run.font.bold = bold
            run.font.italic = italic
            run.font.color.rgb = C(color)
        return tb

    def add_header(s, title, category):
        # Línea superior sutil de acento
        box(s, 0.0, 0.0, 13.333, 0.08, fill=ACCENT, radius=False)
        txt(s, 0.5, 0.22, 11.0, 0.25, category.upper(), size=10.5, bold=True, color=ACCENT)
        txt(s, 0.5, 0.46, 12.3, 0.52, title, size=21, bold=True, color=NAVY)
        box(s, 0.5, 1.03, 12.333, 0.02, fill=BORDER, radius=False)
        # Pie de página limpio
        txt(s, 0.5, 7.12, 8.5, 0.28, "LeoFit Solutions - Grupo 01 | UTP Curso Integrador II | Release v2.4.0", size=9.5, color=GRAY)
        txt(s, 10.5, 7.12, 2.33, 0.28, f"{slide_counter[0]} / {TOTAL_SLIDES}", size=9.5, bold=True, align="r", color=NAVY)

    def add_fit_picture(s, img_path, bx, by, bw, bh, border=False):
        if not os.path.exists(img_path):
            print(f"[WARN] Imagen no encontrada: {img_path}")
            return
        with Image.open(img_path) as im:
            iw, ih = im.size
        aspect = iw / float(ih)
        box_aspect = bw / float(bh)
        if aspect > box_aspect:
            w = bw
            h = bw / aspect
        else:
            h = bh
            w = bh * aspect
        x = bx + (bw - w) / 2.0
        y = by + (bh - h) / 2.0
        if border:
            box(s, x - 0.04, y - 0.04, w + 0.08, h + 0.08, fill=WHITE, line=BORDER, lw=1.0, radius=False)
        s.shapes.add_picture(img_path, Inches(x), Inches(y), width=Inches(w), height=Inches(h))

    def add_kpi_strip(s, items, y=6.32, h=0.66):
        """Agrega una fila de 3 o 4 tarjetas KPI compactas (menos texto, impacto visual)."""
        n = len(items)
        gap = 0.22
        total_w = 12.333
        w = (total_w - gap * (n - 1)) / n
        for i, (val, lbl, bg, fg) in enumerate(items):
            x = 0.5 + i * (w + gap)
            box(s, x, y, w, h, fill=bg, line=fg, lw=1.2)
            txt(s, x + 0.1, y + 0.05, w - 0.2, 0.30, val, size=13, bold=True, color=fg, align="c")
            txt(s, x + 0.1, y + 0.35, w - 0.2, 0.26, lbl, size=10, color=DARK, align="c")

    def add_notes(s, text):
        s.notes_slide.notes_text_frame.text = text

    def visual_slide(category, title, img_path, kpis, notes_text):
        """Plantilla estrella: 75% diagrama 300 DPI + barra inferior de 3-4 KPIs clave."""
        s = new_slide()
        add_header(s, title, category)
        add_fit_picture(s, img_path, 0.45, 1.12, 12.43, 5.08)
        add_kpi_strip(s, kpis, y=6.32, h=0.66)
        add_notes(s, notes_text)
        return s

    def dual_visual_slide(category, title, img_left, img_right, kpis, notes_text):
        """Plantilla comparativa: 2 gráficos/diagramas lado a lado + barra KPI inferior."""
        s = new_slide()
        add_header(s, title, category)
        add_fit_picture(s, img_left, 0.45, 1.15, 6.05, 5.02, border=True)
        add_fit_picture(s, img_right, 6.83, 1.15, 6.05, 5.02, border=True)
        add_kpi_strip(s, kpis, y=6.32, h=0.66)
        add_notes(s, notes_text)
        return s

    # =========================================================================
    # SLIDE 1: PORTADA INSTITUCIONAL (LIMPIA Y EJECUTIVA)
    # =========================================================================
    s1 = new_slide()
    box(s1, 0, 0, 13.333, 7.5, fill=NAVY, radius=False)
    box(s1, 0, 0, 0.28, 7.5, fill=ACCENT, radius=False)
    txt(s1, 0.85, 0.65, 11.5, 0.35, "UNIVERSIDAD TECNOLOGICA DEL PERU (UTP)  |  CURSO INTEGRADOR II: SOFTWARE",
        size=12, bold=True, color="94A3B8")
    txt(s1, 0.85, 1.25, 11.8, 1.5,
        "LEOFIT SOLUTIONS\nPlataforma Omnicanal de Pedidos, Stock ACID y Facturacion SUNAT",
        size=32, bold=True, color=WHITE)
    txt(s1, 0.85, 2.85, 11.0, 0.5,
        "Sustentacion Final - Release v2.4.0  |  Empresa: LeoFit Confecciones S.A.C. (Gamarra, Lima)",
        size=15, color="E2E8F0")

    # 4 KPIs destacados en portada
    hero_kpis = [
        ("206 Pruebas OK", "126 BE + 80 FE (100%)", "1E293B", "38BDF8"),
        ("SLI 99.93%", "1,439 / 1,440 sondas", "1E293B", "4ADE80"),
        ("p95 = 480 ms", "Meta SRE <= 700 ms", "1E293B", "FB923C"),
        ("RTO 3.2 s / RPO 0 s", "Neon PITR WAL activo", "1E293B", "A78BFA"),
    ]
    for i, (v, l, bg, fg) in enumerate(hero_kpis):
        x = 0.85 + i * 2.95
        box(s1, x, 3.65, 2.75, 1.05, fill=bg, line=fg, lw=1.4)
        txt(s1, x + 0.1, 3.78, 2.55, 0.42, v, size=15, bold=True, color=fg, align="c")
        txt(s1, x + 0.1, 4.24, 2.55, 0.35, l, size=10.5, color="E2E8F0", align="c")

    txt(s1, 0.85, 5.10, 6.45, 1.9,
        "EQUIPO DE INGENIERIA (GRUPO 01):\n"
        "- Lady Luz Loayza Rodriguez (U22221489) - Scrum Master / DevSecOps\n"
        "- Victor Leandro Cardenas Fernandez (U19217414) - Product Owner / DBA\n"
        "- Harley Anthony Roman Delgado (U21313032) - Frontend PWA / UI-UX\n"
        "- Jim Alessandro Davila Morales (U18206081) - QA Lead / Backend\n"
        "- Daniel Enrique Rojas Sanchez (U21214627) - Business Analyst / Cloud",
        size=10.8, color=WHITE)
    txt(s1, 7.4, 5.15, 5.2, 1.8,
        "DATOS ACADEMICOS Y STACK:\n"
        "- Docente Asesor: Ing. Enrique Lee Huamani Uriarte\n"
        "- Frontend: React 19 + Vite 6 + PWA (GitHub Pages)\n"
        "- Backend: Node 20 + Express 4 + TS (Render Cloud)\n"
        "- Base de Datos: Neon Serverless PostgreSQL 16 (BCNF)",
        size=11.5, color="CBD5E1")
    add_notes(s1,
        "SLIDE 1 - PORTADA:\n"
        "Buenas noches estimado docente asesor Ing. Enrique Lee Huamani y miembros del jurado. "
        "Presentamos LeoFit Solutions Release v2.4.0, una plataforma PWA omnicanal con backend transaccional ACID, "
        "facturacion electronica SUNAT UBL 2.1, pasarela Culqi con webhooks HMAC-SHA256 y 206 pruebas automatizadas en verde.")

    # =========================================================================
    # SLIDE 2: CONTEXTO DEL NEGOCIO Y MODELO TO-BE (BPMN VISUAL)
    # =========================================================================
    visual_slide(
        "1. Contexto Operativo y Transformacion",
        "De Cuadernos Manuales (AS-IS) al Flujo Digital Automatizado (BPMN TO-BE)",
        p("docs", "03_ARQUITECTURA_Y_DIAGRAMAS", "01_BPMN_TO-BE.png"),
        [
            ("-92% Tiempo de Ciclo", "De 25 min manual a 38.2 s", LBLUE, BLUE),
            ("0% Sobreventa Textil", "Bloqueo pesimista FOR UPDATE", LGREEN, GREEN),
            ("Despacho Dual", "Motorizado Lima + Encomienda", LORANGE, ACCENT),
            ("Trazabilidad 24/7", "Tracking publico sin login", LGRAY, NAVY),
        ],
        "SLIDE 2 - MODELO TO-BE:\n"
        "LeoFit Confecciones en Gamarra sufria sobreventa de tallas y retrasos al gestionar pedidos por WhatsApp y cuadernos. "
        "Este diagrama BPMN TO-BE muestra como automatizamos los 4 carriles: Cliente PWA, Motor Core ACID, Almacen Kanban y Courier, "
        "reduciendo el registro de pedidos de 25 minutos a 38.2 segundos promedio."
    )

    # =========================================================================
    # SLIDE 3: ARQUITECTURA LOGICA DE 3 CAPAS (CLEAN ARCHITECTURE)
    # =========================================================================
    visual_slide(
        "2. Arquitectura de Software",
        "Arquitectura Logica de 3 Capas y Protocolos de Comunicacion (v2.4.0)",
        p("docs", "03_ARQUITECTURA_Y_DIAGRAMAS", "apf3", "fig_arquitectura_logica.png"),
        [
            ("Presentacion PWA", "React 19 + WCAG 2.1 AA", LBLUE, BLUE),
            ("Aplicacion Clean Arch", "Express 4 + Zod + Circuit Breaker", LORANGE, ACCENT),
            ("Persistencia ACID", "Neon PostgreSQL 16 + PgBouncer", LGREEN, GREEN),
        ],
        "SLIDE 3 - ARQUITECTURA LOGICA:\n"
        "La solucion aplica Clean Architecture en 3 capas desacopladas. "
        "La capa de presentacion se comunica via HTTPS/JSON con Bearer JWT e Idempotency-Key; "
        "la capa de aplicacion aisla middlewares de seguridad y casos de uso; y la capa de datos ejecuta SQL parametrizado sobre Neon PostgreSQL 16."
    )

    # =========================================================================
    # SLIDE 4: MAPA MAESTRO DE COMUNICACION ENTRE SECCIONES (END-TO-END)
    # =========================================================================
    visual_slide(
        "2. Flujos de Comunicacion entre Secciones",
        "Mapa Maestro: Como se Comunican las 6 Secciones del Sistema (End-to-End)",
        p("docs", "03_ARQUITECTURA_Y_DIAGRAMAS", "apf3", "fig_comunicacion_modulos_e2e.png"),
        [
            ("6 Secciones Integradas", "Login, Catalogo, Pedidos, Pagos, SUNAT, BI", LBLUE, BLUE),
            ("Contratos Tipados", "services/api.ts -> Express 4 + Zod", LORANGE, ACCENT),
            ("Integridad Total", "206 pruebas (126 BE + 80 FE) OK", LGREEN, GREEN),
        ],
        "SLIDE 4 - COMUNICACION ENTRE SECCIONES (PREGUNTA DEL PROFESOR):\n"
        "Aqui mostramos de extremo a extremo como se comunica cada una de las 6 secciones de la aplicacion. "
        "Login usa /auth/login y rotacion /auth/refresh; Catalogo consulta /products y ajusta stock; "
        "Pedidos envia POST /orders con Idempotency-Key RFC 8785; Pagos concilia webhooks Culqi con HMAC-SHA256; "
        "Facturacion emite UBL 2.1 con Circuit Breaker; y Dashboard/Rastreo consumen vistas SQL y cache de 5 minutos."
    )

    # =========================================================================
    # SLIDE 5: FLUJO INTERNO DEL FRONTEND PWA
    # =========================================================================
    visual_slide(
        "2. Flujos de Comunicacion - Frontend",
        "Arquitectura Interna del Frontend PWA y Comunicacion con la API REST",
        p("docs", "03_ARQUITECTURA_Y_DIAGRAMAS", "01_frontend.png"),
        [
            ("6 Vistas RBAC", "AuthGuard por rol ADMIN / OPERADOR", LBLUE, BLUE),
            ("AppContext + api.ts", "Cache 5 min y refresh silencioso", LGRAY, NAVY),
            ("pdfGenerator Blob", "0 document.write / 0 XSS", LORANGE, ACCENT),
            ("Offline First", "Service Worker + IndexedDB", LGREEN, GREEN),
        ],
        "SLIDE 5 - ARQUITECTURA INTERNA FRONTEND:\n"
        "Las 6 vistas React no llaman directamente al servidor: despachan acciones a AppContext, que coordina services/api.ts "
        "(inyectando JWT e Idempotency-Key), normaliza DTOs en mappers.ts y genera comprobantes imprimibles de forma segura via Blob URL sin riesgos XSS."
    )

    # =========================================================================
    # SLIDE 6: FLUJO INTERNO DEL BACKEND (POST /api/orders)
    # =========================================================================
    visual_slide(
        "2. Flujos de Comunicacion - Backend",
        "Flujo Interno del Backend: Middlewares, Dominio y Transaccion ACID",
        p("docs", "03_ARQUITECTURA_Y_DIAGRAMAS", "03_backend.png"),
        [
            ("Cadena de Seguridad", "Helmet + CORS + RateLimit + JWT + Zod", LORANGE, ACCENT),
            ("Idempotencia RFC 8785", "Evita duplicados ante reintentos de red", LBLUE, BLUE),
            ("Bloqueo Pesimista", "SELECT FOR UPDATE anti-sobreventa (409)", LGREEN, GREEN),
        ],
        "SLIDE 6 - FLUJO INTERNO BACKEND:\n"
        "Cada peticion POST /api/orders recorre 4 etapas deterministas: llega con JWT e Idempotency-Key, "
        "atraviesa los middlewares de seguridad y validacion Zod, entra al OrderService y ejecuta una transaccion ACID "
        "en Neon PostgreSQL con bloqueo pesimista SELECT FOR UPDATE y triggers de descuento de stock."
    )

    # =========================================================================
    # SLIDE 7: SECUENCIA END-TO-END (PEDIDO + STOCK + PAGO + SUNAT)
    # =========================================================================
    visual_slide(
        "2. Flujos de Comunicacion - Secuencia",
        "Secuencia End-to-End: Pedido ACID, Webhook Culqi y Factura SUNAT",
        p("docs", "03_ARQUITECTURA_Y_DIAGRAMAS", "apf3", "fig_secuencia_pedido.png"),
        [
            ("Pasos 1-6 (Sincrono)", "Creacion de pedido y reserva ACID", LBLUE, BLUE),
            ("Pasos 7-8 (Asincrono)", "Webhook Culqi verificado con HMAC", LORANGE, ACCENT),
            ("Pasos 9-10 (Fiscal)", "XML UBL 2.1 + CDR + PDF seguro", LGREEN, GREEN),
        ],
        "SLIDE 7 - DIAGRAMA DE SECUENCIA END-TO-END:\n"
        "En 10 pasos trazables mostramos el flujo completo: primero la creacion sincrona del pedido con descuento atomico de stock (HTTP 201 o 409); "
        "luego la notificacion asincrona del webhook de Culqi validada en tiempo constante; "
        "y finalmente la emision del comprobante electronico SUNAT UBL 2.1 protegido por Circuit Breaker."
    )

    # =========================================================================
    # SLIDE 8: MAQUINA DE ESTADOS UML 2.5 DEL PEDIDO
    # =========================================================================
    visual_slide(
        "2. Flujos de Comunicacion - Ciclo Transaccional",
        "Maquina de Estados UML 2.5: Roles RBAC, Guardias y Efectos ACID",
        p("docs", "03_ARQUITECTURA_Y_DIAGRAMAS", "apf3", "fig_estados_pedido.png"),
        [
            ("4 Estados Operativos", "RECIBIDO -> PREPARACION -> EN_CAMINO -> ENTREGADO", LBLUE, BLUE),
            ("Cancelacion Solo ADMIN", "HTTP 403 a Operador / HTTP 409 si Entregado", LORANGE, ACCENT),
            ("Restitucion Atomica", "Trigger devuelve stock + order_status_history", LGREEN, GREEN),
        ],
        "SLIDE 8 - MAQUINA DE ESTADOS UML 2.5:\n"
        "Esta maquina de estados define con rigor de ingenieria quien dispara cada transicion, que guardias aplica el backend y que efecto ACID ocurre en base de datos. "
        "La cancelacion esta restringida a ADMIN, bloqueada con HTTP 409 una vez ENTREGADO y restituye automaticamente el inventario."
    )

    # =========================================================================
    # SLIDE 9: TOPOLOGIA CLOUD ACTUAL (ADR-001: RENDER + NEON)
    # =========================================================================
    visual_slide(
        "3. Decisiones de Arquitectura (ADR-001)",
        "Topologia Cloud en Produccion: GitHub Pages + Render + Neon PostgreSQL 16",
        p("docs", "03_ARQUITECTURA_Y_DIAGRAMAS", "apf3", "fig_despliegue.png"),
        [
            ("Costo MVP Actual", "S/ 0.00 / mes (FinOps optimizado)", LGREEN, GREEN),
            ("Portabilidad Docker", "0 vendor lock-in (PostgreSQL 16 puro)", LBLUE, BLUE),
            ("Disparador a AWS", "> 500 pedidos/dia o SLA > 99.95%", LORANGE, ACCENT),
        ],
        "SLIDE 9 - ADR-001 TOPOLOGIA ACTUAL:\n"
        "Para la etapa MVP de una PyME textil en Gamarra, ADR-001 justifica GitHub Pages CDN + Render Web Service + Neon Serverless PostgreSQL 16 "
        "con costo cero mensual y 99.93% de disponibilidad verificada. Todo corre en Docker estandar y SQL puro, listo para migrar sin reescribir codigo."
    )

    # =========================================================================
    # SLIDE 10: ARQUITECTURA OBJETIVO AWS MULTI-AZ (ADR-002)
    # =========================================================================
    visual_slide(
        "4. Arquitectura Objetivo en Escala (ADR-002)",
        "Maquetacion 100% Nativa en AWS: VPC Multi-AZ, ECS Fargate y RDS",
        p("docs", "03_ARQUITECTURA_Y_DIAGRAMAS", "apf3", "fig_aws_target_vpc.png"),
        [
            ("Aislamiento de Red", "Subred Publica (ALB) + Privadas (App/BD)", LBLUE, BLUE),
            ("Alta Disponibilidad", "ECS Fargate Auto Scaling + RDS Multi-AZ", LGREEN, GREEN),
            ("Complementos Externos", "OSE Nubefact + Culqi (no se reinventan)", LORANGE, ACCENT),
        ],
        "SLIDE 10 - ADR-002 ARQUITECTURA OBJETIVO AWS:\n"
        "Si LeoFit supera los 500 pedidos diarios o requiere SLA superior al 99.95%, esta arquitectura objetivo despliega el mismo contenedor Docker "
        "en ECS Fargate Multi-AZ y la misma base PostgreSQL 16 en Amazon RDS Multi-AZ, manteniendo OSE Nubefact y Culqi como servicios especializados."
    )

    # =========================================================================
    # SLIDE 11: INTEGRACIONES EXTERNAS (CULQI PCI-DSS + SUNAT UBL 2.1)
    # =========================================================================
    visual_slide(
        "5. Interoperabilidad Tributaria y Pagos",
        "Flujos Externos Auditados: Pasarela Culqi (PCI-DSS) y SUNAT (UBL 2.1)",
        p("docs", "03_ARQUITECTURA_Y_DIAGRAMAS", "apf3", "fig_sunat_culqi_flow.png"),
        [
            ("PCI-DSS SAQ-A", "Tokenizacion en cliente (0 PAN en BD)", LBLUE, BLUE),
            ("Contrato Culqi + HMAC", "24 pruebas automatizadas (PR #69)", LORANGE, ACCENT),
            ("SUNAT UBL 2.1", "23 pruebas + Circuit Breaker ante caida OSE", LGREEN, GREEN),
        ],
        "SLIDE 11 - PAGOS CULQI Y FACTURACION SUNAT:\n"
        "Arriba: el flujo de pago tokeniza tarjetas en el cliente (PCI-DSS SAQ-A) y concilia webhooks con firma HMAC-SHA256 en tiempo constante. "
        "Abajo: el motor tributario genera Boletas y Facturas UBL 2.1 con IGV exacto y Circuit Breaker para no detener ventas si el OSE externo falla."
    )

    # =========================================================================
    # SLIDE 12: RBAC Y SEGURIDAD CRIPTOGRAFICA
    # =========================================================================
    visual_slide(
        "6. Seguridad y Control de Acceso",
        "Principio de Minimo Privilegio (RBAC) y Blindaje Criptografico OWASP",
        p("docs", "03_ARQUITECTURA_Y_DIAGRAMAS", "apf3", "fig_rbac_seguridad.png"),
        [
            ("0 Secretos Fijos", "Fail-Fast JWT + .env parametrizado", LBLUE, BLUE),
            ("0 Vulnerabilidades", "npm audit SAST 0 criticas / 0 altas", LGREEN, GREEN),
            ("Proteccion Anti-XSS", "pdfGenerator Blob + Helmet CSP", LORANGE, ACCENT),
        ],
        "SLIDE 12 - RBAC Y SEGURIDAD:\n"
        "Aplicamos control de acceso estricto por rol: el Administrador gestiona catalogo, stock, anulaciones y facturacion; "
        "el Operador solo registra y avanza despachos, recibiendo HTTP 403 en rutas administrativas. Todo respaldado por TLS 1.3, bcrypt, JWT Fail-Fast y SQL parametrizado."
    )

    # =========================================================================
    # SLIDE 13: EVALUACION INTEGRAL ISO/IEC 25010:2023 (RADAR)
    # =========================================================================
    visual_slide(
        "7. Calidad de Software (ISO/IEC 25010:2023)",
        "Evaluacion Integral de las 8 Caracteristicas de Calidad (Indice 93.4%)",
        p("docs", "01_ENTREGA_FINAL_PROYECTO_SEMANA_18", "graficos", "fig01_radar_iso25010_2023.png"),
        [
            ("Indice Global 93.4%", "Todas las caracteristicas >= 88%", LGREEN, GREEN),
            ("Usabilidad SUS 88.5", "Grado A + 11 tests axe-core WCAG 2.1", LBLUE, BLUE),
            ("Madurez 100%", "206 / 206 pruebas aprobadas (0 fallos)", LORANGE, ACCENT),
        ],
        "SLIDE 13 - RADAR ISO/IEC 25010:2023:\n"
        "Evaluamos el producto bajo las 8 caracteristicas de ISO/IEC 25010:2023, alcanzando un indice global de 93.4%. "
        "Destacan Seguridad (96%), Confiabilidad (95%), Compatibilidad (94%) y Usabilidad certificada con SUS 88.5/100 y axe-core WCAG 2.1 AA."
    )

    # =========================================================================
    # SLIDE 14: RENDIMIENTO SEMANA 14 - LATENCIA k6
    # =========================================================================
    visual_slide(
        "8. Calidad de Rendimiento (Semana 14)",
        "Pruebas de Carga k6: Percentiles de Latencia p50 / p95 / p99 vs Meta SRE",
        p("docs", "01_ENTREGA_FINAL_PROYECTO_SEMANA_18", "graficos", "fig02_percentiles_latencia_k6.png"),
        [
            ("p95 = 480 ms", "31% por debajo de meta SRE (700 ms)", LGREEN, GREEN),
            ("p50 = 240 ms", "Respuesta fluida en flujo nominal", LBLUE, BLUE),
            ("0.00% Error HTTP", "Cero fallos bajo carga sostenida", LORANGE, ACCENT),
        ],
        "SLIDE 14 - RENDIMIENTO k6 PERCENTILES:\n"
        "En la Semana 14 sometimos la API a pruebas de carga con k6. El percentil p95 se situo en 480 ms, "
        "muy por debajo del umbral SRE de 700 ms, con mediana de 145 ms y 0% de errores HTTP."
    )

    # =========================================================================
    # SLIDE 15: CAPACIDAD MAXIMA, SATURACION Y SOAK TEST (DUAL VISUAL)
    # =========================================================================
    dual_visual_slide(
        "8. Calidad de Rendimiento (Semana 14)",
        "Curva de Saturacion (Stress) y Estabilidad Prolongada (Soak Test)",
        p("docs", "01_ENTREGA_FINAL_PROYECTO_SEMANA_18", "graficos", "fig04_saturacion_capacidad_throughput_cpu.png"),
        p("docs", "01_ENTREGA_FINAL_PROYECTO_SEMANA_18", "graficos", "fig03_bandas_latencia_tiempo_soak.png"),
        [
            ("Punto de Quiebre", "33-35 VUs (limite SRE 70% CPU)", LBLUE, BLUE),
            ("Throughput Maximo", "~47 TPS sostenidos (PgBouncer)", LGREEN, GREEN),
            ("Soak Test 60 min", "0 memory leaks / Heap < 185 MB", LORANGE, ACCENT),
        ],
        "SLIDE 15 - SATURACION Y SOAK TEST:\n"
        "A la izquierda, la curva de estres demuestra estabilidad hasta 100 usuarios virtuales concurrentes (58 req/s) antes del punto de saturacion de CPU. "
        "A la derecha, la prueba soak prolongada confirma estabilidad de memoria sin degradacion progresiva de latencia."
    )

    # =========================================================================
    # SLIDE 16: MANTENIBILIDAD SEMANA 15 (DUAL VISUAL)
    # =========================================================================
    dual_visual_slide(
        "9. Calidad de Mantenibilidad (Semana 15)",
        "Complejidad Ciclomatica McCabe y Cobertura por Capa Clean Architecture",
        p("docs", "01_ENTREGA_FINAL_PROYECTO_SEMANA_18", "graficos", "fig05_treemap_complejidad_ciclomatica.png"),
        p("docs", "01_ENTREGA_FINAL_PROYECTO_SEMANA_18", "graficos", "fig06_cobertura_por_capa.png"),
        [
            ("McCabe 1 a 3", "Umbral <= 4 (codigo simple y legible)", LGREEN, GREEN),
            ("0 Ciclos", "Dependencias unidireccionales limpias", LBLUE, BLUE),
            ("Cobertura > 80%", "100% en rutas, validadores y crypto", LORANGE, ACCENT),
        ],
        "SLIDE 16 - MANTENIBILIDAD SEMANA 15:\n"
        "El analisis estatico confirma complejidad ciclomatica de McCabe entre 1 y 3 en todos los modulos criticos (meta <= 4), "
        "cero dependencias circulares y una cobertura superior al 80% en capas de dominio y 100% en validadores y criptografia."
    )

    # =========================================================================
    # SLIDE 17: CONFIABILIDAD Y TOLERANCIA A FALLOS SEMANA 16 (DUAL VISUAL)
    # =========================================================================
    dual_visual_slide(
        "10. Confiabilidad y Resiliencia (Semana 16)",
        "Disponibilidad Empirica (SLI 99.93%) y Tolerancia a Fallos (Circuit Breaker)",
        p("docs", "01_ENTREGA_FINAL_PROYECTO_SEMANA_18", "graficos", "fig07_disponibilidad_monitoreo_s16.png"),
        p("docs", "01_ENTREGA_FINAL_PROYECTO_SEMANA_18", "graficos", "fig08_tolerancia_fallos_circuit_breaker_s16.png"),
        [
            ("SLI = 99.93%", "1,439 / 1,440 sondas OK (SLO 99.5%)", LGREEN, GREEN),
            ("Error Budget", "86% del presupuesto aun disponible", LBLUE, BLUE),
            ("Chaos Testing", "50% fallos OSE -> 0 caidas en API", LORANGE, ACCENT),
        ],
        "SLIDE 17 - CONFIABILIDAD Y CIRCUIT BREAKER:\n"
        "A la izquierda, el monitoreo continuo de 24 horas certifico un SLI de 99.93%, superando nuestro SLO de 99.5%. "
        "A la derecha, al inyectar 50% de fallos simulados al OSE externo, el Circuit Breaker aislo el error manteniendo 100% operativo el registro de pedidos."
    )

    # =========================================================================
    # SLIDE 18: PLAN DE RECUPERACION ANTE DESASTRES (DRP REC-01)
    # =========================================================================
    visual_slide(
        "10. Recuperacion ante Desastres (DRP)",
        "Simulacro Empirico REC-01: Backup Atomico, Cifrado y Restauracion ACID",
        p("docs", "02_CALIDAD_Y_AUDITORIA", "05_operaciones_respaldo_drp", "fig_drp_backup_restore.png"),
        [
            ("RTO Tecnico 3.2 s", "RTO Total 12 s (Meta <= 15 min)", LGREEN, GREEN),
            ("RPO = 0 s", "0 transacciones perdidas (PITR WAL)", LBLUE, BLUE),
            ("12 Tablas BCNF", "100% integridad referencial validada", LORANGE, ACCENT),
        ],
        "SLIDE 18 - SIMULACRO DRP REC-01:\n"
        "Ejecutamos un simulacro real de desastre restaurando la base de datos desde cero: la restauracion SQL tomo 3.2 segundos "
        "(12 segundos totales incluyendo smoke test de API), con RPO de cero segundos gracias a Neon PITR WAL."
    )

    # =========================================================================
    # SLIDE 19: ESTRATEGIA DE TESTING ISO 29119 (PIRAMIDE 206 PRUEBAS)
    # =========================================================================
    visual_slide(
        "11. Aseguramiento de Calidad (ISO/IEC/IEEE 29119)",
        "Estrategia Shift-Left y Piramide de 206 Pruebas Automatizadas",
        p("docs", "03_ARQUITECTURA_Y_DIAGRAMAS", "apf3", "fig_estrategia_pruebas.png"),
        [
            ("126 Pruebas Backend", "16 suites Jest + Supertest (ACID/SUNAT)", LBLUE, BLUE),
            ("80 Pruebas Frontend", "11 suites Vitest + RTL + axe-core WCAG", LORANGE, ACCENT),
            ("E2E Playwright", "0 consoleErrors / 0 failedRequests", LGREEN, GREEN),
        ],
        "SLIDE 19 - PIRAMIDE DE 206 PRUEBAS:\n"
        "Nuestra estrategia Shift-Left integra 206 pruebas automatizadas en 4 niveles: integracion backend ACID/SUNAT/Culqi (126), "
        "componentes UI y estado global (60), seguridad criptografica/SAST y 20 pruebas de usabilidad ISO 25010 y accesibilidad WCAG 2.1 con axe-core."
    )

    # =========================================================================
    # SLIDE 20: 27 SUITES ACTIVAS Y PIPELINE DEVSECOPS CI/CD (DUAL VISUAL)
    # =========================================================================
    dual_visual_slide(
        "11. Evidencia QA y Automatizacion CI/CD",
        "Distribucion de las 27 Suites Activas y Pipeline DevSecOps (5 Workflows)",
        p("docs", "03_ARQUITECTURA_Y_DIAGRAMAS", "apf3", "fig_pruebas_por_suite.png"),
        p("docs", "03_ARQUITECTURA_Y_DIAGRAMAS", "apf3", "fig_cicd.png"),
        [
            ("27 Suites en Verde", "100% aprobadas en cada Push / PR", LGREEN, GREEN),
            ("5 Workflows Activos", "CI/CD, SAST, Deploy, Lighthouse, Dependabot", LBLUE, BLUE),
            ("Suficiencia 137.3%", "206 pruebas vs 150 planificadas base", LORANGE, ACCENT),
        ],
        "SLIDE 20 - SUITES Y PIPELINE CI/CD:\n"
        "A la izquierda se detalla cada una de las 27 suites activas sin fallos. A la derecha, el pipeline de GitHub Actions "
        "ejecuta build estricto TypeScript, las 206 pruebas, auditoria SAST npm audit y despliegue automatico con Lighthouse en cloud."
    )

    # =========================================================================
    # SLIDE 21: EVOLUCION Y SANEAMIENTO DE DEUDA TECNICA (DUAL VISUAL)
    # =========================================================================
    dual_visual_slide(
        "12. Mejora Continua y Cierre (Semana 17-18)",
        "Evolucion de Calidad (v1.0 -> v2.4.0) y Cierre de 10/10 Deudas Tecnicas",
        p("docs", "01_ENTREGA_FINAL_PROYECTO_SEMANA_18", "graficos", "fig10_comparativa_mejoras_v240_s18.png"),
        p("docs", "02_CALIDAD_Y_AUDITORIA", "03_auditoria_y_cierre_proyecto", "fig_evolucion_deuda_tecnica.png"),
        [
            ("10 / 10 Cerradas", "100% deuda tecnica remediada", LGREEN, GREEN),
            ("Auditoria Externa", "0 secretos fijos / 0 XSS / 0 errores 401", LBLUE, BLUE),
            ("PR #69 Integrado", "+11 tests axe-core + contrato Culqi", LORANGE, ACCENT),
        ],
        "SLIDE 21 - SANEAMIENTO DE DEUDA TECNICA:\n"
        "Documentamos la evolucion verificable desde las entregas iniciales hasta Release v2.4.0: "
        "se cerraron los 10 items de deuda tecnica y los 3 hallazgos de auditoria automatizada (Docker parametrizado, impresion Blob anti-XSS y refresh condicional)."
    )

    # =========================================================================
    # SLIDE 22: SISTEMA OPERATIVO EN PRODUCCION (CAPTURA REAL EN VIVO)
    # =========================================================================
    s22 = new_slide()
    add_header(s22, "Sistema Operativo en Vivo en la Nube (GitHub Pages + Render + Neon)", "13. Despliegue en Produccion")
    add_fit_picture(
        s22,
        p("docs", "99_HISTORICO_ENTREGAS_ANTERIORES", "APF3", "01_DESARROLLO_Y_CALIDAD", "presentacion_sustentacion", "assets", "live_dashboard_prod.png"),
        0.45, 1.15, 8.2, 5.05, border=True
    )
    # Panel lateral derecho compacto (URLs y datos en vivo)
    box(s22, 8.95, 1.18, 3.88, 5.00, fill=LGRAY, line=BORDER, lw=1.2)
    txt(s22, 9.18, 1.38, 3.45, 0.38, "ENTORNO PRODUCTIVO EN VIVO", size=13, bold=True, color=NAVY)
    txt(s22, 9.18, 1.85, 3.45, 4.15,
        "Frontend PWA (Edge CDN):\n"
        "leofit-solutions-grupo01.github.io/\nleofit-pedidos-sistema/\n\n"
        "Backend API Health:\n"
        "leofit-pedidos-api.onrender.com/\napi/health\n\n"
        "Base de Datos:\n"
        "Neon Serverless PostgreSQL 16\n(PgBouncer + PITR WAL)\n\n"
        "Verificacion Playwright:\n"
        "0 errores consola | 0 fallos red",
        size=11.5, color=DARK)
    add_kpi_strip(s22, [
        ("PWA Instalable", "Movil y escritorio con cache offline", LBLUE, BLUE),
        ("HTTPS TLS 1.3", "Cifrado extremo a extremo activo", LGREEN, GREEN),
        ("Monitoreo 24/7", "Endpoint /api/health verificado", LORANGE, ACCENT),
    ])
    add_notes(s22,
        "SLIDE 22 - SISTEMA EN VIVO:\n"
        "Esta captura real muestra el dashboard productivo de LeoFit desplegado en GitHub Pages consumiendo la API en Render y Neon PostgreSQL 16, "
        "con indicadores en tiempo real, alertas de pedidos en riesgo y navegacion limpia para operadores y administradores.")

    # =========================================================================
    # SLIDE 23: MATRIZ EJECUTIVA DE DEFENSA ANTE EL JURADO (5 PREGUNTAS)
    # =========================================================================
    s23 = new_slide()
    add_header(s23, "Matriz Ejecutiva de Defensa ante el Jurado (5 Preguntas Clave)", "14. Defensa Tecnica")

    rows_data = [
        ("1. Por que Render + Neon y no AWS hoy?", "Costo S/ 0.00 en MVP, 0 vendor lock-in (Docker + PG 16) y migracion limpia al superar 500 ped/dia."),
        ("2. Como seria la arquitectura 100% AWS?", "Route 53 + CloudFront/S3 -> ALB -> ECS Fargate Multi-AZ -> RDS PG 16 Multi-AZ (~USD 185/mes)."),
        ("3. Como cumplen con SUNAT (UBL 2.1)?", "Boleta B001 / Factura F001 via OSE Nubefact, IGV exacto, CDR almacenado y Circuit Breaker."),
        ("4. Como protegen pagos y credenciales?", "PCI-DSS SAQ-A (tokenizacion Culqi), HMAC-SHA256 timingSafeEqual, TLS 1.3, bcrypt y JWT Fail-Fast."),
        ("5. Como demuestran calidad y flujos?", "206 pruebas (126 BE + 80 FE), SLI 99.93%, p95 480 ms, RTO 3.2 s, RPO 0 s y mapa E2E de 6 secciones."),
    ]
    y_pos = 1.25
    for idx, (q, a) in enumerate(rows_data):
        bg = LBLUE if idx % 2 == 0 else LGRAY
        box(s23, 0.5, y_pos, 4.3, 0.96, fill=NAVY, line=NAVY)
        txt(s23, 0.65, y_pos + 0.12, 4.0, 0.72, q, size=12, bold=True, color=WHITE, anchor="m")
        box(s23, 4.95, y_pos, 7.88, 0.96, fill=bg, line=BORDER, lw=1.0)
        txt(s23, 5.15, y_pos + 0.10, 7.5, 0.76, a, size=12, color=DARK, anchor="m")
        y_pos += 1.08

    add_notes(s23,
        "SLIDE 23 - MATRIZ DE DEFENSA ANTE EL JURADO:\n"
        "Resumimos las respuestas directas y cuantitativas a las 5 preguntas clave del jurado: decision FinOps ADR-001, "
        "escalamiento nativo AWS ADR-002, cumplimiento tributario SUNAT UBL 2.1, seguridad criptografica PCI-DSS/HMAC y certificacion ISO 25010.")

    # =========================================================================
    # SLIDE 24: CONCLUSIONES, IMPACTO Y CIERRE
    # =========================================================================
    s24 = new_slide()
    box(s24, 0, 0, 13.333, 7.5, fill=NAVY, radius=False)
    box(s24, 0, 0, 0.28, 7.5, fill=ACCENT, radius=False)
    txt(s24, 0.85, 0.55, 11.5, 0.35, "15. CONCLUSIONES Y CIERRE DEL PROYECTO FINAL", size=12, bold=True, color="FB923C")
    txt(s24, 0.85, 1.0, 11.5, 0.8, "LeoFit Solutions v2.4.0: Ingenieria Verificada y Lista para Operar", size=28, bold=True, color=WHITE)

    conclusions = [
        ("0% Sobreventa", "Control de inventario ACID\ncon SELECT FOR UPDATE\ny restitucion automatica", "1E293B", "4ADE80"),
        ("38.2 s / Pedido", "Reduccion del 92% en\ntiempo de registro\n(SUS 88.5 / WCAG 2.1 AA)", "1E293B", "38BDF8"),
        ("206 Pruebas OK", "126 BE + 80 FE (27 suites)\n0 criticas SAST\n0 errores Playwright", "1E293B", "FB923C"),
        ("99.93% SLI", "p95 = 480 ms | RTO 3.2 s\nRPO 0 s (Neon PITR WAL)\nMigracion AWS lista", "1E293B", "A78BFA"),
    ]
    for i, (tit, bod, bg, fg) in enumerate(conclusions):
        x = 0.85 + i * 2.95
        box(s24, x, 2.15, 2.75, 2.55, fill=bg, line=fg, lw=1.6)
        txt(s24, x + 0.12, 2.35, 2.51, 0.45, tit, size=17, bold=True, color=fg, align="c")
        txt(s24, x + 0.12, 2.95, 2.51, 1.55, bod, size=11.5, color="E2E8F0", align="c")

    txt(s24, 0.85, 5.25, 11.6, 0.7, "Muchas Gracias por su Atencion", size=26, bold=True, color=WHITE, align="c")
    txt(s24, 0.85, 6.0, 11.6, 0.6,
        "Grupo 01 - LeoFit Solutions  |  Quedamos atentos a sus preguntas y demostracion en vivo",
        size=13.5, color="CBD5E1", align="c")
    add_notes(s24,
        "SLIDE 24 - CONCLUSIONES Y CIERRE:\n"
        "Concluimos demostrando impacto real para LeoFit Confecciones: cero sobreventas, reduccion del 92% en el tiempo de registro, "
        "206 pruebas automatizadas en verde y 99.93% de disponibilidad en la nube. Muchas gracias, quedamos atentos a sus preguntas.")

    prs.save(OFFICIAL_PPTX)
    print(f"[OK] Presentacion Visual-First generada: {OFFICIAL_PPTX}")
    print(f"     Total diapositivas: {len(prs.slides)} slides ({len(prs.slides)}/24 con notas de orador)")
    print(f"     Tamano: {os.path.getsize(OFFICIAL_PPTX) / 1024:.1f} KB")


if __name__ == "__main__":
    create_deck()
