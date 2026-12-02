# -*- coding: utf-8 -*-
"""
@file export_subir_utp_class.py
@description Exporta los entregables oficiales y actualizados para UTP+ Class / Canvas
             manteniendo exactamente 1 archivo por entregable segun prioridad (Word > Excel > PPTX):
             1. 01_INFORME_FINAL_LEOFIT_GRUPO01.docx (Informe General Completo con APF1-APF3 + S14-S18)
             2. 02_INFORME_CONTINUACION_S14_S15_LEOFIT_GRUPO01.docx (Plantilla Editable Estudiantes APF1+APF2+APF3+U4)
             3. 03_INFORME_FINAL_SEMANA16_CIERRE_UNIDAD4_LEOFIT_GRUPO01.docx (Plantilla Acumulativa S16 y Cierre U4)
             4. 04_PLAN_AUDITORIA_CALIDAD_Y_TRAZABILIDAD_LEOFIT_GRUPO01.xlsx (Dashboard Auditoria y Trazabilidad)
             5. 05_PRESENTACION_OFICIAL_SUSTENTACION_LEOFIT_GRUPO01.pptx (Presentacion Visual-First 24 Slides)
@project LeoFit Pedidos Sistema (UTP - Curso Integrador II)
@author Grupo 01 - UTP
"""

import os
import shutil

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DOCS_DIR = os.path.join(BASE_DIR, "docs", "01_ENTREGA_FINAL_PROYECTO_SEMANA_18")
DEST_DIR = os.path.join(BASE_DIR, "_SUBIR_A_UTP_CLASS")

# Limpiar carpeta destino
if os.path.exists(DEST_DIR):
    shutil.rmtree(DEST_DIR)
os.makedirs(DEST_DIR, exist_ok=True)

print("======================================================================")
print("EXPORTACION OFICIAL PARA UTP+ CLASS / CANVAS (RELEASE v2.4.0)")
print("======================================================================")
print(f"Carpeta Destino (Ignorada en Git): {DEST_DIR}\n")

exports = [
    ("01_INFORME_FINAL_LEOFIT.docx", "01_INFORME_FINAL_LEOFIT_GRUPO01.docx", "WORD GENERAL COMPLETO"),
    ("02_INFORME_CONTINUACION_S14_S15_LEOFIT.docx", "02_INFORME_CONTINUACION_S14_S15_LEOFIT_GRUPO01.docx", "WORD PLANTILLA S14-S15"),
    ("02_INFORME_CONTINUACION_S14_S16_LEOFIT.docx", "03_INFORME_FINAL_SEMANA16_CIERRE_UNIDAD4_LEOFIT_GRUPO01.docx", "WORD PLANTILLA S16 CIERRE U4"),
    ("04_PLAN_AUDITORIA_CALIDAD_Y_TRAZABILIDAD_LEOFIT.xlsx", "04_PLAN_AUDITORIA_CALIDAD_Y_TRAZABILIDAD_LEOFIT_GRUPO01.xlsx", "EXCEL AUDITORIA Y TRAZABILIDAD"),
    ("03_PRESENTACION_OFICIAL_SUSTENTACION_LEOFIT.pptx", "05_PRESENTACION_OFICIAL_SUSTENTACION_LEOFIT_GRUPO01.pptx", "PPTX VISUAL-FIRST 24 SLIDES"),
]

for idx, (src_name, dst_name, label) in enumerate(exports, 1):
    src_path = os.path.join(DOCS_DIR, src_name)
    dst_path = os.path.join(DEST_DIR, dst_name)
    if os.path.exists(src_path):
        shutil.copy2(src_path, dst_path)
        sz = os.path.getsize(dst_path) / 1024.0
        print(f"[{idx}/5] [{label:30}] {dst_name} ({sz:.1f} KB)")
    else:
        print(f"[ERROR] No se encontro: {src_path}")

txt_path = os.path.join(DEST_DIR, "00_LEEME_PRIORIDAD_DE_SUBIDA_UTP_CLASS.txt")
with open(txt_path, "w", encoding="utf-8") as f:
    f.write("""================================================================================
GUIA OFICIAL DE SUBIDA A UTP+ CLASS (CANVAS) - CIERRE DE CICLO (SEMANA 18)
Curso Integrador II: Software (100000S12F) - Seccion 35374 (Turno Noche)
Docente Evaluador: Ing. Enrique Lee Huamani Uriarte
Equipo de Ingenieria: Grupo 01 - LeoFit Solutions | Release v2.4.0
================================================================================

Esta carpeta contiene UNICAMENTE los 5 archivos oficiales actualizados listos
para subir a la plataforma UTP+ Class / Canvas (sin duplicados de PDF):

--------------------------------------------------------------------------------
1. CATALOGO DE ENTREGABLES COMPLETOS Y ACTUALIZADOS:
--------------------------------------------------------------------------------
[01] 01_INFORME_FINAL_LEOFIT_GRUPO01.docx  (Word - APA 7ma Edicion)
     * INFORME GENERAL COMPLETO DEL PROYECTO (Memoria tecnica de 19 capitulos).
     * Integra TODO: APF1 + APF2 + APF3 + Evaluacion ISO 25010 (S10-11) +
       toda la informacion de ambas plantillas de Unidad 4:
       - Semana 14: Rendimiento Grafana k6 (p95=480 ms < 700 ms, 45.6 TPS) y
         Flexibilidad (Adaptabilidad Twelve-Factor y Escalabilidad).
       - Semana 15: Mantenibilidad (Clean Arch, McCabe 1-3, 206 tests, ISO 29119).
       - Semana 16: Confiabilidad (SLI 99.93%), Tolerancia a Fallos (Circuit
         Breaker 420 ms, PWA offline), DRP (RTO 3.2 s, RPO 0 s PITR WAL),
         Incidentes INC-01 / INC-02 y Cierre OBS-01..03 (Release v2.4.0).
       - Incluye los 10 graficos cientificos de 300 DPI (37 figuras en total).

[02] 02_INFORME_CONTINUACION_S14_S15_LEOFIT_GRUPO01.docx  (Word - APA 7)
     * PLANTILLA EDITABLE PARA ESTUDIANTES: APF1 + APF2 + APF3 + Unidad 4
       (Continuacion Semanas 14 y 15) completa, actualizada a v2.4.0 y con los
       6 graficos cientificos a 300 DPI.

[03] 03_INFORME_FINAL_SEMANA16_CIERRE_UNIDAD4_LEOFIT_GRUPO01.docx (Word - APA 7)
     * PLANTILLA ACUMULATIVA: Semana 16 y cierre de Unidad 4 completa, limpia
       (sin cajas de instrucciones del docente ni placeholders), con graficos
       cientificos a 300 DPI, SLI 99.93%, FAL-01/FAL-02, REC-01, INC-01/02 y
       checklist final de entrega verificado.

[04] 04_PLAN_AUDITORIA_CALIDAD_Y_TRAZABILIDAD_LEOFIT_GRUPO01.xlsx  (Excel)
     * Libro maestro de auditoria con 7 pestanas actualizado a 206 pruebas
       automatizadas (126 Jest + 80 Vitest/axe-core), Release v2.4.0 y resultados S16.

[05] 05_PRESENTACION_OFICIAL_SUSTENTACION_LEOFIT_GRUPO01.pptx  (PowerPoint)
     * Presentacion ejecutiva Visual-First de 24 diapositivas widescreen 16:9
       (21 laminas con diagramas/graficos 300 DPI y capturas reales en vivo),
       notas de orador 24/24, flujos E2E de las 6 secciones y Release v2.4.0.

--------------------------------------------------------------------------------
2. PRIORIDAD DE SUBIDA SEGUN CASILLAS HABILITADAS EN UTP+ CLASS:
--------------------------------------------------------------------------------
Prioridad institucional: Word > PDF > Excel > PowerPoint

- Si solo permite 1 Word + 1 Excel:
  Subir [01] (que ya contiene toda la informacion de [02] y [03]) + [04].
- Si permite subir los 3 Word + Excel:
  Subir [01] + [02] + [03] + [04].
- Si permite adjuntar todos los archivos:
  Subir los 5 entregables ([01] al [05]).

Nota: Las versiones PDF de todos estos documentos se conservan actualizadas en
docs/01_ENTREGA_FINAL_PROYECTO_SEMANA_18/versiones_pdf/ para consulta del equipo y docente.
================================================================================
""")
print("\n[OK] Exportacion finalizada correctamente.")
