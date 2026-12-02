# -*- coding: utf-8 -*-
"""
@file rebuild_legacy_diagrams.py
@description Reconstruye los 9 diagramas legados del Informe General Final en 300 DPI
             cumpliendo estrictamente las 6 reglas de diseño editorial:
             1. Área segura >= 60 px (pad_inches=0.28 + márgenes internos generosos).
             2. Cero superposición de etiquetas, notas o flechas.
             3. Cifras y versión unificadas: Release v2.4.0, 206 pruebas (126 BE + 80 FE),
                Neon Serverless PostgreSQL 16 (PgBouncer + PITR WAL).
             4. Fuentes legibles: >= 11 pt cuerpo/cajas, 14-16 pt títulos.
             5. Padding interno generoso en todas las cajas (>= 10 px).
             6. Alto contraste: fondos claros y texto oscuro (#0F172A / #1E293B).
"""

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

plt.rcParams["font.sans-serif"] = "DejaVu Sans"
plt.rcParams["font.family"] = "sans-serif"

NAVY = "#0F172A"
DARK = "#1E293B"
COBALT = "#1665D8"
BLUE_BG = "#EFF6FF"
EMERALD = "#15803D"
GREEN_BG = "#F0FDF4"
AMBER = "#B45309"
AMBER_BG = "#FFFBEB"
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
        ax.text(x + w / 2, y + h * 0.65, title, ha="center", va="center",
                fontsize=fontsize, weight="bold", color="#FFFFFF", zorder=3)
        ax.text(x + w / 2, y + h * 0.25, subtitle, ha="center", va="center",
                fontsize=11, color="#E2E8F0", zorder=3)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=fontsize, weight="bold", color="#FFFFFF", zorder=3)


def draw_box(ax, x, y, w, h, title, body=None, fc=BLUE_BG, ec=COBALT, title_color=NAVY,
             title_fs=12, body_fs=11, lw=1.8, body_align="center"):
    box = patches.FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.16",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=2
    )
    ax.add_patch(box)
    if body:
        ax.text(x + w / 2, y + h * 0.76, title, ha="center", va="center",
                fontsize=title_fs, weight="bold", color=title_color, zorder=3)
        tx = x + w / 2 if body_align == "center" else x + 0.35
        ax.text(tx, y + h * 0.35, body, ha=body_align, va="center",
                fontsize=body_fs, color=DARK, linespacing=1.35, zorder=3)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=title_fs, weight="bold", color=title_color, linespacing=1.3, zorder=3)


def draw_arrow(ax, x1, y1, x2, y2, color=COBALT, label=None, lx=None, ly=None, ls="-", lw=2.2):
    ax.annotate(
        "", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle="-|>,head_width=0.35,head_length=0.55", color=color, lw=lw, linestyle=ls),
        zorder=4
    )
    if label:
        mx = lx if lx is not None else (x1 + x2) / 2
        my = ly if ly is not None else (y1 + y2) / 2
        ax.text(
            mx, my, label, ha="center", va="center", fontsize=11, weight="bold", color=color,
            bbox=dict(boxstyle="round,pad=0.22", facecolor="#FFFFFF", edgecolor=color, lw=1.0),
            zorder=5
        )


# ==============================================================================
# 1. fig_despliegue.png (GitHub Pages + Render + Neon Serverless PostgreSQL 16)
# ==============================================================================
def build_fig_despliegue():
    fig, ax = plt.subplots(figsize=(15.5, 8.6), facecolor="#FFFFFF")
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 9.2)
    ax.axis("off")

    draw_banner(
        ax, 0.4, 8.0, 15.2, 0.95,
        "Topología de Despliegue Cloud en Producción (Release v2.4.0)",
        "GitHub Pages Edge CDN + Render Web Service (Node 20) + Neon Serverless PostgreSQL 16",
        fontsize=15.5
    )

    # Cliente PWA
    draw_box(ax, 0.4, 4.0, 3.0, 2.3,
             "Cliente PWA",
             "React 19 + Vite 6\nInstalable (Móvil / PC)\nOffline IndexedDB",
             fc=SLATE_BG, ec=NAVY, title_fs=12.5, body_fs=11)

    # GitHub Pages CDN
    draw_box(ax, 4.6, 5.7, 3.8, 1.9,
             "GitHub Pages Edge CDN",
             "Frontend Estático (dist)\nTLS 1.3 + Brotli Global",
             fc=BLUE_BG, ec=COBALT, title_fs=12.5, body_fs=11)

    # Render Backend
    draw_box(ax, 8.8, 3.9, 3.3, 2.5,
             "Render Web Service",
             "API REST v2.4.0 (Node 20)\nHealth: /api/health\nCircuit Breaker + Zod",
             fc=BLUE_BG, ec=COBALT, title_fs=12.5, body_fs=11)

    # Neon PostgreSQL 16
    draw_box(ax, 12.7, 3.9, 2.9, 2.5,
             "Neon PostgreSQL 16",
             "Serverless ACID (BCNF)\nPgBouncer (20 conex.)\nPITR WAL (RPO = 0 s)",
             fc=GREEN_BG, ec=EMERALD, title_color=EMERALD, title_fs=12.5, body_fs=11)

    # GitHub Actions CI/CD
    draw_box(ax, 4.6, 1.6, 3.8, 2.0,
             "GitHub Actions CI/CD",
             "206 Pruebas (126 BE + 80 FE)\nSAST npm audit (0 críticas)\nDeploy + Lighthouse Cloud",
             fc=SLATE_BG, ec=NAVY, title_fs=12, body_fs=11)

    # Entorno Local Docker
    draw_box(ax, 8.8, 1.6, 6.8, 2.0,
             "Entorno Local / Staging (Docker Compose)",
             "PostgreSQL 16 + PgBouncer\nVariables .env parametrizadas (0 secretos fijos)",
             fc=ORANGE_BG, ec=ORANGE, title_color=ORANGE, title_fs=12, body_fs=11)

    # Flechas sin colisión
    draw_arrow(ax, 3.4, 5.8, 4.6, 6.6, color=COBALT, label="GET estáticos", lx=3.8, ly=6.85)
    draw_arrow(ax, 3.4, 5.05, 8.8, 5.05, color=COBALT, label="HTTPS /api/* (JWT + Idempotency-Key)", lx=6.1, ly=5.05)
    draw_arrow(ax, 12.1, 5.15, 12.7, 5.15, color=EMERALD)
    ax.text(12.4, 5.6, "TLS", ha="center", va="center", fontsize=11, weight="bold", color=EMERALD)
    draw_arrow(ax, 6.5, 3.6, 6.5, 5.7, color=NAVY, label="Publica dist", lx=6.5, ly=4.25, ls="--")

    # Leyenda inferior
    ax.text(8.0, 0.75,
            "Monitoreo SLI verificado: 99.93% (1,439/1,440 sondas)  |  RTO = 3.2 s (12 s total)  |  RPO = 0 s (Neon PITR WAL)  |  Release v2.4.0",
            ha="center", va="center", fontsize=11, weight="bold", color=NAVY,
            bbox=dict(boxstyle="round,pad=0.35", facecolor=SLATE_BG, edgecolor=BORDER, lw=1.2))

    save_clean(fig, "docs/03_ARQUITECTURA_Y_DIAGRAMAS/apf3/fig_despliegue.png")


# ==============================================================================
# 2. fig_estrategia_pruebas.png (Pirámide de 206 Pruebas sin desbordes)
# ==============================================================================
def build_fig_estrategia_pruebas():
    fig, ax = plt.subplots(figsize=(15.0, 8.6), facecolor="#FFFFFF")
    ax.set_xlim(0, 15.5)
    ax.set_ylim(0, 9.2)
    ax.axis("off")

    draw_banner(
        ax, 0.4, 8.0, 14.7, 0.95,
        "Estrategia Shift-Left y Pirámide de 206 Pruebas Automatizadas (Release v2.4.0)",
        "Cobertura integral: Backend Jest (126) + Frontend Vitest & axe-core WCAG 2.1 (80) = 206 pruebas (100% OK)",
        fontsize=15
    )

    # 4 niveles bien proporcionados (generoso padding interno en los 4 niveles)
    levels = [
        (0.4, 6.15, 14.7, 1.45, BLUE_BG, COBALT, NAVY,
         "Nivel 1 · Integración Backend, Contratos REST y Concurrencia ACID (126 Pruebas · 16 Suites Jest)",
         "Pedidos atómicos (SELECT FOR UPDATE), Idempotencia RFC 8785, SUNAT UBL 2.1, Contrato HTTP Culqi (PR #69) y RBAC"),
        (0.9, 4.45, 13.7, 1.45, "#E0E7FF", "#1E3A8A", NAVY,
         "Nivel 2 · Componentes UI, Estado Global y Flujos Frontend (60 Pruebas · 9 Suites Vitest + RTL)",
         "AppContext, PedidoForm, Mappers, API Client con Refresh Silencioso, Generador PDF Blob y Gráficos de Rendimiento"),
        (1.4, 2.75, 12.7, 1.45, ORANGE_BG, ORANGE, ORANGE,
         "Nivel 3 · Seguridad Criptográfica y Auditoría Estática (5 Tests + SAST npm audit)",
         "JWT HS256 Fail-Fast, Bcrypt Salt 10, Webhooks HMAC-SHA256 timingSafeEqual\nTLS 1.3 en tránsito y 0 vulnerabilidades críticas"),
        (1.9, 1.05, 11.7, 1.45, GREEN_BG, EMERALD, EMERALD,
         "Nivel 4 · Usabilidad ISO/IEC 25010 y Accesibilidad WCAG 2.1 AA (20 Pruebas FE)",
         "9 pruebas usabilidad ISO 25010 (SUS 88.5/100) + 11 pruebas axe-core WCAG 2.1 (PR #69)\nVerificación E2E automatizada en Playwright (0 errores)"),
    ]
    for x, y, w, h, fc, ec, tc, tit, bod in levels:
        draw_box(ax, x, y, w, h, tit, bod, fc=fc, ec=ec, title_color=tc, title_fs=12, body_fs=11)

    ax.text(7.75, 0.45,
            "Total Certificado en CI/CD: 206 Pruebas Automatizadas Aprobadas (100% Éxito)  |  0 Fallos  |  0 Errores Playwright  |  Release v2.4.0",
            ha="center", va="center", fontsize=11.5, weight="bold", color=NAVY,
            bbox=dict(boxstyle="round,pad=0.32", facecolor=SLATE_BG, edgecolor=NAVY, lw=1.2))

    save_clean(fig, "docs/03_ARQUITECTURA_Y_DIAGRAMAS/apf3/fig_estrategia_pruebas.png")


# ==============================================================================
# 3. fig_pruebas_por_suite.png (27 Suites Activas · 206 Pruebas: 126 BE + 80 FE)
# ==============================================================================
def build_fig_pruebas_por_suite():
    be_suites = [
        ("invoices.sunat", 23),
        ("auth", 20),
        ("paymentWebhook.hardening", 15),
        ("orders", 13),
        ("idempotency (JCS)", 9),
        ("integration_external", 7),
        ("paymentWebhook", 6),
        ("security (OWASP/TLS)", 5),
        ("webhook (HMAC)", 5),
        ("idempotency.concurrency", 5),
        ("refresh (JWT)", 4),
        ("integration_culqi_contract", 3),
        ("regression_api_contract", 3),
        ("clients_dashboard", 3),
        ("products", 3),
        ("jwt (Fail-Fast)", 2),
    ]  # Suma EXACTA = 126

    fe_suites = [
        ("AppContext", 13),
        ("allTabsFunctional", 12),
        ("usability_ui_iso25010 (axe)", 11),
        ("mappers", 11),
        ("usability_iso25010", 9),
        ("api (Axios/JWT)", 7),
        ("authGuard (RBAC)", 6),
        ("mockData", 4),
        ("PerformanceCharts", 3),
        ("PedidoForm", 3),
        ("pdfGenerator (Blob)", 1),
    ]  # Suma EXACTA = 80

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16.0, 8.2), facecolor="#FFFFFF")

    # Backend
    b_names = [s[0] for s in be_suites]
    b_vals = [s[1] for s in be_suites]
    y1 = np.arange(len(b_names))
    bars1 = ax1.barh(y1, b_vals, color="#1E3A8A", edgecolor=NAVY, height=0.65)
    ax1.set_yticks(y1)
    ax1.set_yticklabels(b_names, fontsize=11, weight="bold", color=NAVY)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 28)
    ax1.set_xlabel("Casos aprobados (Total Backend = 126, 0 fallos)", fontsize=11, weight="bold", color=NAVY)
    ax1.set_title("Backend · Jest + Supertest (16 Suites · 126 OK)", fontsize=13, weight="bold", color=NAVY, pad=12)
    ax1.grid(axis="x", linestyle=":", alpha=0.6)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    for bar, v in zip(bars1, b_vals):
        ax1.text(v + 0.5, bar.get_y() + bar.get_height() / 2, str(v), va="center", fontsize=11, weight="bold", color=NAVY)

    # Frontend
    f_names = [s[0] for s in fe_suites]
    f_vals = [s[1] for s in fe_suites]
    y2 = np.arange(len(f_names))
    bars2 = ax2.barh(y2, f_vals, color=ORANGE, edgecolor=NAVY, height=0.65)
    ax2.set_yticks(y2)
    ax2.set_yticklabels(f_names, fontsize=11, weight="bold", color=NAVY)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 17)
    ax2.set_xlabel("Casos aprobados (Total Frontend = 80, 0 fallos)", fontsize=11, weight="bold", color=NAVY)
    ax2.set_title("Frontend · Vitest + RTL + axe-core (11 Suites · 80 OK)", fontsize=13, weight="bold", color=NAVY, pad=12)
    ax2.grid(axis="x", linestyle=":", alpha=0.6)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    for bar, v in zip(bars2, f_vals):
        ax2.text(v + 0.35, bar.get_y() + bar.get_height() / 2, str(v), va="center", fontsize=11, weight="bold", color=NAVY)

    fig.suptitle(
        "Distribución Oficial de las 206 Pruebas Automatizadas por Suite (27 Suites Activas · Release v2.4.0)",
        fontsize=15, weight="bold", color=NAVY, y=0.99
    )
    plt.tight_layout(rect=[0, 0, 1, 0.94])
    save_clean(fig, "docs/03_ARQUITECTURA_Y_DIAGRAMAS/apf3/fig_pruebas_por_suite.png")


# ==============================================================================
# 4. fig_cicd.png (206 Pruebas + 5 Workflows incluyendo quality-cloud.yml)
# ==============================================================================
def build_fig_cicd():
    fig, ax = plt.subplots(figsize=(15.5, 6.4), facecolor="#FFFFFF")
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 6.8)
    ax.axis("off")

    draw_banner(
        ax, 0.4, 5.65, 15.2, 0.85,
        "Pipeline de Integración y Despliegue Continuo DevSecOps (Release v2.4.0)",
        fontsize=15
    )

    stages = [
        (0.4, "1. Push / PR\na main", "Rama protegida\nRevisión pares", BLUE_BG, COBALT),
        (3.0, "2. Instalación\nnpm ci", "Lockfiles exactos\nNode 20 / 22", BLUE_BG, COBALT),
        (5.6, "3. Build\ntsc + vite", "0 errores TS\nBundle PWA", BLUE_BG, COBALT),
        (8.2, "4. QA Suite\n206 Pruebas", "126 BE + 80 FE\naxe-core WCAG", BLUE_BG, COBALT),
        (10.8, "5. Seguridad\nSAST Audit", "npm audit: 0 crit.\n0 secretos Git", ORANGE_BG, ORANGE),
        (13.4, "6. Deploy\nProducción", "Pages + Render\nSmoke + LH", GREEN_BG, EMERALD),
    ]
    for idx, (x, tit, bod, fc, ec) in enumerate(stages):
        draw_box(ax, x, 2.7, 2.2, 2.4, tit, bod, fc=fc, ec=ec, title_fs=11.5, body_fs=11)
        if idx < len(stages) - 1:
            draw_arrow(ax, x + 2.22, 3.9, x + 2.58, 3.9, color=NAVY, lw=2.0)

    draw_box(
        ax, 0.4, 0.55, 15.2, 1.75,
        "5 Workflows Activos en .github/workflows/ (Verificados en Verde)",
        "backend-ci-cd.yml  |  security-scan.yml (SAST y secretos)  |  deploy.yml (GitHub Pages)\n"
        "quality-cloud.yml (Lighthouse + Smoke Cloud)  |  dependabot.yml",
        fc=SLATE_BG, ec=NAVY, title_fs=12, body_fs=11
    )

    save_clean(fig, "docs/03_ARQUITECTURA_Y_DIAGRAMAS/apf3/fig_cicd.png")


# ==============================================================================
# 5. 03_backend.png (Arquitectura Interna Backend v2.4.0 sin solapamientos)
# ==============================================================================
def build_03_backend():
    fig, ax = plt.subplots(figsize=(15.5, 7.2), facecolor="#FFFFFF")
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 7.6)
    ax.axis("off")

    draw_banner(
        ax, 0.4, 6.45, 15.2, 0.85,
        "Arquitectura Interna del Backend y Flujo POST /api/orders (Clean Architecture · v2.4.0)",
        fontsize=15
    )

    # 4 bloques bien espaciados con espacio dedicado para las flechas etiquetadas
    draw_box(ax, 0.4, 3.2, 3.1, 2.6,
             "1. Cliente PWA",
             "POST /api/orders\nBearer JWT\nIdempotency-Key",
             fc=BLUE_BG, ec=COBALT, title_fs=12, body_fs=11)

    draw_box(ax, 4.45, 3.2, 3.2, 2.6,
             "2. Middlewares",
             "helmet · cors · rateLimit\nverifyJWT · requireRole\nZod + Circuit Breaker",
             fc=ORANGE_BG, ec=ORANGE, title_color=ORANGE, title_fs=12, body_fs=11)

    draw_box(ax, 8.6, 3.2, 3.2, 2.6,
             "3. Dominio y Servicio",
             "OrderController\nOrderService + Repo\nIdempotencia RFC 8785",
             fc=BLUE_BG, ec="#1E3A8A", title_fs=12, body_fs=11)

    draw_box(ax, 12.75, 3.2, 2.85, 2.6,
             "4. Neon PostgreSQL",
             "ACID (PgBouncer)\nSELECT FOR UPDATE\nTriggers + PITR WAL",
             fc=GREEN_BG, ec=EMERALD, title_color=EMERALD, title_fs=12, body_fs=11)

    # Flechas con etiquetas arriba de la flecha (cero colisión con las cajas)
    draw_arrow(ax, 3.52, 4.5, 4.43, 4.5, color=COBALT, label="HTTPS", lx=3.97, ly=5.05)
    draw_arrow(ax, 7.67, 4.5, 8.58, 4.5, color=ORANGE, label="DTO OK", lx=8.12, ly=5.05)
    draw_arrow(ax, 11.82, 4.5, 12.73, 4.5, color=EMERALD, label="SQL $1", lx=12.27, ly=5.05)

    draw_box(
        ax, 0.4, 0.65, 15.2, 1.9,
        "Respuesta Estandarizada HTTP 201 Created y Protecciones Activas (v2.4.0)",
        "Envelope JSON: { success: true, data: { orderCode: 'LEO-AAAAMMDD-NNNNNN', status: 'RECIBIDO', total } }\n"
        "Defensas: SQL Parametrizado Anti-SQLi  |  Bloqueo Pesimista Anti-Sobreventa (409)  |  Webhooks HMAC-SHA256",
        fc=SLATE_BG, ec=NAVY, title_fs=12, body_fs=11
    )

    save_clean(fig, "docs/03_ARQUITECTURA_Y_DIAGRAMAS/03_backend.png")


# ==============================================================================
# 6. fig_arquitectura_logica.png (v2.4.0 + Neon PostgreSQL 16 sin desbordes)
# ==============================================================================
def build_fig_arquitectura_logica():
    fig, ax = plt.subplots(figsize=(15.5, 9.8), facecolor="#FFFFFF")
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 10.4)
    ax.axis("off")

    draw_banner(
        ax, 0.4, 9.3, 15.2, 0.85,
        "Arquitectura Lógica de LeoFit (Cliente PWA - API REST v2.4.0 - Neon PostgreSQL 16)",
        fontsize=15
    )

    # Capa 1: Presentación
    c1 = patches.FancyBboxPatch((0.4, 6.7), 15.2, 2.25, boxstyle="round,pad=0.06,rounding_size=0.18",
                                facecolor=SLATE_BG, edgecolor=NAVY, lw=1.8)
    ax.add_patch(c1)
    ax.text(0.7, 8.65, "CAPA DE PRESENTACIÓN · React 19 + TypeScript + Vite 6 + Tailwind 4 (PWA WCAG 2.1 AA)",
            ha="left", va="center", fontsize=11.5, weight="bold", color=NAVY)
    top_mods = ["Login RBAC", "Dashboard", "Pedidos", "Productos", "Analytics", "Rastreo"]
    for i, m in enumerate(top_mods):
        draw_box(ax, 0.65 + i * 2.48, 7.75, 2.28, 0.62, m, fc="#FFFFFF", ec=COBALT, title_fs=11)
    bot_mods = ["AppContext (caché 5 min)", "services/api.ts + mappers", "pdfGenerator (Blob seguro)", "Service Worker + IndexedDB"]
    for i, m in enumerate(bot_mods):
        draw_box(ax, 0.65 + i * 3.72, 6.9, 3.52, 0.62, m, fc=BLUE_BG, ec=COBALT, title_fs=11)

    draw_arrow(ax, 8.0, 6.68, 8.0, 6.08, color=COBALT, label="HTTPS · JSON · Bearer JWT + Idempotency-Key", lx=8.0, ly=6.38)

    # Capa 2: Aplicación
    c2 = patches.FancyBboxPatch((0.4, 2.7), 15.2, 3.32, boxstyle="round,pad=0.06,rounding_size=0.18",
                                facecolor=SLATE_BG, edgecolor=NAVY, lw=1.8)
    ax.add_patch(c2)
    ax.text(0.7, 5.72, "CAPA DE APLICACIÓN · Node 20 + Express 4 + TypeScript 5 (Clean Architecture API v2.4.0)",
            ha="left", va="center", fontsize=11.5, weight="bold", color=NAVY)
    mws = ["helmet · cors", "rateLimit", "auth JWT", "role RBAC", "validate Zod", "Circuit Breaker"]
    for i, m in enumerate(mws):
        draw_box(ax, 0.65 + i * 2.48, 4.78, 2.28, 0.65, m, fc="#FFFFFF", ec="#1E3A8A", title_fs=11)
    core = ["Routes (/auth /orders\n/products /invoices)", "Controllers\n(Casos de Uso)", "Dominio\n(Entities + Interfaces)", "RepositoryFactory\n(Neon PG | Memory)"]
    for i, m in enumerate(core):
        draw_box(ax, 0.65 + i * 3.72, 3.68, 3.52, 0.85, m, fc=BLUE_BG, ec=COBALT, title_fs=11)
    draw_box(ax, 0.65, 2.88, 14.7, 0.58,
             "Seguridad: bcrypt (10 rondas) · Secretos fail-fast · HMAC-SHA256 timingSafeEqual · Idempotencia RFC 8785",
             fc=ORANGE_BG, ec=ORANGE, title_color=NAVY, title_fs=11)

    draw_arrow(ax, 8.0, 2.68, 8.0, 2.08, color=EMERALD, label="PgBouncer Pool (20 conex.) · SQL Parametrizado ACID", lx=8.0, ly=2.38)

    # Capa 3: Datos
    c3 = patches.FancyBboxPatch((0.4, 0.45), 15.2, 1.58, boxstyle="round,pad=0.06,rounding_size=0.18",
                                facecolor=SLATE_BG, edgecolor=NAVY, lw=1.8)
    ax.add_patch(c3)
    ax.text(0.7, 1.72, "CAPA DE DATOS · Neon Serverless PostgreSQL 16 (3FN / BCNF + PITR WAL)",
            ha="left", va="center", fontsize=11.5, weight="bold", color=EMERALD)
    db_boxes = [
        "12 tablas · 2 vistas · 3FN",
        "Triggers: updated_at + stock atómico",
        "SELECT FOR UPDATE + Índices B-Tree"
    ]
    for i, m in enumerate(db_boxes):
        draw_box(ax, 0.65 + i * 4.98, 0.68, 4.74, 0.72, m, fc=GREEN_BG, ec=EMERALD, title_color=NAVY, title_fs=11)

    save_clean(fig, "docs/03_ARQUITECTURA_Y_DIAGRAMAS/apf3/fig_arquitectura_logica.png")


# ==============================================================================
# 7. fig_estados_pedido.png (Sin superposición con CANCELADO)
# ==============================================================================
def build_fig_estados_pedido():
    fig, ax = plt.subplots(figsize=(15.2, 6.8), facecolor="#FFFFFF")
    ax.set_xlim(0, 15.8)
    ax.set_ylim(0, 7.2)
    ax.axis("off")

    draw_banner(
        ax, 0.4, 6.05, 15.0, 0.85,
        "Máquina de Estados Determinista del Pedido (order_status_enum · v2.4.0)",
        fontsize=15
    )

    # Estados principales en fila superior
    draw_box(ax, 0.4, 3.8, 2.7, 1.35, "RECIBIDO", fc=BLUE_BG, ec=COBALT, title_fs=12.5)
    draw_box(ax, 4.1, 3.8, 2.9, 1.35, "PREPARACION", fc=BLUE_BG, ec=COBALT, title_fs=12.5)
    draw_box(ax, 8.0, 3.8, 2.7, 1.35, "EN_CAMINO", fc=BLUE_BG, ec=COBALT, title_fs=12.5)
    draw_box(ax, 11.7, 3.8, 2.5, 1.35, "ENTREGADO", fc=GREEN_BG, ec=EMERALD, title_color=EMERALD, title_fs=12.5)

    draw_arrow(ax, 3.12, 4.48, 4.08, 4.48, color=COBALT, label="PATCH", lx=3.6, ly=5.02)
    draw_arrow(ax, 7.02, 4.48, 7.98, 4.48, color=COBALT, label="PATCH", lx=7.5, ly=5.02)
    draw_arrow(ax, 10.72, 4.48, 11.68, 4.48, color=COBALT, label="PATCH", lx=11.2, ly=5.02)

    # Estado CANCELADO centrado abajo con espacio libre alrededor
    draw_box(ax, 5.5, 1.55, 4.2, 1.25, "CANCELADO", "POST /api/orders/:id/cancel",
             fc=RED_BG, ec=CRIMSON, title_color=CRIMSON, title_fs=12.5, body_fs=11)

    draw_arrow(ax, 1.75, 3.78, 6.2, 2.82, color=CRIMSON, ls="--", lw=1.9)
    draw_arrow(ax, 5.55, 3.78, 7.1, 2.82, color=CRIMSON, ls="--", lw=1.9)
    draw_arrow(ax, 9.35, 3.78, 8.4, 2.82, color=CRIMSON, ls="--", lw=1.9)

    # Nota inferior dedicada (cero colisión con la caja CANCELADO)
    ax.text(
        7.9, 0.65,
        "Auditoría: cada transición se registra en order_status_history. La cancelación restituye stock automáticamente solo antes de ENTREGADO.",
        ha="center", va="center", fontsize=11, weight="bold", color=NAVY,
        bbox=dict(boxstyle="round,pad=0.32", facecolor=SLATE_BG, edgecolor=BORDER, lw=1.2)
    )

    save_clean(fig, "docs/03_ARQUITECTURA_Y_DIAGRAMAS/apf3/fig_estados_pedido.png")


# ==============================================================================
# 8. fig_drp_backup_restore.png (Sin título cortado ni caja desbordada)
# ==============================================================================
def build_fig_drp_backup_restore():
    fig, ax = plt.subplots(figsize=(15.5, 7.4), facecolor="#FFFFFF")
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 7.8)
    ax.axis("off")

    draw_banner(
        ax, 0.4, 6.55, 15.2, 0.95,
        "Protocolo de Recuperación ante Desastres (DRP · Simulacro REC-01)",
        "RTO Técnico = 3.2 s (RTO Total = 12 s <= 15 min)  |  RPO = 0 s (Neon PITR WAL <= 5 min)",
        fontsize=15
    )

    steps = [
        (0.4, "1. Extracción Atómica", "pg_dump --format=custom\nSnapshot consistente ACID\n4.8 MB comprimido gzip", BLUE_BG, COBALT, NAVY),
        (4.25, "2. Cifrado y Hash", "Cifrado AES-256 en reposo\nVerificación MD5 / SHA-256\nCustodia segura S3 / WAL", ORANGE_BG, ORANGE, ORANGE),
        (8.1, "3. Restauración Limpia", "pg_restore en entorno\nDocker aislado (:5433)\n0 errores de integridad", BLUE_BG, "#1E3A8A", NAVY),
        (11.95, "4. Auditoría ACID", "Conteo 12 tablas BCNF\nSmoke test API en 12 s\nRTO = 3.2 s | RPO = 0 s", GREEN_BG, EMERALD, EMERALD),
    ]
    for idx, (x, tit, bod, fc, ec, tc) in enumerate(steps):
        draw_box(ax, x, 3.1, 3.4, 2.8, tit, bod, fc=fc, ec=ec, title_color=tc, title_fs=12, body_fs=11)
        if idx < len(steps) - 1:
            draw_arrow(ax, x + 3.42, 4.5, x + 3.83, 4.5, color=NAVY, lw=2.2)

    draw_box(
        ax, 0.4, 0.65, 15.2, 1.85,
        "Evidencia Empírica Verificada (Simulacro REC-01 · Release v2.4.0)",
        "0 transacciones perdidas (RPO = 0 s mediante Neon PITR WAL)  |  Restauración SQL en 3.2 s (98.7% más rápido que meta 15 min)\n"
        "Integridad referencial al 100% en las 12 tablas BCNF (users, products, variants, clients, orders, invoices, idempotency)",
        fc=SLATE_BG, ec=NAVY, title_fs=12, body_fs=11
    )

    save_clean(fig, "docs/02_CALIDAD_Y_AUDITORIA/05_operaciones_respaldo_drp/fig_drp_backup_restore.png")


# ==============================================================================
# 9. fig_evolucion_deuda_tecnica.png (Sin cortes, sin superposición, 206 pruebas)
# ==============================================================================
def build_fig_evolucion_deuda():
    fig, ax = plt.subplots(figsize=(15.5, 8.2), facecolor="#FFFFFF")
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 8.6)
    ax.axis("off")

    draw_banner(
        ax, 0.4, 7.45, 15.2, 0.90,
        "Matriz de Saneamiento de Deuda Técnica (100% Brechas Remediadas · v2.4.0)",
        "Evolución auditada desde APF1/APF2 hasta Release v2.4.0 certificado bajo ISO/IEC 25010:2023",
        fontsize=15
    )

    # Caja Izquierda (Estado Inicial)
    draw_box(
        ax, 0.4, 2.0, 6.7, 4.9,
        "ESTADO INICIAL (Deuda Identificada APF1 / APF2)",
        "• DT-01 / DT-02: Riesgo de sobreventa y carrera de stock\n"
        "• DT-03 / DT-04: Tokens sin rotación y webhooks sin firma\n"
        "• DT-05 / DT-06: Duplicidad de pedidos ante reintentos\n"
        "• DT-07 / DT-08: Contraste visual insuficiente (< 4.5:1)\n"
        "• DT-09 / DT-10: Cobertura parcial (35 -> 101 pruebas)",
        fc=RED_BG, ec=CRIMSON, title_color=CRIMSON, title_fs=12, body_fs=11, body_align="left"
    )

    # Flecha central con espacio propio (de x=7.15 a x=8.85, cero solapamiento)
    draw_arrow(ax, 7.18, 4.45, 8.82, 4.45, color=ORANGE, lw=2.8)
    ax.text(
        8.0, 5.15, "Refactorización\nArquitectónica",
        ha="center", va="center", fontsize=11, weight="bold", color=ORANGE,
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#FFFFFF", edgecolor=ORANGE, lw=1.2)
    )

    # Caja Derecha (Estado Actual v2.4.0)
    draw_box(
        ax, 8.9, 2.0, 6.7, 4.9,
        "ESTADO ACTUAL AUDITADO (v2.4.0)",
        "• Bloqueo pesimista SELECT FOR UPDATE + Triggers ACID\n"
        "• Rotación Refresh Tokens + HMAC-SHA256 timingSafeEqual\n"
        "• Idempotencia determinista RFC 8785 + Circuit Breaker\n"
        "• Accesibilidad WCAG 2.1 AA (11 tests axe-core, SUS 88.5)\n"
        "• 206 Pruebas (126 BE + 80 FE) · 0 críticas SAST/Playwright",
        fc=GREEN_BG, ec=EMERALD, title_color=EMERALD, title_fs=12, body_fs=11, body_align="left"
    )

    # Banner inferior sin cortes
    draw_banner(
        ax, 0.4, 0.65, 15.2, 0.85,
        "Gobernanza Técnica: 10 / 10 ítems de deuda cerrados y verificados en CI/CD (Release v2.4.0)",
        fontsize=12.5
    )

    save_clean(fig, "docs/02_CALIDAD_Y_AUDITORIA/03_auditoria_y_cierre_proyecto/fig_evolucion_deuda_tecnica.png")


if __name__ == "__main__":
    print("Reconstruyendo los 9 diagramas legados en 300 DPI con área segura y cifras v2.4.0 / 206 tests...")
    build_fig_despliegue()
    build_fig_estrategia_pruebas()
    build_fig_pruebas_por_suite()
    build_fig_cicd()
    build_03_backend()
    build_fig_arquitectura_logica()
    build_fig_estados_pedido()
    build_fig_drp_backup_restore()
    build_fig_evolucion_deuda()
    print("[EXITO] Los 9 diagramas han sido reconstruidos en alta resolución (300 DPI).")
