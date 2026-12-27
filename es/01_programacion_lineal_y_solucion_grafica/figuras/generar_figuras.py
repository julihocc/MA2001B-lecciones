"""Genera las figuras vectoriales académicas del Módulo 01 (Tema 1)."""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

# Permitir importar es/comun/estilo_figuras.py ejecutando desde cualquier carpeta
DIR_FIGURAS = Path(__file__).resolve().parent
DIR_COMUN = DIR_FIGURAS.parents[1] / "comun"
if str(DIR_COMUN) not in sys.path:
    sys.path.insert(0, str(DIR_COMUN))

from estilo_figuras import PALETA, configurar_estilo_academico, guardar_figura_pdf  # noqa: E402


def generar_poliedro_despacho() -> None:
    """Genera fig_01_poliedro_despacho.pdf con región factible, vértices y curvas de nivel."""
    fig, ax = plt.subplots(figsize=(7.6, 5.1))
    x_vals = np.linspace(0.0, 92.0, 400)

    ax.plot(
        x_vals,
        100.0 - x_vals,
        color=PALETA["azul"],
        linewidth=2.0,
        label=r"$x_1 + x_2 = 100$ (demanda mínima)",
    )
    ax.plot(
        x_vals,
        (180.0 - x_vals) / 3.0,
        color=PALETA["petroleo"],
        linewidth=2.0,
        label=r"$x_1 + 3x_2 = 180$ (respaldo nocturno)",
    )
    ax.axvline(
        80.0,
        color=PALETA["ambar"],
        linestyle="--",
        linewidth=1.8,
        label=r"$x_1 = 80$ (capacidad solar)",
    )
    ax.axhline(
        70.0,
        color=PALETA["pizarra"],
        linestyle="--",
        linewidth=1.8,
        label=r"$x_2 = 70$ (capacidad eólica)",
    )

    # Curvas de nivel de costo z = 40 x1 + 60 x2
    ax.plot(
        x_vals,
        (6000.0 - 40.0 * x_vals) / 60.0,
        color=PALETA["rojo"],
        linestyle=":",
        linewidth=1.4,
        alpha=0.65,
        label=r"$40x_1 + 60x_2 = 6000$",
    )
    ax.plot(
        x_vals,
        (4800.0 - 40.0 * x_vals) / 60.0,
        color=PALETA["rojo"],
        linestyle="-.",
        linewidth=2.0,
        label=r"$40x_1 + 60x_2 = 4800$ (óptimo)",
    )

    vertices = np.array([[60.0, 40.0], [80.0, 100.0 / 3.0], [80.0, 70.0], [30.0, 70.0]])
    ax.fill(
        vertices[:, 0],
        vertices[:, 1],
        color=PALETA["fondo_region"],
        alpha=0.85,
        zorder=2,
        label="Región factible $P$",
    )
    ax.scatter(
        vertices[:, 0],
        vertices[:, 1],
        color=PALETA["pizarra"],
        s=48,
        zorder=5,
    )
    ax.scatter(
        [60.0],
        [40.0],
        color=PALETA["rojo"],
        s=115,
        zorder=6,
        edgecolor="white",
        linewidth=1.1,
    )

    # Etiquetas de vértices con separación limpia (leyenda fuera del área de datos)
    ax.annotate(
        r"$(60, 40)$ · óptimo ($z^* = 4800$)",
        xy=(60.0, 40.0),
        xytext=(15.0, 21.0),
        fontsize=9.0,
        fontweight="bold",
        color=PALETA["rojo"],
        bbox={"boxstyle": "round,pad=0.22", "facecolor": "white", "edgecolor": PALETA["rojo"], "alpha": 0.92, "lw": 0.7},
        arrowprops={"arrowstyle": "->", "color": PALETA["rojo"], "lw": 1.3},
    )
    ax.annotate(
        r"$(80, 100/3)$",
        xy=(80.0, 100.0 / 3.0),
        xytext=(63.5, 16.5),
        fontsize=8.6,
        color=PALETA["pizarra"],
        arrowprops={"arrowstyle": "->", "color": PALETA["pizarra"], "lw": 1.0},
    )
    ax.annotate(
        r"$(80, 70)$",
        xy=(80.0, 70.0),
        xytext=(70.0, 74.5),
        fontsize=8.6,
        color=PALETA["pizarra"],
    )
    ax.annotate(
        r"$(30, 70)$",
        xy=(30.0, 70.0),
        xytext=(33.0, 74.0),
        fontsize=8.6,
        color=PALETA["pizarra"],
        bbox={"boxstyle": "round,pad=0.14", "facecolor": "white", "edgecolor": "none", "alpha": 0.90},
    )

    # Flecha indicando dirección de descenso -c = (-40, -60)
    ax.annotate(
        "",
        xy=(43.0, 39.5),
        xytext=(55.0, 57.5),
        arrowprops={"arrowstyle": "->", "color": PALETA["rojo"], "lw": 1.6},
    )
    ax.text(44.5, 51.0, r"$-c$", color=PALETA["rojo"], fontsize=9.8, fontweight="bold")

    ax.set_xlim(0.0, 92.0)
    ax.set_ylim(0.0, 84.0)
    ax.set_xlabel(r"$x_1$ (megavatios-hora solares por día)")
    ax.set_ylabel(r"$x_2$ (megavatios-hora eólicos por día)")
    ax.set_title("Región factible, vértices y rectas de nivel del despacho renovable")
    ax.grid(True)
    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.15),
        ncol=2,
        fontsize=8.4,
    )

    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_01_poliedro_despacho.pdf")


def generar_casos_geometricos() -> None:
    """Genera fig_01_casos_geometricos.pdf comparando los cuatro casos posibles en R^2."""
    fig, axes = plt.subplots(2, 2, figsize=(8.2, 6.2))
    fig.subplots_adjust(hspace=0.38, wspace=0.28)
    x = np.linspace(0.0, 5.0, 250)

    # Panel A: Solución óptima única
    ax = axes[0, 0]
    poly_a = np.array([[0.0, 0.0], [3.0, 0.0], [2.0, 2.0], [0.0, 3.0]])
    ax.fill(poly_a[:, 0], poly_a[:, 1], color=PALETA["fondo_region"], alpha=0.9)
    ax.plot(x, 6.0 - 2.0 * x, color=PALETA["azul"], lw=1.6)
    ax.plot(x, 3.0 - 0.5 * x, color=PALETA["petroleo"], lw=1.6)
    ax.plot(x, 4.0 - x, color=PALETA["rojo"], ls="--", lw=1.6)
    ax.scatter([2.0], [2.0], color=PALETA["rojo"], s=65, zorder=5)
    ax.annotate("Óptimo único", xy=(2.0, 2.0), xytext=(2.5, 2.9), fontsize=8.0, color=PALETA["rojo"],
                arrowprops={"arrowstyle": "->", "color": PALETA["rojo"], "lw": 1.0})
    ax.set_title("(a) Solución óptima única", fontsize=10.0)
    ax.set_xlim(0.0, 4.5)
    ax.set_ylim(0.0, 4.5)
    ax.grid(True)

    # Panel B: Óptimos alternativos (arista completa)
    ax = axes[0, 1]
    ax.fill(poly_a[:, 0], poly_a[:, 1], color=PALETA["fondo_region"], alpha=0.9)
    ax.plot(x, 6.0 - 2.0 * x, color=PALETA["azul"], lw=1.6)
    ax.plot(x, 3.0 - 0.5 * x, color=PALETA["petroleo"], lw=1.6)
    seg_x = np.array([2.0, 3.0])
    seg_y = np.array([2.0, 0.0])
    ax.plot(seg_x, seg_y, color=PALETA["rojo"], lw=3.2, zorder=4)
    ax.scatter(seg_x, seg_y, color=PALETA["rojo"], s=55, zorder=5)
    ax.annotate("Arista óptima", xy=(2.5, 1.0), xytext=(2.6, 2.6), fontsize=8.0, color=PALETA["rojo"],
                arrowprops={"arrowstyle": "->", "color": PALETA["rojo"], "lw": 1.0})
    ax.set_title("(b) Óptimos alternativos", fontsize=10.0)
    ax.set_xlim(0.0, 4.5)
    ax.set_ylim(0.0, 4.5)
    ax.grid(True)

    # Panel C: Región no acotada con valor óptimo no acotado
    ax = axes[1, 0]
    poly_c = np.array([[1.0, 1.0], [4.5, 1.0], [4.5, 4.5], [1.0, 4.5]])
    ax.fill(poly_c[:, 0], poly_c[:, 1], color=PALETA["fondo_region"], alpha=0.9)
    ax.axvline(1.0, color=PALETA["azul"], lw=1.6)
    ax.axhline(1.0, color=PALETA["petroleo"], lw=1.6)
    ax.annotate(
        "",
        xy=(4.0, 4.0),
        xytext=(2.0, 2.0),
        arrowprops={"arrowstyle": "->", "color": PALETA["rojo"], "lw": 2.0},
    )
    ax.text(1.7, 3.55, "Mejora sin cota\n(rayo factible)", fontsize=7.8, color=PALETA["rojo"])
    ax.set_title("(c) Problema no acotado", fontsize=10.0)
    ax.set_xlim(0.0, 4.5)
    ax.set_ylim(0.0, 4.5)
    ax.grid(True)

    # Panel D: Región factible vacía (infactible)
    ax = axes[1, 1]
    x_low = np.linspace(0.0, 1.5, 100)
    ax.fill_between(x_low, 0.0, 1.5 - x_low, color=PALETA["fondo_region"], alpha=0.9)
    ax.plot(x, 1.5 - x, color=PALETA["azul"], lw=1.6, label=r"$x_1+x_2 \leq 1.5$")
    x_hi = np.linspace(0.0, 3.8, 100)
    ax.fill_between(x_hi, 3.8 - x_hi, 4.5, color="#FDE68A", alpha=0.55)
    ax.plot(x, 3.8 - x, color=PALETA["ambar"], lw=1.6, label=r"$x_1+x_2 \geq 3.8$")
    ax.text(
        1.95,
        1.20,
        r"Vacío ($P = \varnothing$)",
        fontsize=8.2,
        fontweight="bold",
        color=PALETA["rojo"],
        ha="center",
        va="center",
        bbox={"boxstyle": "round,pad=0.22", "facecolor": "white", "edgecolor": PALETA["rojo"], "alpha": 0.92, "lw": 0.6},
    )
    ax.set_title("(d) Problema infactible", fontsize=10.0)
    ax.set_xlim(0.0, 4.5)
    ax.set_ylim(0.0, 4.5)
    ax.legend(loc="lower left", fontsize=7.2)
    ax.grid(True)

    for ax_item in axes.flat:
        ax_item.set_xlabel(r"$x_1$", fontsize=9.0)
        ax_item.set_ylabel(r"$x_2$", fontsize=9.0)

    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_01_casos_geometricos.pdf")


def main() -> None:
    configurar_estilo_academico()
    generar_poliedro_despacho()
    generar_casos_geometricos()
    print("Figuras del Módulo 01 generadas correctamente.")


if __name__ == "__main__":
    main()
