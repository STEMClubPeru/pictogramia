"""
Generador de PDF con la cuadrícula de pictogramas usando fpdf2.

Cada pictograma se coloca en una celda con la imagen arriba y la palabra
escrita debajo, respetando el orden del texto original.
"""

import io
import tempfile
from typing import List, Optional, Tuple

from fpdf import FPDF

# Tipo: lista de (palabra, bytes_imagen_o_None)
ItemsPDF = List[Tuple[str, Optional[bytes]]]

# Configuración de la cuadrícula
_COLS = 3            # 3 pictogramas por fila
_MARGEN = 15         # mm
_ALTO_IMAGEN = 45    # mm
_ALTO_TEXTO = 8      # mm
_ESPACIO_FILA = 10   # mm entre filas


def _seguro(texto: str) -> str:
    """
    Convierte cualquier carácter fuera de latin-1 (ej. em-dash "—") en un
    equivalente ASCII, para que la fuente Helvetica integrada de fpdf2 pueda
    imprimirlo sin lanzar UnicodeEncodingException.
    """
    reemplazos = {"—": "-", "–": "-", "…": "...", "“": '"', "”": '"', "‘": "'", "’": "'"}
    for a, b in reemplazos.items():
        texto = texto.replace(a, b)
    return texto.encode("latin-1", errors="replace").decode("latin-1")


def generar_pdf(items: ItemsPDF, titulo: str = "PictogramIA") -> bytes:
    """
    Genera un PDF A4 con la cuadrícula de pictogramas.

    Args:
        items: lista de tuplas (palabra, bytes_imagen). Si bytes_imagen es None,
               la celda muestra solo la palabra sin imagen.
        titulo: título que aparece en la primera página.

    Returns:
        Bytes del PDF listo para descargar.
    """
    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=True, margin=_MARGEN)
    pdf.add_page()

    # Título
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, _seguro(titulo), ln=True, align="C")
    pdf.ln(4)

    # Ancho útil y ancho de celda
    ancho_util = pdf.w - 2 * _MARGEN
    ancho_celda = ancho_util / _COLS

    # Archivos temporales creados para insertar imágenes (fpdf2 acepta rutas).
    archivos_temp = []

    try:
        for idx, (palabra, img_bytes) in enumerate(items):
            col = idx % _COLS

            # Al inicio de cada fila, calcular la posición Y
            if col == 0:
                # Si no cabe la fila completa, saltar de página
                if pdf.get_y() + _ALTO_IMAGEN + _ALTO_TEXTO + _ESPACIO_FILA > pdf.h - _MARGEN:
                    pdf.add_page()
                y_fila = pdf.get_y()

            x_celda = _MARGEN + col * ancho_celda

            # Imagen (si existe)

            if img_bytes:

                tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
                tmp.write(img_bytes)
                tmp.close()

                archivos_temp.append(tmp.name)

                ancho_img = _ALTO_IMAGEN
                x_img = x_celda + (ancho_celda - ancho_img) / 2

                try:
                    pdf.image(
                        tmp.name,
                        x=x_img,
                        y=y_fila,
                        w=ancho_img,
                        h=_ALTO_IMAGEN
                    )
                except Exception:
                    pass

            else:
                # Dibujar un recuadro cuando no existe pictograma

                margen = 3

                x = x_celda + margen
                y = y_fila + margen

                w = ancho_celda - margen * 2
                h = _ALTO_IMAGEN - margen * 2

                pdf.set_draw_color(150)

                pdf.rect(x, y, w, h)

                pdf.set_xy(x, y + h/2 - 4)

                pdf.set_font("Helvetica", "B", 11)

                pdf.multi_cell(
                    w,
                    5,
                    _seguro(palabra.upper()),
                    align="C"
                )

            # Palabra debajo de la imagen
            pdf.set_xy(x_celda, y_fila + _ALTO_IMAGEN)
            pdf.set_font("Helvetica", "B", 12)
            pdf.cell(ancho_celda, _ALTO_TEXTO, _seguro(palabra), align="C")

            # Al terminar la última columna de la fila, avanzar Y
            if col == _COLS - 1:
                pdf.set_xy(_MARGEN, y_fila + _ALTO_IMAGEN + _ALTO_TEXTO + _ESPACIO_FILA)

        # Si la última fila quedó incompleta, avanzar Y igualmente.
        if len(items) % _COLS != 0:
            pdf.set_xy(_MARGEN, pdf.get_y() + _ALTO_IMAGEN + _ALTO_TEXTO + _ESPACIO_FILA)

        # fpdf2: output() devuelve bytearray -> convertimos a bytes
        salida = pdf.output(dest="S")
        return bytes(salida)
    finally:
        # Limpieza de archivos temporales
        import os
        for ruta in archivos_temp:
            try:
                os.remove(ruta)
            except OSError:
                pass
