"""Auditor automatizado de figuras, LaTeX, cuadernos y estilo editorial para MA2001B."""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

import nbclient
import nbformat

RAIZ_LECCIONES = Path(__file__).resolve().parents[1]
DIR_ES = RAIZ_LECCIONES / "es"
DIR_COMUN = DIR_ES / "comun"
DIR_GUIA = DIR_ES / "guia_sincronizacion_bloque_id"

# Reglas editoriales para archivos orientados al estudiantado
PATRONES_ABREVIATURAS: list[tuple[str, str]] = [
    (r"(?i)\bp\.\s*ej\.", "abreviatura 'p. ej.' (usar 'por ejemplo')"),
    (r"(?i)\betc\.", "abreviatura 'etc.'"),
    (r"(?i)\bvs\.", "abreviatura 'vs.' (usar 'frente a' o 'contra')"),
    (r"(?i)\baprox\.", "abreviatura 'aprox.' (usar 'aproximadamente')"),
    (r"(?i)\bmáx\.", "abreviatura 'máx.' (usar 'máximo')"),
    (r"(?i)\bmín\.", "abreviatura 'mín.' (usar 'mínimo')"),
    (r"(?i)\bnúm\.", "abreviatura 'núm.' (usar 'número')"),
    (r"(?i)\bpág\.", "abreviatura 'pág.' (usar 'página')"),
    (r"(?i)\bsec\.", "abreviatura 'sec.' (usar 'sección')"),
    (r"(?i)\bep\.", "abreviatura 'ep.' (usar 'episodio')"),
    (r"\bSec\.", "abreviatura 'Sec.' (usar 'Sección')"),
    (r"\bSem\.", "abreviatura 'Sem.' (usar 'Semana')"),
    (r"\bDra\.", "abreviatura 'Dra.' (usar 'Doctora')"),
    (r"\bDr\.", "abreviatura 'Dr.' (usar 'Doctor')"),
    (r"\bIng\.", "abreviatura 'Ing.' (usar 'Ingeniería' o 'Ingeniero')"),
    (r"\bLic\.", "abreviatura 'Lic.' (usar 'Licenciatura' o 'Licenciado')"),
]

PATRONES_PROHIBIDOS: list[tuple[str, str]] = [
    (r"[A-Za-z]:\\", "ruta absoluta local de Windows"),
    (r"(?i)C:/Users/", "ruta absoluta local de Windows"),
    (r"(?i)E:/Repositories/", "ruta interna de trabajo"),
    (r"(?i)H:/Mi\s+unidad/", "ruta interna de Google Drive"),
    (r"(?i)\brepositorios?\b", "mención a 'repositorio' en texto estudiantil"),
]

PATRONES_CODIGOS_HEREDADOS: list[tuple[str, str]] = [
    (r"\be\d{2}\b", "código heredado tipo eNN"),
    (r"\bL\d{2}\b", "código heredado tipo LXX"),
]

PATRON_URL = re.compile(r"https?://[^\s\)\]\}>\"']+")
PATRON_MATH_INLINE = re.compile(r"\$[^$]+\$")
PATRON_BIB_CMD = re.compile(r"\\(?:cite|bibliography|bibliographystyle|label|ref|eqref|autoref|url|href)\{[^}]*\}")
PATRON_COMANDO_TEX = re.compile(r"\\[a-zA-Z@]+")
PATRON_PIP = re.compile(r"^\s*(?:!|%)pip\s+install\b.*$", re.MULTILINE)


def descubrir_modulos(filtros: list[str] | None, todos: bool) -> list[Path]:
    """Localiza las carpetas de módulo bajo es/ según los filtros recibidos."""
    candidatos = sorted(
        p for p in DIR_ES.iterdir() if p.is_dir() and re.match(r"^\d{2}_", p.name)
    )
    if todos or not filtros:
        return candidatos
    seleccionados: list[Path] = []
    for prefijo in filtros:
        clave = prefijo.zfill(2) if prefijo.isdigit() else prefijo
        coincidencias = [p for p in candidatos if p.name.startswith(clave)]
        if not coincidencias:
            raise FileNotFoundError(f"No se encontró un módulo que comience con '{prefijo}'.")
        seleccionados.extend(coincidencias)
    # Deduplicar conservando orden
    return list(dict.fromkeys(seleccionados))


def limpiar_linea_para_auditoria(linea: str, es_tex: bool) -> str:
    """Elimina URLs y sintaxis técnica para reducir falsos positivos en prosa."""
    texto = PATRON_URL.sub("", linea)
    if es_tex:
        # Omitir líneas de comentario puro de LaTeX
        if texto.lstrip().startswith("%"):
            return ""
        # Quitar comentarios en línea no escapados
        texto = re.sub(r"(?<!\\)%.*$", "", texto)
        texto = PATRON_BIB_CMD.sub("", texto)
        texto = PATRON_MATH_INLINE.sub("", texto)
        texto = PATRON_COMANDO_TEX.sub("", texto)
    return texto


def auditar_texto_editorial(ruta: Path, contenido: str, es_tex: bool = False) -> list[str]:
    """Revisa un texto estudiantil contra abreviaturas, rutas internas y términos prohibidos."""
    hallazgos: list[str] = []
    for num_linea, linea in enumerate(contenido.splitlines(), start=1):
        # Las rutas locales se revisan también sin limpiar comandos
        linea_sin_urls = PATRON_URL.sub("", linea)
        for patron, descripcion in PATRONES_PROHIBIDOS:
            if re.search(patron, linea_sin_urls):
                hallazgos.append(f"{ruta.relative_to(RAIZ_LECCIONES)}:{num_linea}: {descripcion}")
        limpia = limpiar_linea_para_auditoria(linea, es_tex=es_tex)
        if not limpia:
            continue
        for patron, descripcion in PATRONES_ABREVIATURAS:
            if re.search(patron, limpia):
                hallazgos.append(f"{ruta.relative_to(RAIZ_LECCIONES)}:{num_linea}: {descripcion}")
        for patron, descripcion in PATRONES_CODIGOS_HEREDADOS:
            if re.search(patron, limpia):
                hallazgos.append(f"{ruta.relative_to(RAIZ_LECCIONES)}:{num_linea}: {descripcion}")
    return hallazgos


def auditar_editorial_carpeta(carpeta: Path) -> list[str]:
    """Audita los archivos .tex, .md e .ipynb visibles para estudiantes en una carpeta."""
    hallazgos: list[str] = []
    for ruta in sorted(carpeta.iterdir()):
        if ruta.suffix == ".tex":
            hallazgos.extend(
                auditar_texto_editorial(ruta, ruta.read_text(encoding="utf-8"), es_tex=True)
            )
        elif ruta.suffix == ".md":
            hallazgos.extend(
                auditar_texto_editorial(ruta, ruta.read_text(encoding="utf-8"), es_tex=False)
            )
        elif ruta.suffix == ".ipynb":
            nb = nbformat.read(ruta, as_version=4)
            for idx, celda in enumerate(nb.cells, start=1):
                if celda.cell_type in {"markdown", "code"}:
                    encontrados = auditar_texto_editorial(
                        ruta, celda.source, es_tex=(celda.cell_type == "markdown")
                    )
                    for item in encontrados:
                        hallazgos.append(f"{item} [celda {idx}]")
    return hallazgos


def ejecutar_figuras(carpeta: Path) -> list[str]:
    """Ejecuta figuras/generar_figuras.py si existe en la carpeta del módulo."""
    script = carpeta / "figuras" / "generar_figuras.py"
    if not script.exists():
        return []
    print(f"  [figuras] Ejecutando {script.relative_to(RAIZ_LECCIONES)} ...")
    proc = subprocess.run(
        [sys.executable, str(script)],
        cwd=str(carpeta),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode != 0:
        return [
            f"Fallo al generar figuras en {carpeta.name}:\n{proc.stdout}\n{proc.stderr}"
        ]
    return []


def compilar_latex(ruta_tex: Path) -> tuple[list[str], list[str]]:
    """Compila un documento LaTeX con pdflatex y bibtex si aplica."""
    errores: list[str] = []
    advertencias: list[str] = []
    carpeta = ruta_tex.parent
    nombre_base = ruta_tex.stem
    env = os.environ.copy()
    sep = os.pathsep
    texinputs_prev = env.get("TEXINPUTS", "")
    env["TEXINPUTS"] = f"{DIR_COMUN}{sep}{carpeta}{sep}{texinputs_prev}"
    bibinputs_prev = env.get("BIBINPUTS", "")
    env["BIBINPUTS"] = f"{DIR_COMUN}{sep}{bibinputs_prev}"

    def correr_pdflatex() -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                "pdflatex",
                "-interaction=nonstopmode",
                "-halt-on-error",
                ruta_tex.name,
            ],
            cwd=str(carpeta),
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )

    print(f"  [latex] Compilando {ruta_tex.relative_to(RAIZ_LECCIONES)} ...")
    p1 = correr_pdflatex()
    if p1.returncode != 0:
        errores.append(
            f"Fallo en primera pasada de pdflatex para {ruta_tex.name}:\n{p1.stdout[-2000:]}"
        )
        return errores, advertencias

    ruta_aux = carpeta / f"{nombre_base}.aux"
    if ruta_aux.exists() and r"\bibdata" in ruta_aux.read_text(encoding="utf-8", errors="replace"):
        pb = subprocess.run(
            ["bibtex", nombre_base],
            cwd=str(carpeta),
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if pb.returncode != 0:
            errores.append(
                f"Fallo en bibtex para {ruta_tex.name}:\n{pb.stdout}\n{pb.stderr}"
            )
            return errores, advertencias

    p2 = correr_pdflatex()
    if p2.returncode != 0:
        errores.append(
            f"Fallo en segunda pasada de pdflatex para {ruta_tex.name}:\n{p2.stdout[-2000:]}"
        )
        return errores, advertencias

    p3 = correr_pdflatex()
    if p3.returncode != 0:
        errores.append(
            f"Fallo en tercera pasada de pdflatex para {ruta_tex.name}:\n{p3.stdout[-2000:]}"
        )
        return errores, advertencias

    ruta_log = carpeta / f"{nombre_base}.log"
    if ruta_log.exists():
        log_txt = ruta_log.read_text(encoding="utf-8", errors="replace")
        for patron, etiqueta in [
            (r"Undefined control sequence", "secuencia de control indefinida"),
            (r"LaTeX Warning: Reference `[^']+' on page \d+ undefined", "referencia indefinida"),
            (r"LaTeX Warning: Citation `[^']+' on page \d+ undefined", "cita indefinida"),
            (r"There were undefined references", "existen referencias indefinidas"),
            (r"LaTeX Warning: Label `[^']+' multiply defined", "etiqueta duplicada"),
        ]:
            coincidencias = re.findall(patron, log_txt)
            if coincidencias:
                errores.append(
                    f"{ruta_tex.name}: {etiqueta} ({len(coincidencias)} ocurrencia(s))"
                )
        for match in re.finditer(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_txt):
            ancho = float(match.group(1))
            if ancho > 15.0:
                advertencias.append(
                    f"{ruta_tex.name}: desborde horizontal severo de {ancho:.1f} pt"
                )
    return errores, advertencias


def ejecutar_cuaderno(ruta_nb: Path) -> list[str]:
    """Valida y ejecuta una copia en memoria del cuaderno omitiendo instalaciones pip."""
    print(f"  [colab] Ejecutando {ruta_nb.relative_to(RAIZ_LECCIONES)} ...")
    nb = nbformat.read(ruta_nb, as_version=4)
    try:
        nbformat.validate(nb)
    except nbformat.ValidationError as exc:
        return [f"{ruta_nb.name}: esquema de cuaderno inválido: {exc}"]

    # Reemplazar %pip / !pip únicamente en la copia temporal de verificación local
    for celda in nb.cells:
        if celda.cell_type == "code":
            celda.source = PATRON_PIP.sub(
                "# Instalación omitida en verificación local (gestionada por uv)",
                celda.source,
            )

    cliente = nbclient.NotebookClient(
        nb,
        timeout=180,
        kernel_name="python3",
        resources={"metadata": {"path": str(ruta_nb.parent)}},
    )
    try:
        cliente.execute()
    except Exception as exc:
        return [f"{ruta_nb.name}: error de ejecución: {exc}"]
    return []


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--modulo",
        action="append",
        dest="modulos",
        help="Prefijo numérico del módulo a verificar (por ejemplo 00 o 01).",
    )
    parser.add_argument(
        "--incluir-guia",
        action="store_true",
        help="Incluye la guía semanal de sincronización del bloque de investigación y desarrollo.",
    )
    parser.add_argument(
        "--todos",
        action="store_true",
        help="Verifica todos los módulos, la guía de sincronización y el índice de es/.",
    )
    parser.add_argument("--omitir-latex", action="store_true")
    parser.add_argument("--omitir-notebooks", action="store_true")
    args = parser.parse_args()

    carpetas = descubrir_modulos(args.modulos, todos=args.todos)
    if (args.incluir_guia or args.todos) and DIR_GUIA.exists():
        carpetas.append(DIR_GUIA)

    errores: list[str] = []
    advertencias: list[str] = []

    for carpeta in carpetas:
        print(f"Auditando {carpeta.relative_to(RAIZ_LECCIONES)} ...")
        errores.extend(ejecutar_figuras(carpeta))
        if not args.omitir_latex:
            for ruta_tex in sorted(carpeta.glob("*.tex")):
                errs, advs = compilar_latex(ruta_tex)
                errores.extend(errs)
                advertencias.extend(advs)
        if not args.omitir_notebooks:
            for ruta_nb in sorted(carpeta.glob("*.ipynb")):
                errores.extend(ejecutar_cuaderno(ruta_nb))
        hallazgos_ed = auditar_editorial_carpeta(carpeta)
        for h in hallazgos_ed:
            errores.append(f"[editorial] {h}")

    # Auditar también es/README.md si existe
    readme_es = DIR_ES / "README.md"
    if readme_es.exists():
        for h in auditar_texto_editorial(readme_es, readme_es.read_text(encoding="utf-8")):
            errores.append(f"[editorial] {h}")

    # Auditar es/comun/episodios_podcast.tex y autoestudio.sty por rutas internas
    for archivo_comun in sorted(DIR_COMUN.glob("*.tex")):
        for h in auditar_texto_editorial(
            archivo_comun, archivo_comun.read_text(encoding="utf-8"), es_tex=True
        ):
            errores.append(f"[editorial] {h}")

    print("\n--- Resumen de verificación ---")
    if advertencias:
        print(f"Advertencias ({len(advertencias)}):")
        for adv in advertencias:
            print(f"  AVISO: {adv}")
    if errores:
        print(f"Errores ({len(errores)}):")
        for err in errores:
            print(f"  ERROR: {err}")
        return 1

    print("Verificación completada sin errores.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
