"""
PictogramIA — Interfaz principal en Streamlit.

Aplicación web que convierte lecturas o instrucciones de clase en secuencias
visuales de pictogramas para docentes de Educación Básica Especial (EBE).

Flujo:
    1. El docente pega un texto.
    2. Presiona "Adaptar".
    3. La app simplifica el texto (IA), extrae palabras clave, busca pictogramas
       en ARASAAC y muestra una cuadrícula.
    4. El docente puede descargar el resultado como PDF.
"""

import io
import streamlit as st

from core.simplificador import simplificar_texto
from core.pictogramas import buscar_pictograma, descargar_imagen_pictograma
from core.generador_pdf import generar_pdf
from utils.limpieza_texto import extraer_palabras_clave


st.set_page_config(
    page_title="PictogramIA",
    page_icon="📖",
    layout="centered",
)

st.title("📖 PictogramIA")
st.markdown(
    "Convierte lecturas o instrucciones de clase en **secuencias de pictogramas** "
    "para estudiantes de Educación Básica Especial (EBE)."
)

texto_original = st.text_area(
    "Pega aquí el texto de la lectura o instrucción:",
    height=200,
    placeholder="Ejemplo: Los niños se sientan en la fila y escuchan con atención a la profesora.",
)

if st.button("✨ Adaptar", type="primary", use_container_width=True):
    if not texto_original.strip():
        st.warning("Por favor, escribe o pega un texto antes de continuar.")
        st.stop()

    #1: simplificación con IA
    with st.spinner("Simplificando el texto con IA..."):
        try:
            texto_simplificado = simplificar_texto(texto_original)
        except Exception as e:
            st.error(f"No se pudo simplificar el texto: {e}")
            st.stop()

    st.subheader("Texto simplificado")
    st.info(texto_simplificado)

    #2: extracción de palabras clave (regex, sin NLP pesado)
    palabras = extraer_palabras_clave(texto_simplificado)
    if not palabras:
        st.warning("No se encontraron palabras clave en el texto simplificado.")
        st.stop()

    #3: búsqueda de pictogramas en ARASAAC
    st.subheader("Secuencia de pictogramas")
    resultados = []
    palabras_vistas = set()

    barra = st.progress(0.0, text="Buscando pictogramas en ARASAAC...")

    palabras_unicas = []

    for palabra in palabras:
        clave = palabra.lower().strip()

        if clave in palabras_vistas:
            continue    

        palabras_vistas.add(clave)
        palabras_unicas.append(palabra)

    for i, palabra in enumerate(palabras_unicas):
        url = buscar_pictograma(palabra)
        resultados.append((palabra, url))
        barra.progress((i + 1) / len(palabras_unicas),
                   text=f"Buscando: {palabra}")

    barra.empty()

    columnas_por_fila = 4
    for fila_inicio in range(0, len(resultados), columnas_por_fila):
        fila = resultados[fila_inicio:fila_inicio + columnas_por_fila]
        cols = st.columns(len(fila))
        for col, (palabra, url) in zip(cols, fila):
            with col:
                if url:
                    st.image(url, use_container_width=True)
                else:
                    st.markdown(
                        f"""
                        <div style="
                            height:120px;
                            display:flex;
                            align-items:center;
                            justify-content:center;
                            border:2px solid #999;
                            border-radius:8px;
                            font-weight:bold;
                            text-align:center;
                            padding:8px;
                            background:#fafafa;
                        ">
                            {palabra.upper()}
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                if url:
                    st.markdown(
                        f"<p style='text-align:center;font-weight:600;margin-top:4px;'>"
                        f"{palabra}</p>",
                        unsafe_allow_html=True,
                    )

    #4: generación de PDF descargable
    with st.spinner("Generando PDF para imprimir..."):
        try:
            items_pdf = []
            for palabra, url in resultados:
                img_bytes = descargar_imagen_pictograma(url) if url else None
                items_pdf.append((palabra, img_bytes))
            pdf_bytes = generar_pdf(items_pdf, titulo="Lector Fácil")
        except Exception as e:
            st.error(f"No se pudo generar el PDF: {e}")
            st.stop()

    st.download_button(
        label="⬇️ Descargar PDF",
        data=pdf_bytes,
        file_name="lector-facil.pdf",
        mime="application/pdf",
        use_container_width=True,
    )

st.markdown("---")
st.caption(
    "Pictogramas: © ARASAAC (https://arasaac.org), Gobierno de Aragón, "
    "licencia CC BY-NC-SA."
)
