"""Estilos y utilidades compartidas para figuras vectoriales de autoestudio en MA2001B."""

from __future__ import annotations

from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
from matplotlib.figure import Figure

matplotlib.use("Agg")

# Paleta institucional para lectura en pantalla e impresión sobre fondo blanco
PALETA: dict[str, str] = {
    "azul": "#005A9C",
    "pizarra": "#2B3A42",
    "gris_borde": "#CBD5E1",
    "gris_cuadricula": "#E2E8F0",
    "ambar": "#D97706",
    "petroleo": "#0F766E",
    "rojo": "#B91C1C",
    "fondo_region": "#DCEBFA",
    "fondo_suave": "#F8FAFC",
}


def configurar_estilo_academico() -> None:
    """Configura parámetros globales de Matplotlib para salida vectorial limpia."""
    plt.rcParams.update(
        {
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.edgecolor": PALETA["pizarra"],
            "axes.linewidth": 0.9,
            "axes.labelcolor": PALETA["pizarra"],
            "axes.titlesize": 11.5,
            "axes.titleweight": "bold",
            "axes.titlecolor": PALETA["pizarra"],
            "axes.labelsize": 10.5,
            "xtick.color": PALETA["pizarra"],
            "ytick.color": PALETA["pizarra"],
            "xtick.labelsize": 9.5,
            "ytick.labelsize": 9.5,
            "grid.color": PALETA["gris_cuadricula"],
            "grid.linestyle": "--",
            "grid.linewidth": 0.7,
            "legend.frameon": True,
            "legend.facecolor": "white",
            "legend.edgecolor": PALETA["gris_borde"],
            "legend.fontsize": 9.0,
            "mathtext.fontset": "stix",
            "font.family": "DejaVu Sans",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )


def guardar_figura_pdf(fig: Figure, ruta: Path) -> None:
    """Guarda una figura en formato PDF vectorial creando el directorio si no existe."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(ruta, format="pdf", bbox_inches="tight", pad_inches=0.08, facecolor="white")
    plt.close(fig)
