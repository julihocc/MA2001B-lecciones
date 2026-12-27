"""Genera las figuras vectoriales académicas del Módulo 06 (Tema 6)."""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

DIR_FIGURAS = Path(__file__).resolve().parent
DIR_COMUN = DIR_FIGURAS.parents[1] / "comun"
if str(DIR_COMUN) not in sys.path:
    sys.path.insert(0, str(DIR_COMUN))

from estilo_figuras import PALETA, configurar_estilo_academico, guardar_figura_pdf  # noqa: E402


def generar_corte_simplex_dual() -> None:
    """Genera fig_06_corte_simplex_dual.pdf mostrando cortes que activan el simplex dual."""
    fig, ax = plt.subplots(figsize=(7.5, 4.9))
    xv = np.linspace(0.0, 56.0, 300)

    verts_orig = np.array([[0.0, 0.0], [50.0, 0.0], [40.0, 20.0], [0.0, 40.0]])
    ax.fill(verts_orig[:, 0], verts_orig[:, 1], color=PALETA["fondo_region"], alpha=0.60, label="Región original")

    verts_corte = np.array([[0.0, 0.0], [45.0, 0.0], [5.0, 40.0], [0.0, 40.0]])
    ax.fill(verts_corte[:, 0], verts_corte[:, 1], color="#CCFBF1", alpha=0.72, label=r"Región tras $x_1 + x_2 \leq 45$")

    ax.plot(xv, 100.0 - 2.0 * xv, color=PALETA["azul"], lw=2.0, label=r"$2x_1 + x_2 = 100$ (camiones)")
    ax.plot(xv, (80.0 - xv) / 2.0, color=PALETA["petroleo"], lw=2.0, label=r"$x_1 + 2x_2 = 80$ (almacén)")
    ax.plot(xv, 45.0 - xv, color=PALETA["rojo"], ls="--", lw=2.1, label=r"Corte $x_1 + x_2 = 45$")
    ax.plot(xv, 50.0 - xv, color=PALETA["ambar"], ls=":", lw=1.9, label=r"Corte $x_1 + x_2 = 50$")

    ax.scatter([40.0], [20.0], color=PALETA["azul"], s=95, zorder=6)
    ax.scatter([45.0], [0.0], color=PALETA["rojo"], s=110, edgecolor="white", lw=0.9, zorder=7)
    ax.scatter([50.0], [0.0], color=PALETA["ambar"], s=90, edgecolor="white", lw=0.9, zorder=6)

    bbox_w = {"boxstyle": "round,pad=0.2", "facecolor": "white", "edgecolor": PALETA["gris_borde"], "alpha": 0.94}
    ax.annotate(
        r"Óptimo previo $(40, 20)$" "\n" r"$z^* = 280$ (cortado)",
        xy=(40.0, 20.0),
        xytext=(31.0, 34.0),
        fontsize=8.1,
        color=PALETA["azul"],
        bbox=bbox_w,
        arrowprops={"arrowstyle": "->", "color": PALETA["azul"], "lw": 1.1},
    )
    ax.annotate(
        r"$(45, 0)$ · $z^* = 225$",
        xy=(45.0, 0.0),
        xytext=(24.0, 8.0),
        fontsize=8.2,
        fontweight="bold",
        color=PALETA["rojo"],
        bbox={"boxstyle": "round,pad=0.18", "facecolor": "white", "edgecolor": PALETA["rojo"], "alpha": 0.94},
        arrowprops={"arrowstyle": "->", "color": PALETA["rojo"], "lw": 1.1},
    )
    ax.annotate(
        r"$(50, 0)$ · $z^* = 250$",
        xy=(50.0, 0.0),
        xytext=(41.5, 11.5),
        fontsize=7.9,
        color=PALETA["ambar"],
        bbox=bbox_w,
        arrowprops={"arrowstyle": "->", "color": PALETA["ambar"], "lw": 1.0},
    )

    ax.set_xlim(0.0, 56.0)
    ax.set_ylim(-2.0, 50.0)
    ax.set_xlabel(r"$x_1$ (rutas de tipo 1)")
    ax.set_ylabel(r"$x_2$ (rutas de tipo 2)")
    ax.set_title("Reoptimización mediante simplex dual tras añadir una restricción nueva")
    ax.grid(True)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=2, fontsize=8.0)
    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_06_corte_simplex_dual.pdf")


def main() -> None:
    configurar_estilo_academico()
    generar_corte_simplex_dual()
    print("Figuras del Módulo 06 generadas correctamente.")


if __name__ == "__main__":
    main()
