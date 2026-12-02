# -*- coding: utf-8 -*-
"""
@file build_pptx_extra_diagrams.py
@description Genera 3 diagramas ejecutivos en 300 DPI para la presentación visual-first:
             1. fig_aws_target_vpc.png (ADR-002 Arquitectura Objetivo AWS Multi-AZ)
             2. fig_sunat_culqi_flow.png (Integración Tributaria SUNAT UBL 2.1 + Culqi PCI-DSS/HMAC)
             3. fig_rbac_seguridad.png (Matriz Visual RBAC Admin vs Operador + Blindaje Criptográfico)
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
             title_fs=12, body_fs=11, lw=1.8, title_y_ratio=0.78, body_y_ratio=0.35):
    box = patches.FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.16",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=2
    )
    ax.add_patch(box)
    if body:
        ax.text(x + w / 2, y + h * title_y_ratio, title, ha="center", va="center",
                fontsize=title_fs, weight="bold", color=title_color, zorder=3)
        ax.text(x + w / 2, y + h * body_y_ratio, body, ha="center", va="center",
                fontsize=body_fs, color=DARK, linespacing=1.32, zorder=3)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=title_fs, weight="bold", color=title_color, linespacing=1.3, zorder=3)


def draw_arrow(ax, x1, y1, x2, y2, color=COBALT, label=None, lx=None, ly=None, ls="-", lw=2.0):
    ax.annotate(
        "", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle="-|>,head_width=0.32,head_length=0.52", color=color, lw=lw, linestyle=ls),
        zorder=4
    )
    if label:
        mx = lx if lx is not None else (x1 + x2) / 2
        my = ly if ly is not None else (y1 + y2) / 2
        ax.text(
            mx, my, label, ha="center", va="center", fontsize=11, weight="bold", color=color,
            bbox=dict(boxstyle="round,pad=0.18", facecolor="#FFFFFF", edgecolor=color, lw=1.0),
            zorder=5
        )


# ==============================================================================
# 1. fig_aws_target_vpc.png (ADR-002 Arquitectura Objetivo AWS Multi-AZ)
# ==============================================================================
def build_fig_aws_target_vpc():
    fig, ax = plt.subplots(figsize=(16.2, 9.2), facecolor="#FFFFFF")
    ax.set_xlim(0, 16.8)
    ax.set_ylim(0, 9.6)
    ax.axis("off")

    draw_banner(
        ax, 0.4, 8.4, 16.0, 0.92,
        "Arquitectura Objetivo 100% Nativa en AWS (ADR-002 · VPC Multi-AZ)",
        "Escalamiento sin reescribir código (mismo Docker + PostgreSQL 16)  |  Disparadores: >500 pedidos/día o SLA >99.95%",
        fontsize=14.8
    )

    # Edge / DNS
    draw_box(ax, 0.4, 5.2, 3.0, 2.5,
             "Edge & CDN",
             "Route 53 (DNS)\nCloudFront + WAF\nS3 (PWA Estática)\nTLS 1.3 (ACM)",
             fc=BLUE_BG, ec=COBALT, title_fs=12, body_fs=11, title_y_ratio=0.82, body_y_ratio=0.38)

    # VPC Container
    vpc = patches.FancyBboxPatch((4.1, 2.1), 8.6, 5.9, boxstyle="round,pad=0.06,rounding_size=0.18",
                                 facecolor=SLATE_BG, edgecolor=NAVY, lw=2.0, zorder=1)
    ax.add_patch(vpc)
    ax.text(4.4, 7.72, "AWS VPC (10.0.0.0/16) · Aislamiento Multi-AZ (AZ-a / AZ-b)",
            ha="left", va="center", fontsize=11.5, weight="bold", color=NAVY, zorder=3)

    # Subred Pública: ALB
    draw_box(ax, 4.4, 5.7, 3.5, 1.65,
             "Subred Pública",
             "Application Load Balancer\nNAT Gateway + Health /health",
             fc=INDIGO_BG, ec=INDIGO, title_color=INDIGO, title_fs=11.5, body_fs=11, title_y_ratio=0.76, body_y_ratio=0.32)

    # Subred Privada App: ECS Fargate
    draw_box(ax, 8.5, 5.7, 3.9, 1.65,
             "Subred Privada (App)",
             "ECS Fargate (Node 20)\nAuto Scaling 2..6 tareas",
             fc=ORANGE_BG, ec=ORANGE, title_color=ORANGE, title_fs=11.5, body_fs=11, title_y_ratio=0.76, body_y_ratio=0.32)

    # Subred Privada Datos: RDS Multi-AZ
    draw_box(ax, 8.5, 2.45, 3.9, 2.25,
             "Subred Aislada (Datos)",
             "Amazon RDS PostgreSQL 16\nMulti-AZ + Read Replica\nBackups diarios + PITR",
             fc=GREEN_BG, ec=EMERALD, title_color=EMERALD, title_fs=11.5, body_fs=11, title_y_ratio=0.80, body_y_ratio=0.36)

    # Observabilidad y Secretos dentro de VPC
    draw_box(ax, 4.4, 2.45, 3.5, 2.25,
             "Seguridad y Ops",
             "AWS Secrets Manager\nCloudWatch Logs/Alarms\nECR (Imágenes Docker)",
             fc="#FFFFFF", ec=BORDER, title_color=NAVY, title_fs=11.5, body_fs=11, title_y_ratio=0.80, body_y_ratio=0.36)

    # Ecosistema Externo (Lo que AWS NO construye)
    draw_box(ax, 13.3, 4.95, 3.1, 2.75,
             "Ecosistema Externo",
             "OSE Nubefact\n(SUNAT UBL 2.1)\nCulqi / Niubiz\n(PCI-DSS + HMAC)",
             fc=ORANGE_BG, ec=ORANGE, title_color=ORANGE, title_fs=11.5, body_fs=11, title_y_ratio=0.83, body_y_ratio=0.38)

    draw_box(ax, 13.3, 2.1, 3.1, 2.35,
             "Migración Limpia",
             "Mismo contenedor\nMismo esquema SQL\nCosto est.: ~USD 185/m",
             fc=GREEN_BG, ec=EMERALD, title_color=EMERALD, title_fs=11.5, body_fs=11, title_y_ratio=0.80, body_y_ratio=0.36)

    # Flechas
    draw_arrow(ax, 3.42, 6.5, 4.38, 6.5, color=COBALT)
    draw_arrow(ax, 7.92, 6.5, 8.48, 6.5, color=INDIGO)
    draw_arrow(ax, 10.45, 5.68, 10.45, 4.72, color=EMERALD)
    draw_arrow(ax, 12.42, 6.5, 13.28, 6.5, color=ORANGE)
    draw_arrow(ax, 6.15, 4.72, 6.15, 5.68, color=BORDER, ls="--")

    ax.text(
        8.4, 0.95,
        "ADR-001 (Hoy): Render + Neon PostgreSQL 16 (S/ 0.00/mes)  |  ADR-002 (Escala): AWS ECS Fargate + RDS Multi-AZ (Portabilidad 100%)",
        ha="center", va="center", fontsize=11, weight="bold", color=NAVY,
        bbox=dict(boxstyle="round,pad=0.35", facecolor=SLATE_BG, edgecolor=BORDER, lw=1.2)
    )

    save_clean(fig, "docs/03_ARQUITECTURA_Y_DIAGRAMAS/apf3/fig_aws_target_vpc.png")


# ==============================================================================
# 2. fig_sunat_culqi_flow.png (Flujos Externos: SUNAT UBL 2.1 + Culqi PCI-DSS)
# ==============================================================================
def build_fig_sunat_culqi_flow():
    fig, ax = plt.subplots(figsize=(16.4, 9.2), facecolor="#FFFFFF")
    ax.set_xlim(0, 17.0)
    ax.set_ylim(0, 9.6)
    ax.axis("off")

    draw_banner(
        ax, 0.4, 8.4, 16.2, 0.92,
        "Integración con Servicios Externos: Pagos Culqi (PCI-DSS) y SUNAT (UBL 2.1)",
        "Flujos auditados en CI/CD con contrato HTTP Culqi (PR #69), HMAC-SHA256 y Circuit Breaker OSE",
        fontsize=14.8
    )

    # Bloque Superior: Flujo Pasarela de Pagos Culqi
    p1 = patches.FancyBboxPatch((0.4, 4.75), 16.2, 3.25, boxstyle="round,pad=0.06,rounding_size=0.18",
                                facecolor=BLUE_BG, edgecolor=COBALT, lw=1.8, zorder=1)
    ax.add_patch(p1)
    ax.text(0.7, 7.68, "1. FLUJO DE PAGOS DIGITALES Y WEBHOOKS (CULQI · PCI-DSS SAQ-A · 24 PRUEBAS)",
            ha="left", va="center", fontsize=11.5, weight="bold", color=COBALT, zorder=3)

    c_steps = [
        (0.7, "Cliente PWA", "Tokeniza tarjeta\n0 PAN en LeoFit\n(PCI-DSS SAQ-A)", "#FFFFFF", COBALT, NAVY),
        (4.75, "Backend LeoFit", "POST /v2/charges\nMonto en céntimos\nBearer Key (.env)", "#FFFFFF", INDIGO, INDIGO),
        (8.8, "Culqi API", "Procesa cargo PEN\nEmite webhook\nX-Signature HMAC", ORANGE_BG, ORANGE, ORANGE),
        (12.85, "Conciliación BD", "timingSafeEqual()\nIdempotencia OK\npayment = PAID", GREEN_BG, EMERALD, EMERALD),
    ]
    for idx, (x, tit, bod, fc, ec, tc) in enumerate(c_steps):
        draw_box(ax, x, 5.05, 3.45, 2.25, tit, bod, fc=fc, ec=ec, title_color=tc,
                 title_fs=11.5, body_fs=11, title_y_ratio=0.80, body_y_ratio=0.35)
        if idx < 3:
            draw_arrow(ax, x + 3.47, 6.18, x + 4.03, 6.18, color=COBALT, lw=2.0)

    # Bloque Inferior: Flujo Tributario SUNAT UBL 2.1
    p2 = patches.FancyBboxPatch((0.4, 1.15), 16.2, 3.25, boxstyle="round,pad=0.06,rounding_size=0.18",
                                facecolor=ORANGE_BG, edgecolor=ORANGE, lw=1.8, zorder=1)
    ax.add_patch(p2)
    ax.text(0.7, 4.08, "2. FLUJO DE FACTURACIÓN ELECTRÓNICA SUNAT (XML UBL 2.1 · OSE · 23 PRUEBAS)",
            ha="left", va="center", fontsize=11.5, weight="bold", color=ORANGE, zorder=3)

    s_steps = [
        (0.7, "Pedido Confirmado", "POST /invoices/emit\nBoleta (B001) DNI\nFactura (F001) RUC", "#FFFFFF", ORANGE, NAVY),
        (4.75, "Motor UBL 2.1", "IGV 18% exacto\nNumeración atómica\nCircuit Breaker OSE", "#FFFFFF", INDIGO, INDIGO),
        (8.8, "OSE / SUNAT", "Firma certificado\nValida padrón RUC\nEmite CDR (XML)", BLUE_BG, COBALT, COBALT),
        (12.85, "Entrega Cliente", "Guarda CDR + Hash\nPDF seguro (Blob)\nFallback PENDING", GREEN_BG, EMERALD, EMERALD),
    ]
    for idx, (x, tit, bod, fc, ec, tc) in enumerate(s_steps):
        draw_box(ax, x, 1.45, 3.45, 2.25, tit, bod, fc=fc, ec=ec, title_color=tc,
                 title_fs=11.5, body_fs=11, title_y_ratio=0.80, body_y_ratio=0.35)
        if idx < 3:
            draw_arrow(ax, x + 3.47, 2.58, x + 4.03, 2.58, color=ORANGE, lw=2.0)

    ax.text(
        8.5, 0.45,
        "Tolerancia a fallos validada: ante 50% de caídas del OSE externo, Circuit Breaker mantiene 100% de pedidos disponibles (Release v2.4.0)",
        ha="center", va="center", fontsize=11, weight="bold", color=NAVY,
        bbox=dict(boxstyle="round,pad=0.32", facecolor=SLATE_BG, edgecolor=BORDER, lw=1.2)
    )

    save_clean(fig, "docs/03_ARQUITECTURA_Y_DIAGRAMAS/apf3/fig_sunat_culqi_flow.png")


# ==============================================================================
# 3. fig_rbac_seguridad.png (Matriz RBAC + Blindaje Criptográfico en modo claro)
# ==============================================================================
def build_fig_rbac_seguridad():
    fig, ax = plt.subplots(figsize=(16.2, 9.0), facecolor="#FFFFFF")
    ax.set_xlim(0, 16.8)
    ax.set_ylim(0, 9.4)
    ax.axis("off")

    draw_banner(
        ax, 0.4, 8.2, 16.0, 0.92,
        "Control de Acceso por Roles (RBAC) y Blindaje Criptográfico (Release v2.4.0)",
        "Principio de Mínimo Privilegio (OWASP Top 10)  |  0 vulnerabilidades críticas SAST  |  0 secretos fijos",
        fontsize=14.8
    )

    # Columna Izquierda: ADMIN
    draw_box(
        ax, 0.4, 2.55, 7.6, 5.2,
        "PERFIL 1: ADMINISTRADOR (admin@leofit.pe · Acceso Total)",
        "• 200 OK   GET /api/dashboard/metrics (KPIs e ingresos)\n"
        "• 201 OK   POST /api/products (Crear prendas + audit_log)\n"
        "• 200 OK   PATCH /api/products/variant/:id/stock (Ajuste)\n"
        "• 201 OK   POST /api/orders (Transacción ACID de pedido)\n"
        "• 200 OK   POST /api/orders/:id/cancel (Restituye stock)\n"
        "• 201 OK   POST /api/invoices/emit (Comprobante SUNAT)",
        fc=GREEN_BG, ec=EMERALD, title_color=EMERALD, title_fs=12, body_fs=11, title_y_ratio=0.86, body_y_ratio=0.42
    )

    # Columna Derecha: OPERADOR
    draw_box(
        ax, 8.8, 2.55, 7.6, 5.2,
        "PERFIL 2: OPERADOR LOGÍSTICO (Mínimo Privilegio)",
        "• 200 OK   GET /api/products y GET /api/orders (Consulta)\n"
        "• 201 OK   POST /api/orders (Registro omnicanal WhatsApp)\n"
        "• 200 OK   PATCH /api/orders/:id/status (Avance despacho)\n"
        "• 403 DENY POST/PUT/DELETE /api/products (Bloqueado)\n"
        "• 403 DENY PATCH /variant/:id/stock (Bloqueado)\n"
        "• 403 DENY POST /api/orders/:id/cancel (Solo ADMIN)",
        fc=ORANGE_BG, ec=ORANGE, title_color=ORANGE, title_fs=12, body_fs=11, title_y_ratio=0.86, body_y_ratio=0.42
    )

    # Fila inferior: 4 Pilares de Seguridad Criptográfica
    pillars = [
        (0.4, "TLS 1.3 + Helmet", "Cifrado en tránsito\nCabeceras HSTS/CSP"),
        (4.5, "JWT HS256 Fail-Fast", "Refresh con rotación\n0 secretos por defecto"),
        (8.6, "bcrypt (10 rondas)", "Hashes irreversibles\nAnti fuerza bruta"),
        (12.7, "HMAC + Anti-SQLi", "timingSafeEqual()\nSQL parametrizado $1"),
    ]
    for px, ptit, pbod in pillars:
        draw_box(ax, px, 0.55, 3.7, 1.65, ptit, pbod, fc=BLUE_BG, ec=COBALT, title_color=NAVY,
                 title_fs=11.5, body_fs=11, title_y_ratio=0.75, body_y_ratio=0.30)

    save_clean(fig, "docs/03_ARQUITECTURA_Y_DIAGRAMAS/apf3/fig_rbac_seguridad.png")


if __name__ == "__main__":
    print("Generando los 3 diagramas ejecutivos adicionales en 300 DPI...")
    build_fig_aws_target_vpc()
    build_fig_sunat_culqi_flow()
    build_fig_rbac_seguridad()
    print("[EXITO] 3 diagramas generados correctamente.")
