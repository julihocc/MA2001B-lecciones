"""Genera las figuras vectoriales académicas del Módulo 07 (Tema 7)."""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

DIR_FIGURAS = Path(__file__).resolve().parent
DIR_COMUN = DIR_FIGURAS.parents[1] / "comun"
if str(DIR_COMUN) not in sys.path:
    sys.path.insert(0, str(DIR_COMUN))

from estilo_figuras import PALETA, configurar_estilo_academico, guardar_figura_pdf  # noqa: E402


def generar_comparacion_transporte() -> None:
    """Genera fig_07_transporte_comparacion.pdf (barras de costo y red bipartita óptima)."""
    fig, (ax_bar, ax_red) = plt.subplots(1, 2, figsize=(9.6, 4.3), gridspec_kw={"width_ratios": [1.0, 1.35]})

    # Panel izquierdo: comparación de costos totales
    metodos = ["Esquina\nnoroeste", "Método\nde Vogel", "Óptimo\nexacto"]
    valores = [925.0, 810.0, 810.0]
    colores = [PALETA["ambar"], PALETA["petroleo"], PALETA["azul"]]
    barras = ax_bar.bar(metodos, valores, color=colores, width=0.56, edgecolor=PALETA["pizarra"], linewidth=0.8)
    for barra, val in zip(barras, valores):
        ax_bar.text(
            barra.get_x() + barra.get_width() / 2.0,
            val + 20.0,
            f"${val:.0f}",
            ha="center",
            va="bottom",
            fontsize=9.2,
            fontweight="bold",
            color=PALETA["pizarra"],
        )
    ax_bar.set_ylim(0.0, 1080.0)
    ax_bar.set_ylabel("Costo total de envío (dólares)")
    ax_bar.set_title("Comparación de soluciones factibles")
    ax_bar.grid(axis="y")
    ax_bar.set_axisbelow(True)

    # Panel derecho: red bipartita de flujos óptimos
    ax_red.set_xlim(-0.35, 1.35)
    ax_red.set_ylim(-0.35, 3.35)
    ax_red.axis("off")
    ax_red.set_title("Red bipartita óptima (costo = 810 dólares)")

    y_alm = [2.6, 1.5, 0.4]
    y_cli = [3.0, 2.0, 1.0, 0.0]
    ofertas = [30, 40, 30]
    demandas = [20, 30, 25, 25]
    flujos = [(0, 1, 25, 6), (0, 2, 5, 10), (1, 0, 20, 9), (1, 2, 20, 13), (2, 1, 5, 9), (2, 3, 25, 5)]

    pos_etiq = {
        (0, 1): (0.46, 2.38),
        (0, 2): (0.72, 1.56),
        (1, 0): (0.28, 2.12),
        (1, 2): (0.28, 1.32),
        (2, 1): (0.72, 1.26),
        (2, 3): (0.50, 0.20),
    }

    for i, j, cant, costo in flujos:
        lw = 1.2 + 0.09 * cant
        ax_red.annotate(
            "",
            xy=(0.94, y_cli[j]),
            xytext=(0.06, y_alm[i]),
            arrowprops={
                "arrowstyle": "-|>",
                "color": PALETA["azul"],
                "lw": lw,
                "alpha": 0.78,
                "shrinkA": 12,
                "shrinkB": 12,
            },
            zorder=2,
        )
        lx, ly = pos_etiq[(i, j)]
        ax_red.text(
            lx,
            ly,
            f"{cant} (c={costo})",
            fontsize=7.3,
            ha="center",
            va="center",
            color=PALETA["pizarra"],
            bbox={"boxstyle": "round,pad=0.14", "facecolor": "white", "edgecolor": PALETA["gris_borde"], "alpha": 0.94},
            zorder=4,
        )

    for i, y in enumerate(y_alm):
        circ = mpatches.Circle((0.0, y), 0.13, facecolor=PALETA["fondo_region"], edgecolor=PALETA["azul"], lw=1.4, zorder=5)
        ax_red.add_patch(circ)
        ax_red.text(0.0, y, f"A{i+1}", ha="center", va="center", fontsize=8.5, fontweight="bold", color=PALETA["pizarra"], zorder=6)
        ax_red.text(-0.17, y, f"Oferta\n{ofertas[i]}", ha="right", va="center", fontsize=7.6, color=PALETA["pizarra"])

    for j, y in enumerate(y_cli):
        circ = mpatches.Circle((1.0, y), 0.13, facecolor="#FFFBEB", edgecolor=PALETA["ambar"], lw=1.4, zorder=5)
        ax_red.add_patch(circ)
        ax_red.text(1.0, y, f"C{j+1}", ha="center", va="center", fontsize=8.5, fontweight="bold", color=PALETA["pizarra"], zorder=6)
        ax_red.text(1.17, y, f"Demanda\n{demandas[j]}", ha="left", va="center", fontsize=7.6, color=PALETA["pizarra"])

    fig.tight_layout(w_pad=2.0)
    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_07_transporte_comparacion.pdf")


def generar_matriz_asignacion() -> None:
    """Genera fig_07_asignacion_matriz.pdf con mapa de calor 4x4 y asignación óptima."""
    costos = np.array(
        [
            [9.0, 2.0, 7.0, 8.0],
            [6.0, 4.0, 3.0, 7.0],
            [5.0, 8.0, 1.0, 8.0],
            [7.0, 6.0, 9.0, 4.0],
        ]
    )
    asignacion = {(0, 1), (1, 0), (2, 2), (3, 3)}

    fig, ax = plt.subplots(figsize=(5.6, 4.7))
    im = ax.imshow(costos, cmap="Blues", vmin=0.5, vmax=10.5, aspect="equal")

    for i in range(4):
        for j in range(4):
            es_opt = (i, j) in asignacion
            color_txt = "white" if costos[i, j] >= 7.0 else PALETA["pizarra"]
            if es_opt:
                rect = mpatches.Rectangle(
                    (j - 0.45, i - 0.45),
                    0.90,
                    0.90,
                    fill=False,
                    edgecolor=PALETA["rojo"],
                    linewidth=2.6,
                    zorder=4,
                )
                ax.add_patch(rect)
                etiqueta = f"{costos[i, j]:.0f}*"
                color_txt = PALETA["rojo"] if costos[i, j] < 7.0 else "white"
                ax.text(j, i, etiqueta, ha="center", va="center", fontsize=12.0, fontweight="bold", color=color_txt, zorder=5)
            else:
                ax.text(j, i, f"{costos[i, j]:.0f}", ha="center", va="center", fontsize=11.0, color=color_txt, zorder=3)

    ax.set_xticks(range(4))
    ax.set_xticklabels([f"Zona {j+1}" for j in range(4)])
    ax.set_yticks(range(4))
    ax.set_yticklabels([f"Brigada {i+1}" for i in range(4)])
    ax.set_title("Matriz de tiempos de respuesta (minutos)\nAsignación óptima marcada: total = 13 minutos")
    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Minutos por asignación")
    ax.tick_params(length=0)

    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_07_asignacion_matriz.pdf")


def main() -> None:
    configurar_estilo_academico()
    generar_comparacion_transporte()
    generar_matriz_asignacion()
    print("Figuras del Módulo 07 generadas correctamente.")


if __name__ == "__main__":
    main()
