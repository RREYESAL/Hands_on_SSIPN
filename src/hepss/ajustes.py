"""Ajustes de masa (mes 2): gráficas de ajuste con pulls y parámetros guardados en YAML.

Regla del grupo: toda gráfica de un ajuste lleva el panel de pulls debajo. Un ajuste que
"se ve bien" en escala lineal puede tener pulls sistemáticos en las colas.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np  # noqa: F401
import yaml

from .graficas import etiqueta_cms  # noqa: F401


def guardar_parametros(resultado, ruta, extra=None):
    """Guarda en YAML los parámetros flotantes de un ``zfit`` FitResult (valor y error de Hesse).

    ``extra``: diccionario ``{nombre: valor}`` con parámetros fijos que también se quieren guardar
    (por ejemplo los ``n`` de las colas). Llama antes a ``resultado.hesse()``.
    """
    salida = {}
    for p, info in resultado.params.items():
        err = info.get("hesse", {}).get("error")
        salida[p.name] = {"valor": float(info["value"]), "error": None if err is None else float(err)}
    for nombre, valor in (extra or {}).items():
        salida[nombre] = {"valor": float(valor), "error": None}
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w") as f:
        yaml.safe_dump(salida, f, sort_keys=False, allow_unicode=True)
    return ruta


def cargar_parametros(ruta):
    """Lee un YAML de ``guardar_parametros``. Devuelve ``{nombre: {"valor": ..., "error": ...}}``."""
    with open(ruta) as f:
        return yaml.safe_load(f)


def grafica_ajuste(masas, modelo, limites, nbins=60, origen="opendata", ruta=None,
                   etiqueta_x=r"$m_{\mu\mu}$ [GeV]", anio=2012, com=8):
    """Gráfica de un ajuste extendido de zfit con panel de pulls. Devuelve ``(fig, pulls)``.

    TODO (semana 6, E6.3): implementa esta función; la usan los notebooks 05, 06 y 06b.

    Especificación:

    * ``masas``: array de numpy con los datos ajustados; ``modelo``: un PDF **extendido** de zfit
      (por ejemplo un ``SumPDF`` de PDFs extendidos); ``limites = (lo, hi)``.
    * Histograma de ``masas`` con ``nbins`` bins en ``limites``; datos como puntos con error √n.
    * Número esperado de eventos en cada bin: la integral de ``modelo.ext_pdf`` sobre el bin.
      Con la regla de Simpson basta: ``(f(lo) + 4 f(centro) + f(hi)) / 6 * ancho``.
      (Ojo: ``ext_pdf(centro) * ancho`` sesga los pulls en el pico cuando hay muchos eventos.)
    * Dibuja el modelo total como curva y, si ``modelo`` tiene ``.pdfs``, cada componente con
      línea discontinua (leyenda: ``componente.label``).
    * Panel inferior (fig con dos ejes, el de abajo más pequeño y con el eje x compartido):
      pulls ``(n - esperado) / sqrt(esperado)`` por bin, con líneas en 0 y ±2.
    * ``etiqueta_cms(ax_arriba, origen, anio, com)``; si ``ruta`` no es None, guarda la figura ahí.
    * Devuelve ``(fig, pulls)`` con ``pulls`` un ``np.ndarray`` de longitud ``nbins``.
    """
    raise NotImplementedError("E6.3: implementa hepss.ajustes.grafica_ajuste")
