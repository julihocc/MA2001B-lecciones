"""Genera las figuras vectoriales académicas del Módulo 08 (Tema 8)."""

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


def generar_camino_corto() -> None:
    """Genera fig_08_camino_corto.pdf mostrando el grafo de siete nodos y la ruta óptima."""
    pos: dict[int, tuple[float, float]] = {
        0: (0.0, 1.0),
        1: (1.5, 2.0),
        2: (1.5, 0.0),
        3: (3.2, 2.0),
        4: (3.2, 0.0),
        5: (4.8, 1.2),
        6: (6.3, 1.0),
    }
    arcos: list[tuple[int, int, int]] = [
        (0, 1, 4), (0, 2, 2), (1, 2, 1), (1, 3, 5), (2, 3, 8), (2, 4, 10),
        (3, 4, 2), (3, 5, 6), (4, 5, 3), (4, 6, 7), (5, 6, 2),
    ]
    ruta_opt = {(0, 1), (1, 3), (3, 4), (4, 5), (5, 6)}
    desplazamientos: dict[tuple[int, int], tuple[float, float]] = {
        (0, 1): (-0.08, 0.14),
        (0, 2): (-0.08, -0.16),
        (1, 2): (-0.19, 0.0),
        (1, 3): (0.0, 0.16),
        (2, 3): (-0.16, 0.14),
        (2, 4): (0.0, -0.17),
        (3, 4): (-0.18, 0.0),
        (3, 5): (0.08, 0.16),
        (4, 5): (0.14, -0.12),
        (4, 6): (0.08, -0.17),
        (5, 6): (0.04, 0.18),
    }

    fig, ax = plt.subplots(figsize=(8.6, 4.3))
    for u, v, w in arcos:
        es_opt = (u, v) in ruta_opt
        color = PALETA["azul"] if es_opt else PALETA["gris_borde"]
        lw = 2.8 if es_opt else 1.4
        z = 3 if es_opt else 2
        ax.annotate(
            "",
            xy=pos[v],
            xytext=pos[u],
            arrowprops={
                "arrowstyle": "-|>",
                "color": color,
                "lw": lw,
                "shrinkA": 18,
                "shrinkB": 18,
                "mutation_scale": 14,
            },
            zorder=z,
        )
        mx = 0.5 * (pos[u][0] + pos[v][0]) + desplazamientos[(u, v)][0]
        my = 0.5 * (pos[u][1] + pos[v][1]) + desplazamientos[(u, v)][1]
        ax.text(
            mx,
            my,
            f"{w}",
            ha="center",
            va="center",
            fontsize=8.6,
            fontweight="bold" if es_opt else "normal",
            color=PALETA["azul"] if es_opt else PALETA["pizarra"],
            bbox={
                "boxstyle": "round,pad=0.14",
                "facecolor": "white",
                "edgecolor": PALETA["azul"] if es_opt else PALETA["gris_borde"],
                "lw": 0.9 if es_opt else 0.6,
                "alpha": 0.96,
            },
            zorder=4,
        )

    dist = {0: 0, 1: 4, 2: 2, 3: 9, 4: 11, 5: 14, 6: 16}
    for n, (x, y) in pos.items():
        if n == 0:
            fc, ec = "#F0FDFA", PALETA["petroleo"]
        elif n == 6:
            fc, ec = "#FEF2F2", PALETA["rojo"]
        elif n in {1, 3, 4, 5}:
            fc, ec = PALETA["fondo_region"], PALETA["azul"]
        else:
            fc, ec = PALETA["fondo_suave"], PALETA["pizarra"]
        circ = mpatches.Circle((x, y), 0.25, facecolor=fc, edgecolor=ec, lw=1.8, zorder=5)
        ax.add_patch(circ)
        ax.text(x, y, f"{n}", ha="center", va="center", fontsize=10.5, fontweight="bold", color=PALETA["pizarra"], zorder=6)
        dy_d = 0.38 if n in {1, 3, 5} else -0.38
        ax.text(x, y + dy_d, f"$d={dist[n]}$", ha="center", va="center", fontsize=8.0, color=PALETA["pizarra"])

    ax.text(0.0, 1.48, "Base (origen)", ha="center", fontsize=8.0, fontweight="bold", color=PALETA["petroleo"])
    ax.text(6.3, 1.48, "Hospital (destino)", ha="center", fontsize=8.0, fontweight="bold", color=PALETA["rojo"])

    linea_opt = mpatches.Patch(color=PALETA["azul"], label="Camino más corto: $0 \\to 1 \\to 3 \\to 4 \\to 5 \\to 6$ (tiempo total = 16 minutos)")
    linea_no = mpatches.Patch(color=PALETA["gris_borde"], label="Otros arcos dirigidos (pesos en minutos)")
    ax.legend(handles=[linea_opt, linea_no], loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=2, fontsize=8.2)

    ax.set_xlim(-0.65, 7.05)
    ax.set_ylim(-0.72, 2.72)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Red vial dirigida de siete nodos y árbol de distancias desde el nodo 0")
    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_08_camino_corto.pdf")


def generar_flujo_max_corte() -> None:
    """Genera fig_08_flujo_max_corte.pdf mostrando flujo máximo y corte mínimo = 23."""
    pos: dict[int, tuple[float, float]] = {
        0: (0.0, 1.0),
        1: (1.9, 2.05),
        2: (1.9, -0.05),
        3: (4.0, 2.05),
        4: (4.0, -0.05),
        5: (5.9, 1.0),
    }
    # (u, v, flujo, cap, rad, dx, dy)
    arcos: list[tuple[int, int, int, int, float, float, float]] = [
        (0, 1, 13, 16, 0.0, -0.18, 0.22),
        (0, 2, 10, 13, 0.0, -0.18, -0.22),
        (1, 2, 1, 10, 0.20, -0.45, 0.02),
        (2, 1, 0, 4, 0.20, 0.45, -0.02),
        (1, 3, 12, 12, 0.0, 0.0, 0.22),
        (2, 4, 11, 14, 0.0, -0.15, -0.24),
        (3, 2, 0, 9, 0.0, -0.15, 0.20),
        (3, 5, 19, 20, 0.0, 0.16, 0.22),
        (4, 3, 7, 7, 0.0, -0.34, -0.12),
        (4, 5, 4, 4, 0.0, 0.22, -0.23),
    ]
    corte_arcos = {(1, 3), (4, 3), (4, 5)}

    fig, ax = plt.subplots(figsize=(8.8, 4.7))

    # Curva del corte mínimo que separa S = {0, 1, 2, 4} y T = {3, 5}
    xc = np.array([2.95, 2.95, 3.05, 4.55, 5.10])
    yc = np.array([2.65, 1.38, 0.90, 0.72, -0.60])
    ax.plot(xc, yc, color=PALETA["rojo"], ls="--", lw=2.1, zorder=1, label="Corte mínimo $(S, T)$: $12 + 7 + 4 = 23$")
    ax.text(2.95, 2.75, "Corte mínimo = 23", ha="center", va="bottom", fontsize=8.4, fontweight="bold", color=PALETA["rojo"])

    for u, v, f, cap, rad, dx, dy in arcos:
        en_corte = (u, v) in corte_arcos
        color = PALETA["rojo"] if en_corte else (PALETA["azul"] if f > 0 else PALETA["gris_borde"])
        lw = 2.6 if en_corte else (2.0 if f > 0 else 1.2)
        ax.annotate(
            "",
            xy=pos[v],
            xytext=pos[u],
            arrowprops={
                "arrowstyle": "-|>",
                "color": color,
                "lw": lw,
                "shrinkA": 18,
                "shrinkB": 18,
                "mutation_scale": 13,
                "connectionstyle": f"arc3,rad={rad}",
            },
            zorder=3 if en_corte else 2,
        )
        mx = 0.5 * (pos[u][0] + pos[v][0]) + dx
        my = 0.5 * (pos[u][1] + pos[v][1]) + dy
        ax.text(
            mx,
            my,
            f"{f}/{cap}",
            ha="center",
            va="center",
            fontsize=8.0,
            fontweight="bold" if en_corte else "normal",
            color=PALETA["rojo"] if en_corte else PALETA["pizarra"],
            bbox={
                "boxstyle": "round,pad=0.14",
                "facecolor": "white",
                "edgecolor": PALETA["rojo"] if en_corte else PALETA["gris_borde"],
                "lw": 1.0 if en_corte else 0.6,
                "alpha": 0.96,
            },
            zorder=4,
        )

    conjunto_S = {0, 1, 2, 4}
    for n, (x, y) in pos.items():
        if n in conjunto_S:
            fc, ec = PALETA["fondo_region"], PALETA["azul"]
        else:
            fc, ec = "#FEF2F2", PALETA["rojo"]
        circ = mpatches.Circle((x, y), 0.25, facecolor=fc, edgecolor=ec, lw=1.8, zorder=5)
        ax.add_patch(circ)
        ax.text(x, y, f"{n}", ha="center", va="center", fontsize=10.5, fontweight="bold", color=PALETA["pizarra"], zorder=6)

    ax.text(0.0, 1.48, "Fuente (S)", ha="center", fontsize=8.0, fontweight="bold", color=PALETA["azul"])
    ax.text(5.9, 1.48, "Sumidero (T)", ha="center", fontsize=8.0, fontweight="bold", color=PALETA["rojo"])

    h_s = mpatches.Patch(facecolor=PALETA["fondo_region"], edgecolor=PALETA["azul"], label="Lado $S = \\{0, 1, 2, 4\\}$")
    h_t = mpatches.Patch(facecolor="#FEF2F2", edgecolor=PALETA["rojo"], label="Lado $T = \\{3, 5\\}$")
    h_c = mpatches.Patch(color=PALETA["rojo"], label="Arcos saturados en el corte ($f/u$)")
    ax.legend(handles=[h_s, h_t, h_c], loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=3, fontsize=8.1)

    ax.set_xlim(-0.65, 6.60)
    ax.set_ylim(-0.78, 3.05)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Red hidráulica: flujo máximo igual a capacidad del corte mínimo (23 unidades)")
    guardar_figura_pdf(fig, DIR_FIGURAS / "fig_08_flujo_max_corte.pdf")


def main() -> None:
    configurar_estilo_academico()
    generar_camino_corto()
    generar_flujo_max_corte()
    print("Figuras del Módulo 08 generadas correctamente.")


if __name__ == "__main__":
    main()
