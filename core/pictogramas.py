"""
Cliente para la API pública de ARASAAC.

Documentación: https://api.arasaac.org/api/docs
No requiere API key. Devuelve pictogramas en español para una palabra dada.
"""

from functools import lru_cache
from typing import Optional
import urllib.parse

import requests

# Endpoint público de búsqueda de pictogramas en español.
_ENDPOINT_BUSQUEDA = "https://api.arasaac.org/api/pictograms/es/search/{palabra}"

# Plantilla de URL de imagen estática (tamaño 500 px).
_URL_IMAGEN = "https://static.arasaac.org/pictograms/{pid}/{pid}_500.png"

# Tiempo máximo de espera por petición (segundos).
_TIMEOUT = 10


@lru_cache(maxsize=512)
def buscar_pictograma(palabra: str) -> Optional[str]:
    """
    Busca un pictograma en ARASAAC para la palabra dada.

    Args:
        palabra: palabra en español a buscar (ej. "comer", "libro").

    Returns:
        URL pública de la imagen PNG del primer pictograma encontrado,
        o None si no hay resultado o si ocurre un error.
    """
    if not palabra or not palabra.strip():
        return None

    url = _ENDPOINT_BUSQUEDA.format(palabra=urllib.parse.quote(palabra.strip()))
    try:
        respuesta = requests.get(url, timeout=_TIMEOUT)
        # 404 = sin resultados; se maneja como "sin pictograma".
        if respuesta.status_code == 404:
            return None
        respuesta.raise_for_status()
        datos = respuesta.json()
        if not datos:
            return None
        # Se toma el primer resultado (ARASAAC ordena por relevancia).
        pid = datos[0].get("_id")
        if not pid:
            return None
        return _URL_IMAGEN.format(pid=pid)
    except requests.RequestException:
        # Silenciamos errores de red: la app debe seguir funcionando.
        return None


def descargar_imagen_pictograma(url: Optional[str]) -> Optional[bytes]:
    """
    Descarga los bytes de una imagen de pictograma.

    Args:
        url: URL devuelta por buscar_pictograma.

    Returns:
        Bytes de la imagen PNG, o None si no hay URL o falla la descarga.
    """
    if not url:
        return None
    try:
        r = requests.get(url, timeout=_TIMEOUT)
        r.raise_for_status()
        return r.content
    except requests.RequestException:
        return None
