"""
Limpieza y extracción de palabras clave con expresiones regulares.

Se evita usar librerías de NLP pesadas (spaCy, NLTK): un stopwords manual
y unos pocos regex bastan para el flujo del prototipo.
"""

import re
import unicodedata
from typing import List

# Stopwords en español: artículos, preposiciones, conjunciones y auxiliares muy frecuentes
# que NO aportan un pictograma visual útil.
_STOPWORDS = {
    "a", "al", "algo", "algun", "alguna", "algunas", "alguno", "algunos",
    "ante", "aqui", "asi", "aun", "aunque", "bajo", "bien", "cada", "casi",
    "como", "con", "contra", "cual", "cuales", "cuando", "de", "del", "desde",
    "donde", "dos", "e", "el", "ella", "ellas", "ellos", "en", "entre", "era",
    "eramos", "eran", "eras", "eres", "es", "esa", "esas", "ese", "eso", "esos",
    "esta", "estaba", "estaban", "estamos", "estan", "estar", "estas", "este",
    "esto", "estos", "estoy", "fue", "fueron", "fui", "ha", "habia", "habian",
    "han", "hasta", "hay", "haya", "he", "hemos", "hicieron", "hizo", "la",
    "las", "le", "les", "lo", "los", "mas", "me", "mi", "mia", "mias", "mio",
    "mios", "mis", "mucha", "muchas", "mucho", "muchos", "muy", "nada", "ni",
    "no", "nos", "nosotras", "nosotros", "nuestra", "nuestras", "nuestro",
    "nuestros", "o", "os", "otra", "otras", "otro", "otros", "para", "pero",
    "poco", "pocos", "por", "porque", "que", "quien", "quienes", "se", "sea",
    "sean", "segun", "ser", "si", "sido", "siendo", "sin", "sino", "sobre",
    "sois", "solo", "somos", "son", "soy", "su", "sus", "suya", "suyas",
    "suyo", "suyos", "tambien", "tan", "tanto", "te", "tener", "tenia",
    "tenian", "ti", "tiene", "tienen", "tienes", "todo", "todos", "tu",
    "tus", "un", "una", "unas", "uno", "unos", "vosotras", "vosotros", "y",
    "ya", "yo",
}


def _sin_acentos(palabra: str) -> str:
    """Devuelve la palabra sin acentos, para comparar con las stopwords."""
    nfkd = unicodedata.normalize("NFKD", palabra)
    return "".join(c for c in nfkd if not unicodedata.combining(c))


def extraer_palabras_clave(texto: str) -> List[str]:
    """
    Extrae la lista ordenada de palabras clave de un texto simplificado.

    Estrategia:
        1. Pasa a minúsculas.
        2. Extrae solo palabras alfabéticas (regex, permite letras con tilde y ñ).
        3. Descarta stopwords y palabras de 1-2 letras.
        4. Conserva el ORDEN de aparición (respeta la secuencia del texto).
        5. Elimina duplicados consecutivos ("agua agua" -> "agua").

    Args:
        texto: texto simplificado devuelto por la IA.

    Returns:
        Lista de palabras clave en orden.
    """
    if not texto:
        return []

    # Regex: palabras con letras del español (incluye tildes y ñ).
    tokens = re.findall(r"[a-záéíóúüñ]+", texto.lower())

    palabras = []
    ultima = None
    for token in tokens:
        # Filtro por longitud
        if len(token) < 3:
            continue
        # Filtro por stopword (comparación sin acentos para robustez)
        if _sin_acentos(token) in _STOPWORDS:
            continue
        # Evitar duplicados consecutivos exactos
        if token == ultima:
            continue
        palabras.append(token)
        ultima = token

    return palabras
