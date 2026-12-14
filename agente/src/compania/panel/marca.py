"""Identidad de Sabia en el panel: la ramita, el favicon y las fuentes servidas por el propio panel.

Las fuentes (Fraunces y Manrope, licencia SIL OFL 1.1, ver ``fuentes/OFL.txt``) se sirven desde
``/estatico/fuentes/`` para que el panel no haga peticiones a terceros.
"""

from __future__ import annotations

from pathlib import Path
from urllib.parse import quote

from fastapi import FastAPI, HTTPException
from fastapi.responses import Response

CARPETA_FUENTES = Path(__file__).parent / "fuentes"
RUTA_ESTATICA = "/estatico/"

_TRAZOS = (
    '<path stroke="#1E6A64" stroke-width="5" fill="none" stroke-linecap="round" d="M6 128 C 30 108, 52 78, 70 30"/>'
    '<path fill="#1E6A64" d="M40 92 C 18 86, 8 70, 12 56 C 30 58, 42 72, 40 92 Z"/>'
    '<path fill="#1E6A64" d="M56 66 C 74 52, 96 54, 106 62 C 94 78, 72 80, 56 66 Z"/>'
    '<path fill="#E2814F" d="M70 30 C 62 18, 66 6, 78 2 C 86 12, 82 26, 70 30 Z"/>'
)

RAMITA = f'<svg viewBox="0 0 120 140" aria-hidden="true" focusable="false">{_TRAZOS}</svg>'

_FAVICON_SVG = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 140">{_TRAZOS}</svg>'
FAVICON = f'<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,{quote(_FAVICON_SVG)}">'

LOGO = f'<a class="marca" href="/">{RAMITA}<span>Sabia</span></a>'


def registrar(app: FastAPI) -> None:
    """Sirve las fuentes del panel. Solo los archivos .woff2 de la carpeta, con caché larga."""

    disponibles = {f.name for f in CARPETA_FUENTES.glob("*.woff2")}

    @app.get(RUTA_ESTATICA + "fuentes/{nombre}")
    def fuente(nombre: str) -> Response:
        if nombre not in disponibles:
            raise HTTPException(404, "No existe esa fuente")
        return Response(
            (CARPETA_FUENTES / nombre).read_bytes(),
            media_type="font/woff2",
            headers={"Cache-Control": "public, max-age=2592000, immutable"},
        )
