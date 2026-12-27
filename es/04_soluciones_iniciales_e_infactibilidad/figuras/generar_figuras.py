"""Genera las figuras vectoriales académicas del Módulo 04 (Tema 4)."""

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


def generar_vacio_infactibilidad() -> None:
    """Genera fig_04_vacio_infactibilidad.pdf comparando caso infactible y ampliado."""
    fig, ax = plt.subplots(figsize=(7.4, 4.9))
    xv = np.linspace(0.0, 12.6, 250)

    ax.fill(
        [0.0, 5.0, 5.0, 0.0],
        [0.0, 0.0, 5.0, 5.0],
        color=PALETA["fondo_region"],
        alpha=0.90,
        label=r"Capacidad original $[0, 5] \times [0, 5]$",
    )
    ax.fill(
        [5.0, 7.0, 7.0, 5.0],
        [0.0, 0.0, 5.0, 5.0],
        color="#CCFBF1",
        alpha=0.80,
        label=r"Ampliación factible ($x_1 \leq 7$)",
    )
    ax.plot(xv, 12.0 - xv, color=PALETA["rojo"], lw=2.3, label=r"Meta $x_1 + x_2 \geq 12$")
    ax.fill_between(xv, 12.0 - xv, 13.0, color="#FEE2E2", alpha=0.45)

    # Punto más cercano (5, 5) y solución corregida (7, 5)
    ax.scatter([5.0], [5.0], color=PALETA["pizarra"], s=95, zorder=6)
    ax.scatter([7.0], [5.0], color=PALETA["petroleo"], s=110, edgecolor="white", lw=1.0, zorder=7)
    ax.plot([5.0, 7.0], [5.0, 5.0], color=PALETA["ambar"], ls="--", lw=2.0, zorder=5)

    bbox_w = {"boxstyle": "round,pad=0.2", "facecolor": "white", "edgecolor": PALETA["gris_borde"], "alpha": 0.94}
    ax.annotate(
        r"Punto más cercano $(5, 5)$" "\n" r"Déficit mínimo $r^* = 2$",
        xy=(5.0, 5.0),
        xytext=(0.7, 7.1),
        fontsize=8.3,
        color=PALETA["pizarra"],
        bbox=bbox_w,
        arrowprops={"arrowstyle": "->", "color": PALETA["pizarra"], "lw": 1.1},
    )
    ax.annotate(
        r"Óptimo corregido $(7, 5)$" "\n" r"$z^* = 17$ ($r^* = 0$)",
        xy=(7.0, 5.0),
        xytext=(7.6, 2.2),
        fontsize=8.3,
        fontweight="bold",
        color=PALETA["petroleo"],
        bbox={"boxstyle": "round,pad=0.2", "facecolor": "white", "edgecolor": PALETA["petroleo"], "alpha": 0.94},
        arrowprops={"arrowstyle": "->", "color": PALETA["petroleo"], "lw": 1.1},
    )

    ax.set_xlim(0.0, 12.6)
    ax.set_ylim(0.0, 12.6)
    ax.set_xlabel(r"$x_1$ (turnos diurnos)")
    ax.set_ylabel(r"$x_2$ (turnos nocturnos)")
    ax.set_title("Vacío de infactibilidad, déficit de Fase 1 y corrección de capacidad")
    ax.grid(True)
    ax.legend(loc="upper right", fontsize=8.0)
    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_04_vacio_infactibilidad.pdf")


def main() -> None:
    configurar_estilo_academico()
    generar_vacio_infactibilidad()
    print("Figuras del Módulo 04 generadas correctamente.")


if __name__ == "__main__":
    main()
