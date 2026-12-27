"""Genera las figuras vectoriales académicas del Módulo 10 (cierre integrador)."""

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


def generar_escenarios_cadena() -> None:
    """Genera fig_10_escenarios_cadena.pdf (barras MIP frente a LP y red bipartita base)."""
    fig, (ax_bar, ax_red) = plt.subplots(1, 2, figsize=(9.8, 4.45), gridspec_kw={"width_ratios": [1.18, 1.22]})

    # Panel izquierdo: costo entero mixto frente a cota de relajación lineal
    escenarios = ["Bajo\n(0.85x)", "Base\n(1.00x)", "Alto\n(1.25x)", "Extremo\n(1.40x)"]
    costos_mip = np.array([597.25, 655.00, 758.75, 917.00])
    costos_lp = np.array([482.87, 568.08, 710.10, 795.31])
    brechas = [19.15, 13.27, 6.41, 13.27]
    plantas = ["2 plantas", "2 plantas", "2 plantas", "3 plantas"]

    x = np.arange(len(escenarios))
    ancho = 0.36
    b_lp = ax_bar.bar(
        x - ancho / 2.0,
        costos_lp,
        width=ancho,
        color=PALETA["fondo_region"],
        edgecolor=PALETA["azul"],
        linewidth=0.9,
        label="Cota relajación lineal",
    )
    b_mip = ax_bar.bar(
        x + ancho / 2.0,
        costos_mip,
        width=ancho,
        color=PALETA["azul"],
        edgecolor=PALETA["pizarra"],
        linewidth=0.8,
        label="Óptimo entero mixto",
    )

    for idx, (rect, val, br, pl) in enumerate(zip(b_mip, costos_mip, brechas, plantas)):
        ax_bar.text(
            rect.get_x() + rect.get_width() / 2.0,
            val + 16.0,
            f"${val:.0f}\n({br:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=7.3,
            fontweight="bold",
            color=PALETA["rojo"] if idx == 3 else PALETA["pizarra"],
        )
        ax_bar.text(
            x[idx],
            38.0,
            pl,
            ha="center",
            va="bottom",
            fontsize=7.2,
            color=PALETA["pizarra"],
            bbox={"boxstyle": "round,pad=0.12", "facecolor": "white", "edgecolor": PALETA["gris_borde"], "alpha": 0.90},
        )
    for rect, val in zip(b_lp, costos_lp):
        ax_bar.text(
            rect.get_x() + rect.get_width() / 2.0,
            val + 16.0,
            f"${val:.0f}",
            ha="center",
            va="bottom",
            fontsize=6.9,
            color=PALETA["azul"],
        )

    ax_bar.set_xticks(x)
    ax_bar.set_xticklabels(escenarios)
    ax_bar.set_ylim(0.0, 1110.0)
    ax_bar.set_ylabel("Costo total (dólares)")
    ax_bar.set_title("Escenarios de demanda: costo y brecha lineal")
    ax_bar.grid(axis="y")
    ax_bar.set_axisbelow(True)
    ax_bar.legend(loc="upper left", fontsize=7.9)

    # Panel derecho: red bipartita óptima del escenario base (1.00x)
    ax_red.set_xlim(-0.42, 1.42)
    ax_red.set_ylim(-0.38, 3.38)
    ax_red.axis("off")
    ax_red.set_title("Diseño óptimo base (1.00x): costo = 655 dólares")

    y_plantas = [2.6, 1.5, 0.4]
    y_regiones = [3.0, 2.0, 1.0, 0.0]
    f_fix = [150, 140, 130]
    dem_base = [30, 25, 20, 25]
    abiertas = {1, 2}

    flujos_base = [
        (1, 0, 30, 5, (0.48, 2.38)),
        (1, 1, 25, 3, (0.50, 1.78)),
        (2, 2, 20, 3, (0.50, 0.80)),
        (2, 3, 25, 4, (0.50, 0.14)),
    ]

    for i, j, cant, costo, (lx, ly) in flujos_base:
        ax_red.annotate(
            "",
            xy=(0.94, y_regiones[j]),
            xytext=(0.06, y_plantas[i]),
            arrowprops={
                "arrowstyle": "-|>",
                "color": PALETA["petroleo"],
                "lw": 1.3 + 0.07 * cant,
                "alpha": 0.85,
                "shrinkA": 13,
                "shrinkB": 13,
            },
            zorder=2,
        )
        ax_red.text(
            lx,
            ly,
            f"{cant} (c={costo})",
            ha="center",
            va="center",
            fontsize=7.6,
            color=PALETA["pizarra"],
            bbox={"boxstyle": "round,pad=0.14", "facecolor": "white", "edgecolor": PALETA["petroleo"], "alpha": 0.95},
            zorder=4,
        )

    for i, y in enumerate(y_plantas):
        activa = i in abiertas
        fc = "#F0FDFA" if activa else PALETA["fondo_suave"]
        ec = PALETA["petroleo"] if activa else PALETA["gris_borde"]
        ls = "-" if activa else "--"
        circ = mpatches.Circle((0.0, y), 0.14, facecolor=fc, edgecolor=ec, lw=1.7, ls=ls, zorder=5)
        ax_red.add_patch(circ)
        ax_red.text(
            0.0,
            y,
            f"P{i}",
            ha="center",
            va="center",
            fontsize=8.8,
            fontweight="bold",
            color=PALETA["pizarra"] if activa else "#94A3B8",
            zorder=6,
        )
        estado = f"Abierta\n(f={f_fix[i]})" if activa else f"Cerrada\n(f={f_fix[i]})"
        ax_red.text(
            -0.19,
            y,
            estado,
            ha="right",
            va="center",
            fontsize=7.4,
            color=PALETA["petroleo"] if activa else "#64748B",
        )

    for j, y in enumerate(y_regiones):
        circ = mpatches.Circle((1.0, y), 0.135, facecolor="#FFFBEB", edgecolor=PALETA["ambar"], lw=1.5, zorder=5)
        ax_red.add_patch(circ)
        ax_red.text(1.0, y, f"R{j}", ha="center", va="center", fontsize=8.6, fontweight="bold", color=PALETA["pizarra"], zorder=6)
        ax_red.text(1.18, y, f"Demanda\n{dem_base[j]}", ha="left", va="center", fontsize=7.4, color=PALETA["pizarra"])

    fig.tight_layout(w_pad=2.0)
    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_10_escenarios_cadena.pdf")


def main() -> None:
    configurar_estilo_academico()
    generar_escenarios_cadena()
    print("Figura del Módulo 10 generada correctamente.")


if __name__ == "__main__":
    main()
