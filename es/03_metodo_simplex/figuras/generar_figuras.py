"""Genera las figuras vectoriales académicas del Módulo 03 (Tema 3)."""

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


def generar_ruta_simplex() -> None:
    """Genera fig_03_ruta_simplex.pdf mostrando las iteraciones del simplex en el plano."""
    fig, ax = plt.subplots(figsize=(7.4, 4.9))
    x_vals = np.linspace(0.0, 56.0, 300)

    ax.plot(x_vals, 80.0 - 2.0 * x_vals, color=PALETA["azul"], lw=2.0, label=r"$2x_1 + x_2 = 80$ (corte)")
    ax.plot(x_vals, (100.0 - x_vals) / 2.0, color=PALETA["petroleo"], lw=2.0, label=r"$x_1 + 2x_2 = 100$ (ensamble)")
    verts = np.array([[0.0, 0.0], [40.0, 0.0], [20.0, 40.0], [0.0, 50.0]])
    ax.fill(verts[:, 0], verts[:, 1], color=PALETA["fondo_region"], alpha=0.85, label="Región factible")
    ax.scatter(verts[:, 0], verts[:, 1], color=PALETA["pizarra"], s=45, zorder=4)

    # Flechas de la trayectoria (0, 0) -> (0, 50) -> (20, 40)
    ax.annotate(
        "",
        xy=(0.0, 49.0),
        xytext=(0.0, 1.0),
        arrowprops={"arrowstyle": "->", "color": PALETA["rojo"], "lw": 2.6},
        zorder=6,
    )
    ax.annotate(
        "",
        xy=(19.2, 40.4),
        xytext=(0.8, 49.6),
        arrowprops={"arrowstyle": "->", "color": PALETA["rojo"], "lw": 2.6},
        zorder=6,
    )
    ax.scatter([20.0], [40.0], color=PALETA["rojo"], s=110, edgecolor="white", lw=1.0, zorder=7)

    bbox_lbl = {"boxstyle": "round,pad=0.2", "facecolor": "white", "edgecolor": PALETA["gris_borde"], "alpha": 0.94}
    ax.text(2.4, 3.0, "Iteración 0: $(0, 0)$\n$z = 0$", fontsize=8.4, color=PALETA["pizarra"], bbox=bbox_lbl)
    ax.annotate(
        "Iteración 1: $(0, 50)$\n$z = 2000$",
        xy=(0.0, 50.0),
        xytext=(10.0, 54.5),
        fontsize=8.4,
        color=PALETA["pizarra"],
        bbox=bbox_lbl,
        arrowprops={"arrowstyle": "->", "color": PALETA["pizarra"], "lw": 1.0},
    )
    ax.annotate(
        "Iteración 2: $(20, 40)$\n$z^* = 2200$ (óptimo)",
        xy=(20.0, 40.0),
        xytext=(29.0, 43.0),
        fontsize=8.5,
        fontweight="bold",
        color=PALETA["rojo"],
        bbox={"boxstyle": "round,pad=0.22", "facecolor": "white", "edgecolor": PALETA["rojo"], "alpha": 0.95},
        arrowprops={"arrowstyle": "->", "color": PALETA["rojo"], "lw": 1.2},
    )

    ax.set_xlim(-2.0, 54.0)
    ax.set_ylim(-2.0, 62.0)
    ax.set_xlabel(r"$x_1$ (unidades del producto 1)")
    ax.set_ylabel(r"$x_2$ (unidades del producto 2)")
    ax.set_title("Trayectoria del algoritmo simplex entre vértices adyacentes")
    ax.grid(True)
    ax.legend(loc="upper right", fontsize=8.2)
    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_03_ruta_simplex.pdf")


def generar_casos_especiales() -> None:
    """Genera fig_03_casos_especiales.pdf comparando óptimos alternativos y no acotación."""
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 4.0))
    fig.subplots_adjust(wspace=0.26)

    # Panel A: Óptimos alternativos
    ax = axes[0]
    xv = np.linspace(0.0, 48.0, 250)
    verts_a = np.array([[0.0, 0.0], [40.0, 0.0], [20.0, 40.0], [0.0, 50.0]])
    ax.fill(verts_a[:, 0], verts_a[:, 1], color=PALETA["fondo_region"], alpha=0.88)
    ax.plot(xv, 80.0 - 2.0 * xv, color=PALETA["azul"], lw=1.7, label=r"$2x_1 + x_2 = 80$")
    ax.plot(xv, (100.0 - xv) / 2.0, color=PALETA["petroleo"], lw=1.7, label=r"$x_1 + 2x_2 = 100$")
    ax.plot([40.0, 20.0], [0.0, 40.0], color=PALETA["rojo"], lw=3.2, label=r"Arista óptima ($z^*=1600$)")
    ax.scatter([40.0, 20.0], [0.0, 40.0], color=PALETA["rojo"], s=65, zorder=5)
    ax.set_xlim(0.0, 48.0)
    ax.set_ylim(0.0, 56.0)
    ax.set_xlabel(r"$x_1$")
    ax.set_ylabel(r"$x_2$")
    ax.set_title("(a) Óptimos alternativos (Escenario A)", fontsize=10.0)
    ax.grid(True)
    ax.legend(loc="upper right", fontsize=7.6)

    # Panel B: No acotado
    ax = axes[1]
    xv2 = np.linspace(0.0, 12.0, 250)
    ax.plot(xv2, xv2 + 4.0, color=PALETA["azul"], lw=1.7, label=r"$-x_1 + x_2 = 4$")
    ax.plot(xv2, (xv2 - 2.0) / 2.0, color=PALETA["petroleo"], lw=1.7, label=r"$x_1 - 2x_2 = 2$")
    # Región factible entre ambas rectas en el primer cuadrante
    y_inf = np.maximum(0.0, (xv2 - 2.0) / 2.0)
    y_sup = np.minimum(12.0, xv2 + 4.0)
    ax.fill_between(xv2, y_inf, y_sup, color=PALETA["fondo_region"], alpha=0.82)
    ax.annotate(
        "",
        xy=(10.5, 10.5),
        xytext=(2.0, 2.0),
        arrowprops={"arrowstyle": "->", "color": PALETA["rojo"], "lw": 2.2, "ls": "--"},
    )
    ax.text(
        6.0,
        4.6,
        "Rayo $x(t) = (2+2t, t)$\n($z \\to +\\infty$)",
        fontsize=7.8,
        color=PALETA["rojo"],
        ha="center",
        bbox={"boxstyle": "round,pad=0.2", "facecolor": "white", "edgecolor": PALETA["rojo"], "alpha": 0.92, "lw": 0.6},
    )
    ax.scatter([2.0], [0.0], color=PALETA["pizarra"], s=55, zorder=5)
    ax.set_xlim(0.0, 12.0)
    ax.set_ylim(0.0, 12.0)
    ax.set_xlabel(r"$x_1$")
    ax.set_ylabel(r"$x_2$")
    ax.set_title("(b) Problema no acotado (Escenario B)", fontsize=10.0)
    ax.grid(True)
    ax.legend(loc="upper left", fontsize=7.6)

    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_03_casos_especiales.pdf")


def main() -> None:
    configurar_estilo_academico()
    generar_ruta_simplex()
    generar_casos_especiales()
    print("Figuras del Módulo 03 generadas correctamente.")


if __name__ == "__main__":
    main()
