"""Genera las figuras vectoriales académicas del Módulo 05 (Tema 5)."""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import linprog

DIR_FIGURAS = Path(__file__).resolve().parent
DIR_COMUN = DIR_FIGURAS.parents[1] / "comun"
if str(DIR_COMUN) not in sys.path:
    sys.path.insert(0, str(DIR_COMUN))

from estilo_figuras import PALETA, configurar_estilo_academico, guardar_figura_pdf  # noqa: E402


def generar_sensibilidad_rhs() -> None:
    """Genera fig_05_sensibilidad_rhs.pdf mostrando desplazamiento de b3 de 180 a 190."""
    fig, ax = plt.subplots(figsize=(7.4, 4.9))
    xv = np.linspace(0.0, 50.0, 260)

    verts = np.array([[0.0, 0.0], [40.0, 0.0], [40.0, 30.0], [20.0, 60.0], [0.0, 60.0]])
    ax.fill(verts[:, 0], verts[:, 1], color=PALETA["fondo_region"], alpha=0.86, label="Región factible base")

    ax.axvline(40.0, color=PALETA["ambar"], ls="--", lw=1.8, label=r"$x_1 \leq 40$ (Planta 1)")
    ax.axhline(60.0, color=PALETA["petroleo"], ls="--", lw=1.8, label=r"$2x_2 \leq 120$ (Planta 2)")
    ax.plot(xv, (180.0 - 3.0 * xv) / 2.0, color=PALETA["azul"], lw=2.2, label=r"$3x_1 + 2x_2 = 180$ (base)")
    ax.plot(xv, (190.0 - 3.0 * xv) / 2.0, color=PALETA["rojo"], ls=":", lw=2.2, label=r"$3x_1 + 2x_2 = 190$ ($+10$)")

    ax.scatter([20.0], [60.0], color=PALETA["azul"], s=95, zorder=6)
    ax.scatter([70.0 / 3.0], [60.0], color=PALETA["rojo"], s=95, edgecolor="white", lw=0.9, zorder=7)

    bbox_w = {"boxstyle": "round,pad=0.2", "facecolor": "white", "edgecolor": PALETA["gris_borde"], "alpha": 0.94}
    ax.annotate(
        r"Base: $(20, 60)$" "\n" r"$z^* = 3600$",
        xy=(20.0, 60.0),
        xytext=(5.0, 46.5),
        fontsize=8.3,
        color=PALETA["azul"],
        bbox=bbox_w,
        arrowprops={"arrowstyle": "->", "color": PALETA["azul"], "lw": 1.1},
    )
    ax.annotate(
        r"Ampliada: $(23.33, 60)$" "\n" r"$z^* = 3700$ ($\Delta z = +100$)",
        xy=(70.0 / 3.0, 60.0),
        xytext=(24.5, 47.0),
        fontsize=8.3,
        fontweight="bold",
        color=PALETA["rojo"],
        bbox={"boxstyle": "round,pad=0.2", "facecolor": "white", "edgecolor": PALETA["rojo"], "alpha": 0.94},
        arrowprops={"arrowstyle": "->", "color": PALETA["rojo"], "lw": 1.1},
    )

    ax.set_xlim(0.0, 48.0)
    ax.set_ylim(0.0, 74.0)
    ax.set_xlabel(r"$x_1$ (megavatios Planta 1)")
    ax.set_ylabel(r"$x_2$ (megavatios Planta 2)")
    ax.set_title("Desplazamiento del vértice óptimo al ampliar la red compartida")
    ax.grid(True)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=2, fontsize=8.2)
    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_05_sensibilidad_rhs.pdf")


def generar_funcion_valor_b3() -> None:
    """Genera fig_05_funcion_valor_b3.pdf mostrando z*(b3) cóncava por tramos."""
    b3_vals = np.linspace(0.0, 300.0, 121)
    z_vals = []
    c_max = np.array([30.0, 50.0], dtype=float)
    A_ub = np.array([[1.0, 0.0], [0.0, 2.0], [3.0, 2.0]], dtype=float)
    for b3 in b3_vals:
        res = linprog(-c_max, A_ub=A_ub, b_ub=np.array([40.0, 120.0, b3]), bounds=(0.0, None), method="highs")
        assert res.success
        z_vals.append(-float(res.fun))

    fig, ax = plt.subplots(figsize=(7.4, 4.3))
    ax.axvspan(120.0, 240.0, color=PALETA["fondo_region"], alpha=0.72, label="Rango de base vigente $[120, 240]$")
    ax.plot(b3_vals, z_vals, color=PALETA["azul"], lw=2.3, label=r"Valor óptimo $z^*(b_3)$")
    ax.axvline(180.0, color=PALETA["rojo"], ls="--", lw=1.5, label=r"Nivel base $b_3 = 180$")
    ax.scatter([120.0, 180.0, 240.0], [3000.0, 3600.0, 4200.0], color=PALETA["rojo"], s=58, zorder=5)

    ax.text(
        35.0,
        2150.0,
        "Pendiente = 25\n(dólares/unidad)",
        fontsize=8.0,
        color=PALETA["pizarra"],
        ha="center",
        bbox={"boxstyle": "round,pad=0.18", "facecolor": "white", "edgecolor": PALETA["gris_borde"], "alpha": 0.94},
    )
    ax.text(180.0, 2250.0, "Pendiente = $y_3 = 10$\n(dólares/unidad)", fontsize=8.2, fontweight="bold", color=PALETA["azul"], ha="center")
    ax.text(270.0, 3850.0, "Pendiente = 0\n(saturado)", fontsize=8.0, color=PALETA["pizarra"], ha="center")

    ax.set_xlim(0.0, 300.0)
    ax.set_ylim(0.0, 4650.0)
    ax.set_xlabel(r"Capacidad de la red compartida $b_3$")
    ax.set_ylabel(r"Ingreso diario óptimo $z^*(b_3)$ (dólares)")
    ax.set_title("Función de valor óptimo cóncava por tramos respecto a $b_3$")
    ax.grid(True)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=3, fontsize=8.0)
    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_05_funcion_valor_b3.pdf")


def main() -> None:
    configurar_estilo_academico()
    generar_sensibilidad_rhs()
    generar_funcion_valor_b3()
    print("Figuras del Módulo 05 generadas correctamente.")


if __name__ == "__main__":
    main()
