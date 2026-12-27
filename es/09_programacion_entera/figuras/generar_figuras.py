"""Genera las figuras vectoriales académicas del Módulo 09 (Tema 9)."""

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


def generar_planos_cortantes() -> None:
    """Genera fig_09_planos_cortantes.pdf ilustrando retícula entera, relajación y corte."""
    fig, ax = plt.subplots(figsize=(7.6, 5.1))
    xv = np.linspace(0.0, 5.8, 300)

    # Polígono de la relajación lineal tras el corte (x1 + x2 <= 5, 9x1 + 5x2 <= 40)
    poly_corte = np.array([[0.0, 0.0], [40.0 / 9.0, 0.0], [3.75, 1.25], [0.0, 5.0]])
    ax.fill(poly_corte[:, 0], poly_corte[:, 1], color=PALETA["fondo_region"], alpha=0.88, label=r"Región relajada tras corte ($x_1 + x_2 \leq 5$)")

    # Franja eliminada por el corte de Chvátal-Gomory
    poly_elim = np.array([[0.0, 5.0], [0.0, 5.5], [3.125, 2.375], [3.75, 1.25]])
    ax.fill(
        poly_elim[:, 0],
        poly_elim[:, 1],
        color="#FEE2E2",
        alpha=0.85,
        hatch="///",
        edgecolor=PALETA["rojo"],
        linewidth=0.6,
        label=r"Franja fraccionaria eliminada ($5 < x_1 + x_2 \leq 5.5$)",
    )

    ax.plot(xv, 5.5 - xv, color=PALETA["pizarra"], ls="--", lw=1.7, label=r"$x_1 + x_2 = 5.5$ (original)")
    ax.plot(xv, (40.0 - 9.0 * xv) / 5.0, color=PALETA["petroleo"], ls="-", lw=1.9, label=r"$9x_1 + 5x_2 = 40$")
    ax.plot(xv, 5.0 - xv, color=PALETA["rojo"], ls="-", lw=2.3, label=r"Corte válido: $x_1 + x_2 \leq 5$")

    # Puntos enteros factibles y no factibles cercanos
    enteros_fact_x, enteros_fact_y = [], []
    enteros_inf_x, enteros_inf_y = [], []
    for i in range(6):
        for j in range(7):
            if i + j <= 5.5 + 1e-9 and 9 * i + 5 * j <= 40.0 + 1e-9:
                enteros_fact_x.append(i)
                enteros_fact_y.append(j)
            elif i + j <= 6.2 and i <= 5 and j <= 6:
                enteros_inf_x.append(i)
                enteros_inf_y.append(j)
    ax.scatter(enteros_fact_x, enteros_fact_y, color=PALETA["azul"], s=42, zorder=5, label="Puntos enteros factibles")
    ax.scatter(enteros_inf_x, enteros_inf_y, color=PALETA["gris_borde"], marker="x", s=28, zorder=4)

    # Tres vértices clave
    ax.scatter([3.125], [2.375], color=PALETA["pizarra"], s=95, zorder=7)
    ax.scatter([3.75], [1.25], color=PALETA["ambar"], s=95, edgecolor=PALETA["pizarra"], lw=0.9, zorder=7)
    ax.scatter([3.0], [2.0], color=PALETA["rojo"], s=115, edgecolor="white", lw=1.0, zorder=8)

    bbox_w = {"boxstyle": "round,pad=0.2", "facecolor": "white", "edgecolor": PALETA["gris_borde"], "alpha": 0.95}
    ax.annotate(
        "Óptimo lineal inicial\n$(3.125, 2.375)$, $z = 25.125$",
        xy=(3.125, 2.375),
        xytext=(3.28, 4.35),
        fontsize=8.0,
        color=PALETA["pizarra"],
        bbox=bbox_w,
        arrowprops={"arrowstyle": "->", "color": PALETA["pizarra"], "lw": 1.1},
    )
    ax.annotate(
        "Tras corte válido\n$(3.75, 1.25)$, $z = 23.75$",
        xy=(3.75, 1.25),
        xytext=(3.95, 2.72),
        fontsize=8.0,
        color=PALETA["ambar"],
        bbox={"boxstyle": "round,pad=0.2", "facecolor": "white", "edgecolor": PALETA["ambar"], "alpha": 0.95},
        arrowprops={"arrowstyle": "->", "color": PALETA["ambar"], "lw": 1.1},
    )
    ax.annotate(
        "Óptimo entero exacto\n$(3, 2)$, $z^* = 23$",
        xy=(3.0, 2.0),
        xytext=(0.55, 1.15),
        fontsize=8.3,
        fontweight="bold",
        color=PALETA["rojo"],
        bbox={"boxstyle": "round,pad=0.2", "facecolor": "white", "edgecolor": PALETA["rojo"], "alpha": 0.95},
        arrowprops={"arrowstyle": "->", "color": PALETA["rojo"], "lw": 1.2},
    )

    ax.set_xlim(-0.25, 5.75)
    ax.set_ylim(-0.25, 6.25)
    ax.set_xticks(range(6))
    ax.set_yticks(range(7))
    ax.set_xlabel(r"$x_1$ (entero no negativo)")
    ax.set_ylabel(r"$x_2$ (entero no negativo)")
    ax.set_title("Retícula entera, relajación lineal y corte de Chvátal-Gomory (Caso B)")
    ax.grid(True)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2, fontsize=8.0)
    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_09_planos_cortantes.pdf")


def generar_arbol_bb() -> None:
    """Genera fig_09_arbol_bb.pdf con el árbol de ramificación del problema de centros."""
    fig, ax = plt.subplots(figsize=(8.9, 4.9))
    ax.set_xlim(0.0, 10.0)
    ax.set_ylim(0.15, 5.8)
    ax.axis("off")

    def dibujar_nodo(
        cx: float,
        cy: float,
        w: float,
        h: float,
        titulo: str,
        lineas: list[str],
        fc: str,
        ec: str,
        color_titulo: str | None = None,
    ) -> None:
        caja = mpatches.FancyBboxPatch(
            (cx - w / 2.0, cy - h / 2.0),
            w,
            h,
            boxstyle="round,pad=0.08,rounding_size=0.14",
            facecolor=fc,
            edgecolor=ec,
            linewidth=1.8,
            zorder=4,
        )
        ax.add_patch(caja)
        ax.text(
            cx,
            cy + h * 0.24,
            titulo,
            ha="center",
            va="center",
            fontsize=8.8,
            fontweight="bold",
            color=color_titulo or ec,
            zorder=5,
        )
        cuerpo = "\n".join(lineas)
        ax.text(
            cx,
            cy - h * 0.14,
            cuerpo,
            ha="center",
            va="center",
            fontsize=7.9,
            color=PALETA["pizarra"],
            linespacing=1.35,
            zorder=5,
        )

    # Nodo raíz
    dibujar_nodo(
        5.0,
        4.75,
        3.55,
        1.15,
        "Nodo raíz (relajación lineal)",
        [r"Cota inferior $= 556.90$ dólares", r"$y = (0.57,\; 0.58,\; 0.50)$ (fraccionario)"],
        PALETA["fondo_region"],
        PALETA["azul"],
    )

    # Nivel 1: y0 = 0 y y0 = 1
    dibujar_nodo(
        2.5,
        2.95,
        3.35,
        1.12,
        r"Subproblema A ($y_0 = 0$)",
        [r"Cota inferior $= 618.00$ dólares", r"$y = (0,\; 1,\; 0.80)$ (ramifica $y_2$)"],
        PALETA["fondo_suave"],
        PALETA["petroleo"],
    )
    dibujar_nodo(
        7.5,
        2.95,
        3.35,
        1.12,
        r"Subproblema B ($y_0 = 1$)",
        [r"Cota inferior $= 608.33$ dólares", r"$y = (1,\; 0.58,\; 0.50)$ (ramifica $y_1, y_2$)"],
        PALETA["fondo_suave"],
        PALETA["ambar"],
    )

    # Nivel 2: mejores soluciones enteras de cada rama
    dibujar_nodo(
        2.5,
        1.05,
        3.90,
        1.15,
        "Óptimo entero global (incumbente)",
        [r"Costo total $= 640.00$ dólares", r"$y^* = (0,\; 1,\; 1)$ · brecha raíz $= 12.98\%$"],
        "#F0FDFA",
        PALETA["petroleo"],
    )
    dibujar_nodo(
        7.5,
        1.05,
        3.90,
        1.15,
        "Subárbol dominado (podado por cota)",
        [r"Mejor entero $= 650.00 > 640.00$", r"$y = (1,\; 0,\; 1)$ · $+10.00$ dólares"],
        "#FEF2F2",
        PALETA["rojo"],
    )

    # Flechas entre niveles
    bbox_lbl = {"boxstyle": "round,pad=0.16", "facecolor": "white", "edgecolor": PALETA["gris_borde"], "alpha": 0.96}
    ax.annotate("", xy=(2.85, 3.60), xytext=(4.35, 4.10), arrowprops={"arrowstyle": "-|>", "color": PALETA["pizarra"], "lw": 1.6})
    ax.text(2.85, 4.02, r"Fijar $y_0 = 0$", fontsize=8.0, fontweight="bold", color=PALETA["petroleo"], ha="right", va="center", bbox=bbox_lbl)

    ax.annotate("", xy=(7.15, 3.60), xytext=(5.65, 4.10), arrowprops={"arrowstyle": "-|>", "color": PALETA["pizarra"], "lw": 1.6})
    ax.text(7.15, 4.02, r"Fijar $y_0 = 1$", fontsize=8.0, fontweight="bold", color=PALETA["ambar"], ha="left", va="center", bbox=bbox_lbl)

    ax.annotate("", xy=(2.5, 1.72), xytext=(2.5, 2.30), arrowprops={"arrowstyle": "-|>", "color": PALETA["petroleo"], "lw": 1.6})
    ax.text(2.64, 2.01, "Mejor solución\nentera de la rama", fontsize=7.5, color=PALETA["petroleo"], va="center", ha="left")

    ax.annotate("", xy=(7.5, 1.72), xytext=(7.5, 2.30), arrowprops={"arrowstyle": "-|>", "color": PALETA["rojo"], "lw": 1.6, "ls": "--"})
    ax.text(7.64, 2.01, "Se descarta al\nsuperar 640.00", fontsize=7.5, color=PALETA["rojo"], va="center", ha="left")

    ax.set_title("Árbol de ramificación y acotamiento en la localización de tres centros de acopio", fontsize=11.3, pad=6)
    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_09_arbol_bb.pdf")


def main() -> None:
    configurar_estilo_academico()
    generar_planos_cortantes()
    generar_arbol_bb()
    print("Figuras del Módulo 09 generadas correctamente.")


if __name__ == "__main__":
    main()
