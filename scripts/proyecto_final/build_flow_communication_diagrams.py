# -*- coding: utf-8 -*-
"""
@file build_flow_communication_diagrams.py
@description Genera en 300 DPI los 4 diagramas de flujos y comunicación entre secciones
             de LeoFit (Release v2.4.0) con rigor de ingeniería y las 6 reglas de diseño:
             1. Área segura >= 60 px (pad_inches=0.28 + márgenes generosos).
             2. Cero superposición de etiquetas, notas o flechas.
             3. Cifras y versión unificadas: Release v2.4.0, 206 pruebas (126 BE + 80 FE),
                Neon Serverless PostgreSQL 16 (PgBouncer + PITR WAL).
             4. Fuentes legibles: >= 11 pt cuerpo/cajas, 14-16 pt títulos.
             5. Padding interno generoso en todas las cajas (>= 10 px).
             6. Alto contraste: fondos claros, texto oscuro (#0F172A / #1E293B).
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

plt.rcParams["font.sans-serif"] = "DejaVu Sans"
plt.rcParams["font.family"] = "sans-serif"

NAVY = "#0F172A"
DARK = "#1E293B"
COBALT = "#1665D8"
BLUE_BG = "#EFF6FF"
INDIGO = "#1E3A8A"
INDIGO_BG = "#E0E7FF"
EMERALD = "#15803D"
GREEN_BG = "#F0FDF4"
ORANGE = "#C2410C"
ORANGE_BG = "#FFF7ED"
CRIMSON = "#B91C1C"
RED_BG = "#FEF2F2"
SLATE_BG = "#F8FAFC"
BORDER = "#334155"

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def save_clean(fig, rel_path):
    full = os.path.join(BASE, rel_path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    fig.savefig(full, dpi=300, bbox_inches="tight", pad_inches=0.28, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"[OK 300 DPI] {rel_path}")


def draw_banner(ax, x, y, w, h, title, subtitle=None, fontsize=15):
    box = patches.FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.08,rounding_size=0.18",
        facecolor=NAVY, edgecolor=ORANGE, linewidth=2.0, zorder=2
    )
    ax.add_patch(box)
    if subtitle:
        ax.text(x + w / 2, y + h * 0.66, title, ha="center", va="center",
                fontsize=fontsize, weight="bold", color="#FFFFFF", zorder=3)
        ax.text(x + w / 2, y + h * 0.24, subtitle, ha="center", va="center",
                fontsize=11, color="#E2E8F0", zorder=3)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=fontsize, weight="bold", color="#FFFFFF", zorder=3)


def draw_box(ax, x, y, w, h, title, body=None, fc=BLUE_BG, ec=COBALT, title_color=NAVY,
             title_fs=12, body_fs=11, lw=1.8, body_align="center", title_y_ratio=0.78, body_y_ratio=0.35):
    box = patches.FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.16",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=2
    )
    ax.add_patch(box)
    if body:
        ax.text(x + w / 2, y + h * title_y_ratio, title, ha="center", va="center",
                fontsize=title_fs, weight="bold", color=title_color, zorder=3)
        tx = x + w / 2 if body_align == "center" else x + 0.25
        ax.text(tx, y + h * body_y_ratio, body, ha=body_align, va="center",
                fontsize=body_fs, color=DARK, linespacing=1.32, zorder=3)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=title_fs, weight="bold", color=title_color, linespacing=1.3, zorder=3)


def draw_arrow(ax, x1, y1, x2, y2, color=COBALT, label=None, lx=None, ly=None, ls="-", lw=2.0, fs=11):
    ax.annotate(
        "", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle="-|>,head_width=0.32,head_length=0.52", color=color, lw=lw, linestyle=ls),
        zorder=4
    )
    if label:
        mx = lx if lx is not None else (x1 + x2) / 2
        my = ly if ly is not None else (y1 + y2) / 2
        ax.text(
            mx, my, label, ha="center", va="center", fontsize=fs, weight="bold", color=color,
            bbox=dict(boxstyle="round,pad=0.20", facecolor="#FFFFFF", edgecolor=color, lw=1.0),
            zorder=5
        )


# ==============================================================================
# 1. fig_estados_pedido.png (Máquina de Estados UML 2.5 con RBAC, Guardias y ACID)
# ==============================================================================
def build_fig_estados_pedido():
    fig, ax = plt.subplots(figsize=(16.5, 9.6), facecolor="#FFFFFF")
    ax.set_xlim(0, 17.0)
    ax.set_ylim(0, 10.0)
    ax.axis("off")

    draw_banner(
        ax, 0.4, 8.75, 16.2, 0.95,
        "Máquina de Estados Determinista del Pedido (UML 2.5 · RBAC, Guardias y Efectos ACID)",
        "Contratos HTTP REST v2.4.0  |  order_status_enum en Neon PostgreSQL 16  |  Trazabilidad Inmutable",
        fontsize=14.8
    )

    # 4 Estados principales en fila superior (con espacio entre ellos para etiquetas de transición)
    states = [
        (0.4, 5.2, 3.3, 2.35, "1. RECIBIDO",
         "POST /api/orders\nIdempotency-Key (RFC 8785)\nSELECT FOR UPDATE\nDescuenta stock (ACID)",
         BLUE_BG, COBALT, NAVY),
        (4.7, 5.2, 3.3, 2.35, "2. PREPARACION",
         "PATCH /:id/status\nRol: OPERADOR / ADMIN\nPicking y empaque\nRegistro en historial",
         INDIGO_BG, INDIGO, INDIGO),
        (9.0, 5.2, 3.3, 2.35, "3. EN_CAMINO",
         "PATCH /:id/status\nRol: OPERADOR / ADMIN\nDespacho a courier\nTracking público activo",
         ORANGE_BG, ORANGE, ORANGE),
        (13.3, 5.2, 3.3, 2.35, "4. ENTREGADO",
         "Estado Terminal (Final)\nConfirma entrega cliente\nHabilita SUNAT UBL 2.1\nAnulación bloqueada (409)",
         GREEN_BG, EMERALD, EMERALD),
    ]
    for x, y, w, h, tit, bod, fc, ec, tc in states:
        draw_box(ax, x, y, w, h, tit, bod, fc=fc, ec=ec, title_color=tc,
                 title_fs=12, body_fs=11, title_y_ratio=0.83, body_y_ratio=0.38)

    # Transiciones horizontales con guardias claras arriba de cada flecha
    draw_arrow(ax, 3.72, 6.38, 4.68, 6.38, color=COBALT, lw=2.2)
    ax.text(4.2, 7.85, "PATCH\n[pago OK]", ha="center", va="center", fontsize=11, weight="bold", color=COBALT,
            bbox=dict(boxstyle="round,pad=0.18", facecolor="#FFFFFF", edgecolor=COBALT, lw=1.0))

    draw_arrow(ax, 8.02, 6.38, 8.98, 6.38, color=INDIGO, lw=2.2)
    ax.text(8.5, 7.85, "PATCH\n[empaque]", ha="center", va="center", fontsize=11, weight="bold", color=INDIGO,
            bbox=dict(boxstyle="round,pad=0.18", facecolor="#FFFFFF", edgecolor=INDIGO, lw=1.0))

    draw_arrow(ax, 12.32, 6.38, 13.28, 6.38, color=EMERALD, lw=2.2)
    ax.text(12.8, 7.85, "PATCH\n[recibido]", ha="center", va="center", fontsize=11, weight="bold", color=EMERALD,
            bbox=dict(boxstyle="round,pad=0.18", facecolor="#FFFFFF", edgecolor=EMERALD, lw=1.0))

    # Eventos externos paralelos (Webhook Culqi + Cancelación RBAC)
    draw_box(
        ax, 0.4, 2.15, 5.4, 2.05,
        "Webhook de Pago Culqi (Asíncrono)",
        "POST /api/webhooks/payment\nFirma HMAC-SHA256 (timingSafeEqual)\nActualiza payment_status = PAID (idempotente)",
        fc=SLATE_BG, ec=COBALT, title_color=COBALT, title_fs=11.5, body_fs=11, title_y_ratio=0.80, body_y_ratio=0.35
    )
    draw_arrow(ax, 2.05, 4.22, 2.05, 5.18, color=COBALT, ls="--", lw=1.9)

    # Estado Terminal CANCELADO (solo desde estados 1, 2 o 3 y solo rol ADMIN)
    draw_box(
        ax, 6.6, 2.15, 5.8, 2.05,
        "ESTADO TERMINAL: CANCELADO",
        "POST /api/orders/:id/cancel  [Solo rol ADMIN]\nGuardia: estado != ENTREGADO (si no -> HTTP 409)\nEfecto ACID: Trigger restituye stock en product_variants",
        fc=RED_BG, ec=CRIMSON, title_color=CRIMSON, title_fs=11.5, body_fs=11, title_y_ratio=0.80, body_y_ratio=0.35
    )
    # Flechas rojas punteadas desde RECIBIDO, PREPARACION y EN_CAMINO hacia CANCELADO
    draw_arrow(ax, 3.2, 5.18, 7.4, 4.22, color=CRIMSON, ls="--", lw=1.8)
    draw_arrow(ax, 6.35, 5.18, 9.0, 4.22, color=CRIMSON, ls="--", lw=1.8)
    draw_arrow(ax, 10.65, 5.18, 10.65, 4.22, color=CRIMSON, ls="--", lw=1.8)

    # Caja derecha de Bloqueo de Integridad / Auditoría
    draw_box(
        ax, 13.1, 2.15, 3.5, 2.05,
        "Auditoría y Reglas",
        "Tabla: order_status_history\nGuarda: user_id, timestamp\n403 si OPERADOR cancela\n409 si stock insuficiente",
        fc=SLATE_BG, ec=NAVY, title_color=NAVY, title_fs=11.5, body_fs=11, title_y_ratio=0.81, body_y_ratio=0.36
    )

    # Banda inferior de síntesis
    ax.text(
        8.5, 1.0,
        "Garantías de Ingeniería (Release v2.4.0): 0 sobreventas (SELECT FOR UPDATE)  |  0 pagos duplicados (HMAC + Idempotency-Key)  |  Trazabilidad 100% en PostgreSQL 16",
        ha="center", va="center", fontsize=11, weight="bold", color=NAVY,
        bbox=dict(boxstyle="round,pad=0.36", facecolor=SLATE_BG, edgecolor=BORDER, lw=1.2)
    )

    save_clean(fig, "docs/03_ARQUITECTURA_Y_DIAGRAMAS/apf3/fig_estados_pedido.png")


# ==============================================================================
# 2. fig_comunicacion_modulos_e2e.png (Mapa Maestro de Comunicación entre Secciones)
# ==============================================================================
def build_fig_comunicacion_modulos_e2e():
    fig, ax = plt.subplots(figsize=(16.8, 10.6), facecolor="#FFFFFF")
    ax.set_xlim(0, 17.4)
    ax.set_ylim(0, 11.2)
    ax.axis("off")

    draw_banner(
        ax, 0.4, 10.0, 16.6, 0.95,
        "Mapa Maestro de Comunicación entre Secciones (End-to-End · Release v2.4.0)",
        "Flujo exacto desde cada sección de la PWA hacia los contratos API REST, servicios externos y Neon PostgreSQL 16",
        fontsize=15
    )

    # Encabezados de las 4 columnas arquitectónicas
    cols = [
        (0.4, 3.6, "1. SECCIONES PWA\n(React 19 + AppContext)", BLUE_BG, COBALT),
        (4.5, 4.1, "2. CONTRATO HTTP / REST\n(services/api.ts -> Express 4)", INDIGO_BG, INDIGO),
        (9.1, 4.0, "3. DOMINIO Y SEGURIDAD\n(Middlewares + Servicios)", ORANGE_BG, ORANGE),
        (13.6, 3.4, "4. PERSISTENCIA / CLOUD\n(Neon PG 16 + Externos)", GREEN_BG, EMERALD),
    ]
    for cx, cw, ctit, cfc, cec in cols:
        draw_box(ax, cx, 8.95, cw, 0.80, ctit, fc=cfc, ec=cec, title_color=NAVY, title_fs=11)

    # 6 Filas: una por cada sección real de LeoFit
    rows = [
        ("A. Login y RBAC", "Login.tsx + AuthGuard",
         "POST /api/auth/login\nPOST /api/auth/refresh",
         "bcrypt (10 rondas)\nJWT HS256 + Refresh",
         "users · refresh_tokens\n(Rotación + Fail-Fast)",
         BLUE_BG, COBALT),
        ("B. Catálogo y Stock", "Productos.tsx + Variantes",
         "GET /api/products\nPATCH /variant/:id/stock",
         "verifyJWT + requireRole\nValidación Zod estricta",
         "products · product_variants\nÍndices B-Tree (SKU)",
         SLATE_BG, NAVY),
        ("C. Gestión de Pedidos", "PedidoForm + PedidosLista",
         "POST /api/orders\n(Idempotency-Key RFC 8785)",
         "OrderService + Repo\nBloqueo SELECT FOR UPDATE",
         "orders · order_items\nTrigger stock atómico",
         BLUE_BG, COBALT),
        ("D. Pagos y Webhooks", "Checkout + Conciliación",
         "POST /api/webhooks/payment\n(Cabecera X-Signature)",
         "HMAC-SHA256 timingSafe\nContrato HTTP Culqi",
         "Culqi API + payments\nidempotency_keys",
         ORANGE_BG, ORANGE),
        ("E. Facturación y PDF", "Comprobantes + Blob PDF",
         "POST /api/invoices/emit\nGET /api/invoices/:id",
         "InvoiceService (UBL 2.1)\nCircuit Breaker OSE",
         "SUNAT OSE + invoices\npdfGenerator (Blob seguro)",
         INDIGO_BG, INDIGO),
        ("F. Dashboard y Rastreo", "Dashboard + Analytics + Track",
         "GET /api/dashboard/metrics\nGET /api/orders/track/:code",
         "Consultas agregadas\nCaché AppContext (5 min)",
         "Vistas SQL + order_history\nService Worker / IndexedDB",
         GREEN_BG, EMERALD),
    ]

    y_top = 7.65
    row_h = 1.06
    gap = 0.22
    for idx, (s_tit, s_sub, api_txt, dom_txt, db_txt, rfc, rec) in enumerate(rows):
        y = y_top - idx * (row_h + gap)
        draw_box(ax, 0.4, y, 3.6, row_h, s_tit, s_sub, fc=rfc, ec=rec, title_color=NAVY,
                 title_fs=11.5, body_fs=11, title_y_ratio=0.72, body_y_ratio=0.28)
        draw_box(ax, 4.5, y, 4.1, row_h, api_txt, fc="#FFFFFF", ec=INDIGO, title_color=DARK, title_fs=11)
        draw_box(ax, 9.1, y, 4.0, row_h, dom_txt, fc="#FFFFFF", ec=ORANGE, title_color=DARK, title_fs=11)
        draw_box(ax, 13.6, y, 3.4, row_h, db_txt, fc=GREEN_BG if idx != 3 else ORANGE_BG,
                 ec=EMERALD if idx != 3 else ORANGE, title_color=DARK, title_fs=11)

        mid_y = y + row_h / 2
        draw_arrow(ax, 4.02, mid_y, 4.48, mid_y, color=rec, lw=1.9)
        draw_arrow(ax, 8.62, mid_y, 9.08, mid_y, color=INDIGO, lw=1.9)
        draw_arrow(ax, 13.12, mid_y, 13.58, mid_y, color=EMERALD, lw=1.9)

    ax.text(
        8.7, 0.55,
        "Comunicación verificada con 206 pruebas automatizadas (126 BE + 80 FE)  |  0 errores Playwright  |  p95 = 480 ms  |  SLI = 99.93%",
        ha="center", va="center", fontsize=11, weight="bold", color=NAVY,
        bbox=dict(boxstyle="round,pad=0.35", facecolor=SLATE_BG, edgecolor=BORDER, lw=1.2)
    )

    save_clean(fig, "docs/03_ARQUITECTURA_Y_DIAGRAMAS/apf3/fig_comunicacion_modulos_e2e.png")


# ==============================================================================
# 3. 01_frontend.png (Arquitectura Interna PWA v2.4.0 conectada al Backend Real)
# ==============================================================================
def build_01_frontend():
    fig, ax = plt.subplots(figsize=(15.8, 9.0), facecolor="#FFFFFF")
    ax.set_xlim(0, 16.4)
    ax.set_ylim(0, 9.5)
    ax.axis("off")

    draw_banner(
        ax, 0.4, 8.35, 15.6, 0.90,
        "Arquitectura Interna del Frontend PWA y Comunicación con API REST (v2.4.0)",
        "React 19 + TypeScript 5 + Vite 6 + Tailwind 4  |  Accesibilidad WCAG 2.1 AA (axe-core)",
        fontsize=15
    )

    # Capa Vistas (6 secciones reales)
    c1 = patches.FancyBboxPatch((0.4, 5.75), 15.6, 2.25, boxstyle="round,pad=0.06,rounding_size=0.18",
                                facecolor=SLATE_BG, edgecolor=NAVY, lw=1.8)
    ax.add_patch(c1)
    ax.text(0.7, 7.72, "CAPA DE VISTAS Y NAVEGACIÓN RBAC (react-router + AuthGuard)",
            ha="left", va="center", fontsize=11.5, weight="bold", color=NAVY)
    views = [
        ("Login.tsx", "Auth JWT"),
        ("Dashboard.tsx", "KPIs y SLA"),
        ("Pedidos.tsx", "Lista + Form"),
        ("Productos.tsx", "Stock y SKU"),
        ("Analytics.tsx", "Gráficos"),
        ("Rastreo.tsx", "Tracking 24/7"),
    ]
    for i, (vt, vb) in enumerate(views):
        draw_box(ax, 0.65 + i * 2.54, 6.0, 2.34, 1.35, vt, vb, fc="#FFFFFF", ec=COBALT,
                 title_fs=11, body_fs=11, title_y_ratio=0.70, body_y_ratio=0.30)

    draw_arrow(ax, 8.2, 5.72, 8.2, 5.08, color=COBALT, label="Acciones de UI y lectura reactiva", lx=8.2, ly=5.40)

    # Capa Estado y Servicios
    c2 = patches.FancyBboxPatch((0.4, 2.85), 15.6, 2.18, boxstyle="round,pad=0.06,rounding_size=0.18",
                                facecolor=BLUE_BG, edgecolor=COBALT, lw=1.8)
    ax.add_patch(c2)
    ax.text(0.7, 4.76, "CAPA DE ESTADO GLOBAL, CLIENTE HTTP Y UTILIDADES SEGURAS",
            ha="left", va="center", fontsize=11.5, weight="bold", color=COBALT)

    draw_box(ax, 0.65, 3.08, 3.6, 1.38, "AppContext.tsx",
             "Estado global + caché 5 min\nRefresh condicional (0 errores 401)",
             fc="#FFFFFF", ec=COBALT, title_fs=11.5, body_fs=11, title_y_ratio=0.76, body_y_ratio=0.32)
    draw_box(ax, 4.55, 3.08, 3.7, 1.38, "services/api.ts",
             "Cliente Axios + Bearer JWT\nIdempotency-Key + Refresh",
             fc="#FFFFFF", ec=INDIGO, title_fs=11.5, body_fs=11, title_y_ratio=0.76, body_y_ratio=0.32)
    draw_box(ax, 8.55, 3.08, 3.5, 1.38, "mappers.ts",
             "Normaliza DTOs API <-> UI\nTipado estricto TypeScript",
             fc="#FFFFFF", ec=COBALT, title_fs=11.5, body_fs=11, title_y_ratio=0.76, body_y_ratio=0.32)
    draw_box(ax, 12.35, 3.08, 3.4, 1.38, "pdfGenerator.ts",
             "Impresión segura vía Blob\n0 document.write / 0 XSS",
             fc=ORANGE_BG, ec=ORANGE, title_color=ORANGE, title_fs=11.5, body_fs=11, title_y_ratio=0.76, body_y_ratio=0.32)

    # Dos destinos abajo: API REST Backend (izquierda) y Persistencia Offline PWA (derecha)
    draw_arrow(ax, 6.4, 2.82, 5.0, 2.02, color=INDIGO, label="HTTPS /api/* (JSON)", lx=5.3, ly=2.45)
    draw_arrow(ax, 10.6, 2.82, 12.0, 2.02, color=EMERALD, label="Cache Offline", lx=11.8, ly=2.45)

    draw_box(ax, 0.4, 0.55, 8.8, 1.42,
             "Backend API REST v2.4.0 (Render Cloud + Neon PostgreSQL 16)",
             "Endpoints: /auth, /products, /orders, /invoices, /dashboard\nRespuestas JSON tipadas { success, data } (126 tests BE OK)",
             fc=INDIGO_BG, ec=INDIGO, title_color=INDIGO, title_fs=12, body_fs=11, title_y_ratio=0.72, body_y_ratio=0.28)

    draw_box(ax, 9.6, 0.55, 6.4, 1.42,
             "Soporte Offline PWA (Service Worker)",
             "IndexedDB + Cache Storage + Fallback controlado\nInstalable en Móvil y Escritorio (80 tests FE OK)",
             fc=GREEN_BG, ec=EMERALD, title_color=EMERALD, title_fs=12, body_fs=11, title_y_ratio=0.72, body_y_ratio=0.28)

    save_clean(fig, "docs/03_ARQUITECTURA_Y_DIAGRAMAS/01_frontend.png")


# ==============================================================================
# 4. fig_secuencia_pedido.png (Secuencia End-to-End: Pedido + Stock + Pago + SUNAT)
# ==============================================================================
def build_fig_secuencia_pedido():
    fig, ax = plt.subplots(figsize=(16.5, 10.2), facecolor="#FFFFFF")
    ax.set_xlim(0, 17.0)
    ax.set_ylim(0, 10.6)
    ax.axis("off")

    draw_banner(
        ax, 0.4, 9.45, 16.2, 0.90,
        "Diagrama de Secuencia End-to-End: Pedido ACID, Pago HMAC y Factura SUNAT (v2.4.0)",
        "Comunicación síncrona y asíncrona paso a paso entre PWA, API REST, Neon PostgreSQL 16 y Servicios Externos",
        fontsize=14.5
    )

    # 5 Participantes bien distribuidos (con margen derecho amplio para evitar cortes)
    xs = [1.8, 5.2, 8.6, 12.0, 15.2]
    names = [
        "Operador / Cliente\n(PWA React 19)",
        "API Express 4\n(Middlewares)",
        "Order & Invoice\nServices + Repo",
        "Neon PostgreSQL 16\n(ACID + Triggers)",
        "Culqi API /\nSUNAT OSE",
    ]
    colors = [COBALT, ORANGE, INDIGO, EMERALD, NAVY]
    for x, nm, col in zip(xs, names, colors):
        draw_box(ax, x - 1.35, 8.30, 2.70, 0.85, nm, fc=NAVY, ec=col, title_color="#FFFFFF", title_fs=11, lw=2.0)
        ax.plot([x, x], [0.95, 8.28], linestyle="--", color="#64748B", linewidth=1.4, zorder=1)

    # Pasos numerados (10 pasos súper claros y sin tocar bordes)
    steps = [
        (0, 1, 7.65, "1. POST /api/orders (Bearer JWT + Idempotency-Key)", COBALT, "-"),
        (1, 2, 7.00, "2. helmet · rateLimit · verifyJWT · Zod OK -> createOrder()", ORANGE, "-"),
        (2, 3, 6.35, "3. BEGIN TX + SELECT ... FOR UPDATE (bloqueo pesimista)", INDIGO, "-"),
        (2, 3, 5.70, "4. INSERT orders & order_items -> Trigger descuenta stock", EMERALD, "-"),
        (3, 2, 5.05, "5. COMMIT OK (orderCode LEO-AAAAMMDD-NNNNNN)", EMERALD, "--"),
        (2, 0, 4.40, "6. HTTP 201 Created (o 409 INSUFFICIENT_STOCK)", COBALT, "--"),
        (4, 1, 3.65, "7. Webhook Culqi: POST /api/webhooks/payment (HMAC-SHA256)", ORANGE, "-"),
        (1, 3, 3.00, "8. Valida timingSafeEqual -> UPDATE payment_status = PAID", ORANGE, "-"),
        (2, 4, 2.35, "9. POST /api/invoices/emit -> Envío XML UBL 2.1 (Circuit Breaker)", INDIGO, "-"),
        (4, 0, 1.70, "10. CDR SUNAT guardado en BD -> Comprobante PDF vía Blob", EMERALD, "--"),
    ]

    for i_from, i_to, y, lbl, col, ls in steps:
        x1, x2 = xs[i_from], xs[i_to]
        draw_arrow(ax, x1, y, x2, y, color=col, ls=ls, lw=2.0)
        mx = (x1 + x2) / 2
        ax.text(
            mx, y + 0.25, lbl, ha="center", va="center", fontsize=11, weight="bold", color=NAVY,
            bbox=dict(boxstyle="round,pad=0.14", facecolor="#FFFFFF", edgecolor="none", alpha=0.92),
            zorder=5
        )

    ax.text(
        8.5, 0.48,
        "Validado en CI/CD con suites orders (13), idempotency (14), paymentWebhook (21), integration_culqi (3) e invoices.sunat (23)  |  Release v2.4.0",
        ha="center", va="center", fontsize=11, weight="bold", color=NAVY,
        bbox=dict(boxstyle="round,pad=0.32", facecolor=SLATE_BG, edgecolor=BORDER, lw=1.2)
    )

    save_clean(fig, "docs/03_ARQUITECTURA_Y_DIAGRAMAS/apf3/fig_secuencia_pedido.png")


if __name__ == "__main__":
    print("Generando los 4 diagramas de ingeniería de flujos y comunicación en 300 DPI...")
    build_fig_estados_pedido()
    build_fig_comunicacion_modulos_e2e()
    build_01_frontend()
    build_fig_secuencia_pedido()
    print("[EXITO] Los 4 diagramas han sido generados en alta resolución (300 DPI).")
