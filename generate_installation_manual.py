#!/usr/bin/env python3
"""
Generador de Manual de Instalación Ilustrado (Estilo Caricatura / Cómic)
para Juego de 3 Repisas Flotantes Minimalistas.
Salida: /Users/dlp/Desktop/MANUAL_DE_INSTALACION_REPISAS_FLOTANTES.pdf
Versión 2.0: Texto con auto-wrapping milimétrico, cero desbordes.
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.pdfgen import canvas

PDF_PATH = "/Users/dlp/Desktop/MANUAL_DE_INSTALACION_REPISAS_FLOTANTES.pdf"
ILLUS_DIR = "/Users/dlp/Developer/mercado-libre-research/illustrations"

IMG_PASO_1 = os.path.join(ILLUS_DIR, "paso1_medir_marcar.jpg")
IMG_PASO_2 = os.path.join(ILLUS_DIR, "paso2_taladrar_taquetes.jpg")
IMG_PASO_3 = os.path.join(ILLUS_DIR, "paso3_pernos_ocultos.jpg")
IMG_PASO_4 = os.path.join(ILLUS_DIR, "paso4_montar_repisa.jpg")

PAGE_W, PAGE_H = letter  # 612 x 792 pt

# Paleta amigable / D2C moderna
C_PRIMARY = colors.HexColor("#0284C7")       # Azul vibrante
C_PRIMARY_DARK = colors.HexColor("#0369A1")
C_ACCENT_ORANGE = colors.HexColor("#F59E0B") # Amarillo cálido
C_TEXT_MAIN = colors.HexColor("#0F172A")
C_TEXT_MUTED = colors.HexColor("#475569")
C_BG_CARD = colors.HexColor("#F8FAFC")
C_BORDER = colors.HexColor("#E2E8F0")
C_ALERT_RED = colors.HexColor("#DC2626")


def draw_wrapped_text(c, text, x, y, max_w, line_h=10, font_name="Helvetica", font_size=7.2, color=C_TEXT_MAIN, prefix=""):
    """Dibuja texto con ajuste automático de línea y medición precisa."""
    c.setFont(font_name, font_size)
    c.setFillColor(color)
    
    words = text.split()
    current_line = []
    curr_y = y
    first_line = True
    
    for word in words:
        test_line = " ".join(current_line + [word])
        line_to_measure = (prefix + test_line) if first_line else ("  " + test_line)
        if c.stringWidth(line_to_measure, font_name, font_size) <= max_w:
            current_line.append(word)
        else:
            if current_line:
                out_str = (prefix + " ".join(current_line)) if first_line else ("   " + " ".join(current_line))
                c.drawString(x, curr_y, out_str)
                curr_y -= line_h
                first_line = False
            current_line = [word]
            
    if current_line:
        out_str = (prefix + " ".join(current_line)) if first_line else ("   " + " ".join(current_line))
        c.drawString(x, curr_y, out_str)
        curr_y -= line_h
        
    return curr_y


def draw_header(c, page_num):
    """Encabezado superior del manual."""
    c.setFillColor(C_PRIMARY)
    c.rect(0, PAGE_H - 10, PAGE_W, 10, fill=1, stroke=0)

    c.setFillColor(C_PRIMARY_DARK)
    c.setFont("Helvetica-Bold", 15)
    c.drawString(36, PAGE_H - 33, "GUÍA RÁPIDA DE INSTALACIÓN")

    c.setFillColor(C_TEXT_MUTED)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(36, PAGE_H - 45, "JUEGO DE 3 REPISAS FLOTANTES MINIMALISTAS • MONTAJE EN MURO")

    # Badge a la derecha
    badge_w = 175
    badge_h = 23
    badge_x = PAGE_W - 36 - badge_w
    badge_y = PAGE_H - 47
    c.setFillColor(colors.HexColor("#FEF3C7"))
    c.setStrokeColor(C_ACCENT_ORANGE)
    c.setLineWidth(1)
    c.roundRect(badge_x, badge_y, badge_w, badge_h, 6, fill=1, stroke=1)

    c.setFillColor(colors.HexColor("#B45309"))
    c.setFont("Helvetica-Bold", 7.2)
    c.drawCentredString(badge_x + badge_w / 2, badge_y + 7.5, "★ SISTEMA 100% INVISIBLE Y FÁCIL ★")

    # Línea divisoria
    c.setStrokeColor(C_BORDER)
    c.setLineWidth(0.8)
    c.line(36, PAGE_H - 55, PAGE_W - 36, PAGE_H - 55)


def draw_footer(c, page_num):
    """Pie de página."""
    c.setStrokeColor(C_BORDER)
    c.setLineWidth(0.8)
    c.line(36, 30, PAGE_W - 36, 30)

    c.setFillColor(C_TEXT_MUTED)
    c.setFont("Helvetica", 7.2)
    c.drawString(36, 18, "Manual Oficial de Ensamble • Atención a Clientes vía Mercado Libre • Garantía de Satisfacción")
    c.drawRightString(PAGE_W - 36, 18, f"Página {page_num} de 2")


def page_1(c):
    """Página 1: Preparación, Contenido, Herramientas y Pasos 1 y 2."""
    draw_header(c, 1)

    # ---------------------------------------------------------
    # BLOQUE SUPERIOR: Contenido y Herramientas (2 Columnas)
    # ---------------------------------------------------------
    box_y = PAGE_H - 142
    box_h = 80
    col_w = (PAGE_W - 72 - 12) / 2  # ~264 pt

    # Columna Izquierda: ¿Qué incluye tu paquete?
    c.setFillColor(C_BG_CARD)
    c.setStrokeColor(C_BORDER)
    c.setLineWidth(0.8)
    c.roundRect(36, box_y, col_w, box_h, 7, fill=1, stroke=1)

    c.setFillColor(C_PRIMARY)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(46, box_y + box_h - 15, "📦 ¿QUÉ INCLUYE TU PAQUETE?")

    items_pack = [
        "• 3 Repisas de Melamina (30 cm, 40 cm y 50 cm)",
        "• 6 Pernos Invisibles de Acero (10 mm x 100 mm)",
        "• 6 Taquetes de Expansión de Nylon (12 mm x 60 mm)",
        "• 1 Instructivo con guía de distancias entre orificios",
    ]
    iy = box_y + box_h - 28
    for item in items_pack:
        c.setFillColor(C_TEXT_MAIN)
        c.setFont("Helvetica", 7.2)
        c.drawString(46, iy, item)
        iy -= 12

    # Columna Derecha: Herramientas Necesarias
    c.setFillColor(C_BG_CARD)
    c.setStrokeColor(C_BORDER)
    c.roundRect(36 + col_w + 12, box_y, col_w, box_h, 7, fill=1, stroke=1)

    c.setFillColor(colors.HexColor("#B45309"))
    c.setFont("Helvetica-Bold", 8)
    c.drawString(36 + col_w + 22, box_y + box_h - 15, "🛠️ HERRAMIENTAS QUE NECESITAS EN CASA")

    tools = [
        "• Taladro con broca para concreto de Ø 12 mm (1/2\")",
        "• Nivel de gota / burbuja (o app de nivel en celular)",
        "• Cinta métrica y lápiz para marcar",
        "• Martillo ligero (para asentar los taquetes)",
    ]
    ty = box_y + box_h - 28
    for t in tools:
        c.setFillColor(C_TEXT_MAIN)
        c.setFont("Helvetica", 7.2)
        c.drawString(36 + col_w + 22, ty, t)
        ty -= 12

    # ---------------------------------------------------------
    # TABLA DE MEDIDAS ENTRE BARRENOS
    # ---------------------------------------------------------
    tbl_y = box_y - 42
    tbl_h = 34
    tbl_w = PAGE_W - 72

    c.setFillColor(colors.HexColor("#EFF6FF"))
    c.setStrokeColor(colors.HexColor("#BFDBFE"))
    c.setLineWidth(0.8)
    c.roundRect(36, tbl_y, tbl_w, tbl_h, 6, fill=1, stroke=1)

    c.setFillColor(C_PRIMARY_DARK)
    c.setFont("Helvetica-Bold", 7.5)
    c.drawString(46, tbl_y + tbl_h - 12, "📐 DISTANCIA ENTRE PUNTOS DE PERFORACIÓN (MEDICIÓN OBLIGATORIA):")

    c.setFont("Helvetica-Bold", 7.2)
    c.setFillColor(C_TEXT_MAIN)
    c.drawString(46, tbl_y + 8, "• Repisa Chica (30 cm): ")
    c.setFont("Helvetica", 7.2)
    c.drawString(142, tbl_y + 8, "20 cm entre centros")

    c.setFont("Helvetica-Bold", 7.2)
    c.drawString(225, tbl_y + 8, "• Repisa Mediana (40 cm): ")
    c.setFont("Helvetica", 7.2)
    c.drawString(335, tbl_y + 8, "28 cm entre centros")

    c.setFont("Helvetica-Bold", 7.2)
    c.drawString(418, tbl_y + 8, "• Repisa Grande (50 cm): ")
    c.setFont("Helvetica", 7.2)
    c.drawString(522, tbl_y + 8, "35 cm entre centros")

    # ---------------------------------------------------------
    # PASO 1: MEDIR Y MARCAR CON NIVEL (Con Caricatura 1)
    # ---------------------------------------------------------
    step1_y = tbl_y - 265
    step1_h = 255

    c.setFillColor(colors.white)
    c.setStrokeColor(C_BORDER)
    c.setLineWidth(0.8)
    c.roundRect(36, step1_y, tbl_w, step1_h, 8, fill=1, stroke=1)

    # Cabecera Paso 1
    c.setFillColor(C_PRIMARY)
    c.roundRect(36, step1_y + step1_h - 22, tbl_w, 22, 6, fill=1, stroke=0)
    c.rect(36, step1_y + step1_h - 22, tbl_w, 8, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(46, step1_y + step1_h - 15, "PASO 1: TRAZAR LA LÍNEA GUÍA Y MARCAR CON NIVEL")

    # Imagen Caricatura 1 (Izquierda)
    img_w = 235
    img_h = 176
    img1_x = 46
    img1_y = step1_y + 24

    if os.path.exists(IMG_PASO_1):
        c.drawImage(IMG_PASO_1, img1_x, img1_y, width=img_w, height=img_h, preserveAspectRatio=True)

    # Texto Paso 1 (Derecha)
    t1_x = img1_x + img_w + 14
    t1_w = tbl_w - img_w - 30
    curr_t1_y = step1_y + step1_h - 38

    c.setFillColor(C_TEXT_MAIN)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(t1_x, curr_t1_y, "¿Cómo lograr que quede 100% derecha?")
    curr_t1_y -= 14

    p1_lines = [
        ("1. ", "Elige la altura en tu muro y apoya el nivel de burbuja completamente horizontal."),
        ("2. ", "Con el lápiz, traza una línea recta cuidando que la gota de aire quede exactamente entre las dos marcas centrales."),
        ("3. ", "Con la cinta métrica, marca con una cruz (X) los 2 puntos según la repisa a montar:"),
        ("   • ", "Chica (30 cm): Marcas a 20 cm de separación."),
        ("   • ", "Mediana (40 cm): Marcas a 28 cm de separación."),
        ("   • ", "Grande (50 cm): Marcas a 35 cm de separación."),
        ("★ ", "Consejo Pro: Presenta la repisa contra la pared alineando sus orificios traseros con tus marcas antes de taladrar para asegurar el calce."),
    ]

    for pfx, txt in p1_lines:
        is_tip = pfx == "★ "
        f_name = "Helvetica-Bold" if is_tip else "Helvetica"
        f_col = colors.HexColor("#B45309") if is_tip else C_TEXT_MAIN
        curr_t1_y = draw_wrapped_text(c, txt, t1_x, curr_t1_y, t1_w, line_h=9.5, font_name=f_name, font_size=6.8, color=f_col, prefix=pfx)
        curr_t1_y -= 1.5

    # ---------------------------------------------------------
    # PASO 2: PERFORAR EL MURO E INSERTAR TAQUETES (Caricatura 2)
    # ---------------------------------------------------------
    step2_y = step1_y - 250
    step2_h = 240

    c.setFillColor(colors.white)
    c.setStrokeColor(C_BORDER)
    c.setLineWidth(0.8)
    c.roundRect(36, step2_y, tbl_w, step2_h, 8, fill=1, stroke=1)

    c.setFillColor(colors.HexColor("#0D9488"))  # Verde azulado
    c.roundRect(36, step2_y + step2_h - 22, tbl_w, 22, 6, fill=1, stroke=0)
    c.rect(36, step2_y + step2_h - 22, tbl_w, 8, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(46, step2_y + step2_h - 15, "PASO 2: PERFORAR EL MURO E INSERTAR LOS TAQUETES")

    img2_x = 46
    img2_y = step2_y + 18

    if os.path.exists(IMG_PASO_2):
        c.drawImage(IMG_PASO_2, img2_x, img2_y, width=img_w, height=img_h, preserveAspectRatio=True)

    t2_x = img2_x + img_w + 14
    t2_w = tbl_w - img_w - 30
    curr_t2_y = step2_y + step2_h - 38

    c.setFillColor(C_TEXT_MAIN)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(t2_x, curr_t2_y, "Perforación limpia y colocación segura:")
    curr_t2_y -= 14

    p2_lines = [
        ("1. ", "Monta la broca de 12 mm (1/2\") en tu taladro en modo rotomartillo/percutor."),
        ("2. ", "¡CRÍTICO! Sujeta el taladro completamente recto, perpendicular al muro (a 90° exactos). Si perforas chueco, la repisa quedará con juego o inclinada."),
        ("3. ", "Taladra en cada cruz hasta una profundidad de 65 a 70 mm (puedes poner cinta masking tape en la broca como tope guía)."),
        ("4. ", "Retira el polvo interior del orificio soplando o aspirando."),
        ("5. ", "Introduce el taquete azul de nylon y asientalo con golpecitos suaves de martillo hasta que quede perfectamente AL RAS del muro (sin sobresalir)."),
    ]

    for pfx, txt in p2_lines:
        is_crit = "¡CRÍTICO!" in txt
        f_name = "Helvetica-Bold" if is_crit else "Helvetica"
        f_col = C_ALERT_RED if is_crit else C_TEXT_MAIN
        curr_t2_y = draw_wrapped_text(c, txt, t2_x, curr_t2_y, t2_w, line_h=9.5, font_name=f_name, font_size=6.8, color=f_col, prefix=pfx)
        curr_t2_y -= 1.5

    draw_footer(c, 1)


def page_2(c):
    """Página 2: Pasos 3 (Pernos), 4 (Montaje y Disfrute), Tips Pro y Garantía."""
    draw_header(c, 2)

    tbl_w = PAGE_W - 72
    img_w = 235
    img_h = 176

    # ---------------------------------------------------------
    # PASO 3: ENROSCAR Y AJUSTAR PERNOS OCULTOS (Caricatura 3)
    # ---------------------------------------------------------
    step3_y = PAGE_H - 310
    step3_h = 245

    c.setFillColor(colors.white)
    c.setStrokeColor(C_BORDER)
    c.setLineWidth(0.8)
    c.roundRect(36, step3_y, tbl_w, step3_h, 8, fill=1, stroke=1)

    c.setFillColor(colors.HexColor("#4F46E5"))  # Indigo
    c.roundRect(36, step3_y + step3_h - 22, tbl_w, 22, 6, fill=1, stroke=0)
    c.rect(36, step3_y + step3_h - 22, tbl_w, 8, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(46, step3_y + step3_h - 15, "PASO 3: ENROSCAR Y AJUSTAR LOS PERNOS DE ACERO INVISIBLES")

    img3_x = 46
    img3_y = step3_y + 22

    if os.path.exists(IMG_PASO_3):
        c.drawImage(IMG_PASO_3, img3_x, img3_y, width=img_w, height=img_h, preserveAspectRatio=True)

    t3_x = img3_x + img_w + 14
    t3_w = tbl_w - img_w - 30
    curr_t3_y = step3_y + step3_h - 38

    c.setFillColor(C_TEXT_MAIN)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(t3_x, curr_t3_y, "Fijación firme del soporte invisible:")
    curr_t3_y -= 14

    p3_lines = [
        ("1. ", "Toma el perno de acero e introduce el extremo roscado dentro del taquete azul empotrado en el muro."),
        ("2. ", "Gira el perno en sentido horario (a la derecha). Puedes iniciar a mano y terminar de apretarlo con unas pinzas de presión o perico."),
        ("3. ", "Aprieta con firmeza hasta que la base de la rosca haga tope completo contra el borde del taquete."),
        ("4. ", "¡REGLA DE ORO! El vástago liso de 100 mm debe sobresalir completamente perpendicular al muro (a 90° exactos)."),
        ("5. ", "Verifica con el nivel que ambos pernos de la misma repisa estén alineados a la misma altura antes de deslizar la madera."),
    ]

    for pfx, txt in p3_lines:
        is_oro = "REGLA DE ORO" in txt
        f_name = "Helvetica-Bold" if is_oro else "Helvetica"
        f_col = colors.HexColor("#B45309") if is_oro else C_TEXT_MAIN
        curr_t3_y = draw_wrapped_text(c, txt, t3_x, curr_t3_y, t3_w, line_h=9.5, font_name=f_name, font_size=6.8, color=f_col, prefix=pfx)
        curr_t3_y -= 1.5

    # ---------------------------------------------------------
    # PASO 4: MONTAR LA REPISA Y DECORAR (Caricatura 4)
    # ---------------------------------------------------------
    step4_y = step3_y - 255
    step4_h = 245

    c.setFillColor(colors.white)
    c.setStrokeColor(C_BORDER)
    c.setLineWidth(0.8)
    c.roundRect(36, step4_y, tbl_w, step4_h, 8, fill=1, stroke=1)

    c.setFillColor(colors.HexColor("#059669"))  # Verde éxito
    c.roundRect(36, step4_y + step4_h - 22, tbl_w, 22, 6, fill=1, stroke=0)
    c.rect(36, step4_y + step4_h - 22, tbl_w, 8, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(46, step4_y + step4_h - 15, "PASO 4: DESLIZAR LA REPISA Y ¡A DISFRUTAR!")

    img4_x = 46
    img4_y = step4_y + 22

    if os.path.exists(IMG_PASO_4):
        c.drawImage(IMG_PASO_4, img4_x, img4_y, width=img_w, height=img_h, preserveAspectRatio=True)

    t4_x = img4_x + img_w + 14
    t4_w = tbl_w - img_w - 30
    curr_t4_y = step4_y + step4_h - 38

    c.setFillColor(C_TEXT_MAIN)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(t4_x, curr_t4_y, "El toque final de tu hogar:")
    curr_t4_y -= 14

    p4_lines = [
        ("1. ", "Toma la repisa correspondiente con ambas manos cuidando las caras frontales."),
        ("2. ", "Haz coincidir los orificios del canto trasero con los pernos de acero que sobresalen del muro."),
        ("3. ", "Desliza la repisa empujando de forma pareja y constante hacia la pared hasta que haga contacto completo y quede flotando."),
        ("4. ", "¡Ajuste firme! El interior está diseñado con tolerancia milimétrica para que ajuste por fricción sin vibraciones."),
        ("5. ", "¡Listo! Ya puedes colocar libros, plantas, marcos y artículos de decoración."),
        ("6. ", "Repite los pasos anteriores con las otras 2 repisas a la distancia y composición que prefieras."),
    ]

    for pfx, txt in p4_lines:
        curr_t4_y = draw_wrapped_text(c, txt, t4_x, curr_t4_y, t4_w, line_h=9.5, font_name="Helvetica", font_size=6.8, color=C_TEXT_MAIN, prefix=pfx)
        curr_t4_y -= 1.5

    # ---------------------------------------------------------
    # SECCIÓN INFERIOR: TIPS PRO Y SOPORTE (2 Columnas)
    # ---------------------------------------------------------
    bot_y = step4_y - 138
    bot_h = 126
    col_bot_w = (tbl_w - 12) / 2

    # Caja Izquierda: Consejos de Peso y Seguridad
    c.setFillColor(colors.HexColor("#F8FAFC"))
    c.setStrokeColor(C_BORDER)
    c.setLineWidth(0.8)
    c.roundRect(36, bot_y, col_bot_w, bot_h, 7, fill=1, stroke=1)

    c.setFillColor(C_PRIMARY_DARK)
    c.setFont("Helvetica-Bold", 7.8)
    c.drawString(46, bot_y + bot_h - 14, "💡 CONSEJOS DE SEGURIDAD Y PESO MÁXIMO:")

    tips = [
        ("• ", "Capacidad Máxima: Soporta hasta 15 kg distribuidos uniformemente por repisa en muro sólido (concreto o ladrillo)."),
        ("• ", "¿Muros de Tablaroca (Yeso)?: No usar los taquetes estándar de nylon. Adquiere taquetes tipo mariposa/aleta especiales para yeso o ancla al poste metálico."),
        ("• ", "Limpieza: Limpia con un paño de microfibra ligeramente húmedo con agua tibia. No usar solventes ni cloro."),
    ]
    curr_tip_y = bot_y + bot_h - 28
    for pfx, tip_txt in tips:
        curr_tip_y = draw_wrapped_text(c, tip_txt, 46, curr_tip_y, col_bot_w - 20, line_h=9.0, font_name="Helvetica", font_size=6.6, color=C_TEXT_MAIN, prefix=pfx)
        curr_tip_y -= 2

    # Caja Derecha: Garantía y Soporte Post-Venta
    c.setFillColor(colors.HexColor("#ECFDF5"))
    c.setStrokeColor(colors.HexColor("#A7F3D0"))
    c.roundRect(36 + col_bot_w + 12, bot_y, col_bot_w, bot_h, 7, fill=1, stroke=1)

    c.setFillColor(colors.HexColor("#047857"))
    c.setFont("Helvetica-Bold", 7.8)
    c.drawString(36 + col_bot_w + 22, bot_y + bot_h - 14, "🛡️ GARANTÍA Y ATENCIÓN PERSONALIZADA:")

    c.setFillColor(C_TEXT_MAIN)
    curr_sup_y = bot_y + bot_h - 28
    sup_texts = [
        "¿Te faltó algún perno o tienes dudas durante el montaje?",
        "¡No te preocupes! Estamos para respaldarte de inmediato.",
        "Escríbenos directamente desde el chat de tu compra en Mercado Libre y nuestro equipo te resolverá en menos de 24 horas con reposición sin costo si fuera necesario.",
    ]
    for st in sup_texts:
        curr_sup_y = draw_wrapped_text(c, st, 36 + col_bot_w + 22, curr_sup_y, col_bot_w - 30, line_h=9.0, font_name="Helvetica", font_size=6.6, color=C_TEXT_MAIN)
        curr_sup_y -= 1.5

    c.setFillColor(colors.HexColor("#065F46"))
    c.setFont("Helvetica-Bold", 7.5)
    c.drawCentredString(36 + col_bot_w + 12 + col_bot_w / 2, bot_y + 12, "★ ¡GRACIAS POR APOYAR LA MANUFACTURA MEXICANA! ★")

    draw_footer(c, 2)


def build_pdf():
    os.makedirs(os.path.dirname(PDF_PATH), exist_ok=True)
    c = canvas.Canvas(PDF_PATH, pagesize=(PAGE_W, PAGE_H))

    page_1(c)
    c.showPage()

    page_2(c)
    c.showPage()

    c.save()
    print(f"Manual de instalación generado exitosamente en: {PDF_PATH}")


if __name__ == "__main__":
    build_pdf()
