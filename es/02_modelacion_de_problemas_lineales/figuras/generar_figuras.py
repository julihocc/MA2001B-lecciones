"""Genera las figuras vectoriales académicas del Módulo 02 (Tema 2)."""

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


def generar_dieta_variedad() -> None:
    """Genera fig_02_dieta_variedad.pdf comparando la dieta sin cotas y con máximo seis porciones."""
    alimentos = ["Avena", "Lentejas", "Espinacas", "Queso fresco"]
    c_dieta = np.array([0.40, 0.55, 0.45, 0.90], dtype=float)
    A_nut = np.array(
        [
            [5.0, 9.0, 3.0, 11.0],
            [4.0, 8.0, 2.0, 0.0],
            [0.5, 0.4, 1.0, 2.5],
        ],
        dtype=float,
    )
    b_nut = np.array([50.0, 30.0, 10.0], dtype=float)

    r_sin = linprog(c_dieta, A_ub=-A_nut, b_ub=-b_nut, bounds=(0.0, None), method="highs")
    r_con = linprog(c_dieta, A_ub=-A_nut, b_ub=-b_nut, bounds=[(0.0, 6.0)] * 4, method="highs")
    assert r_sin.success and r_con.success

    x_pos = np.arange(len(alimentos))
    ancho = 0.35
    fig, ax = plt.subplots(figsize=(7.4, 4.5))
    b1 = ax.bar(
        x_pos - ancho / 2,
        r_sin.x,
        width=ancho,
        color=PALETA["azul"],
        label=f"Sin cota de variedad ($z^* = {r_sin.fun:.4f}$ dólares)",
    )
    b2 = ax.bar(
        x_pos + ancho / 2,
        r_con.x,
        width=ancho,
        color=PALETA["petroleo"],
        label=f"Cota máxima de 6 ($z^* = {r_con.fun:.4f}$ dólares)",
    )
    ax.axhline(6.0, color=PALETA["rojo"], linestyle="--", linewidth=1.6, label="Límite de 6 porciones")

    for barras in (b1, b2):
        for barra in barras:
            alto = barra.get_height()
            if alto > 0.05:
                ax.text(
                    barra.get_x() + barra.get_width() / 2,
                    alto + 0.14,
                    f"{alto:.2f}",
                    ha="center",
                    va="bottom",
                    fontsize=7.8,
                    color=PALETA["pizarra"],
                )

    ax.set_xticks(x_pos)
    ax.set_xticklabels(alimentos)
    ax.set_ylim(0.0, 7.7)
    ax.set_ylabel("Porciones diarias")
    ax.set_title("Efecto de las cotas de variedad en el problema de dieta")
    ax.grid(True, axis="y")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2, fontsize=8.3)
    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_02_dieta_variedad.pdf")


def generar_plan_multiperiodo() -> None:
    """Genera fig_02_plan_multiperiodo.pdf con producción apilada, capacidad e inventario."""
    meses = np.array([1, 2, 3, 4, 5, 6])
    demanda = np.array(
        [
            [100.0, 120.0, 150.0, 130.0, 110.0, 140.0],
            [80.0, 90.0, 110.0, 100.0, 120.0, 90.0],
        ],
        dtype=float,
    )
    capacidad = np.array([220.0, 220.0, 230.0, 240.0, 230.0, 240.0], dtype=float)
    costo_prod = np.array([20.0, 30.0], dtype=float)
    costo_inv = np.array([2.0, 3.0], dtype=float)

    c = np.zeros(24, dtype=float)
    for p in range(2):
        for t in range(6):
            c[p * 6 + t] = costo_prod[p]
            c[12 + p * 6 + t] = costo_inv[p]

    A_eq, b_eq = [], []
    for p in range(2):
        for t in range(6):
            fila = np.zeros(24, dtype=float)
            fila[p * 6 + t] = 1.0
            fila[12 + p * 6 + t] = -1.0
            if t > 0:
                fila[12 + p * 6 + (t - 1)] = 1.0
            A_eq.append(fila)
            b_eq.append(demanda[p, t])

    A_ub, b_ub = [], []
    for t in range(6):
        fila = np.zeros(24, dtype=float)
        fila[t] = 1.0
        fila[6 + t] = 1.0
        A_ub.append(fila)
        b_ub.append(capacidad[t])

    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=(0.0, None), method="highs")
    assert res.success

    x1 = res.x[0:6]
    x2 = res.x[6:12]
    s1 = res.x[12:18]

    fig, ax = plt.subplots(figsize=(7.6, 4.7))
    ax.bar(meses, x1, color=PALETA["azul"], width=0.58, label="Producción Producto 1 ($x_{1,t}$)")
    ax.bar(meses, x2, bottom=x1, color=PALETA["petroleo"], width=0.58, label="Producción Producto 2 ($x_{2,t}$)")
    ax.plot(meses, capacidad, color=PALETA["rojo"], marker="o", linewidth=2.0, label="Capacidad mensual ($K_t$)")
    ax.plot(
        meses,
        s1,
        color=PALETA["ambar"],
        marker="s",
        linestyle="--",
        linewidth=2.0,
        label="Inventario final Producto 1 ($s_{1,t}$)",
    )

    for t, inv in zip(meses, s1):
        if inv > 0.5:
            ax.text(t, inv + 7.0, f"{inv:.0f}", ha="center", fontsize=8.0, fontweight="bold", color=PALETA["ambar"])

    ax.set_xticks(meses)
    ax.set_xlabel("Mes ($t$)")
    ax.set_ylabel("Unidades")
    ax.set_ylim(0.0, 275.0)
    ax.set_title("Plan óptimo de producción, capacidad e inventario acumulado")
    ax.grid(True, axis="y")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2, fontsize=8.3)
    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_02_plan_multiperiodo.pdf")


def main() -> None:
    configurar_estilo_academico()
    generar_dieta_variedad()
    generar_plan_multiperiodo()
    print("Figuras del Módulo 02 generadas correctamente.")


if __name__ == "__main__":
    main()
