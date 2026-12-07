"""
Validacion end-to-end del Grupo 5.

Para cada programa:
  1. Compila (lexico -> sintactico -> semantico -> .ci + .tm) con CompilerPipeline.
  2. Ejecuta el .tm en el simulador TM       (salida "obtenida" real del compilador).
  3. Ejecuta el .ci con un interprete TAC independiente (valida el codigo intermedio).
  4. Compara ambas salidas contra la salida esperada (calculada a mano).
  5. Genera Grupo5/EVIDENCIA.md con codigo fuente, codigo intermedio y casos.

Uso (desde la raiz del proyecto):   python Grupo5/run_grupo5.py
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

from compiler.pipeline import CompilerPipeline  # noqa: E402
from compiler.tm_simulator.tm_simulator import TMSimulator, StepResult  # noqa: E402

PROGRAMS = os.path.join(HERE, "programas")
OUT_DIR = os.path.join(HERE, "salida")

# (archivo, titulo, [(entradas, salida_esperada), ...])
CASES = [
    ("programa1_cilindro.jpp", "Programa 1 - Cilindro (secuencial)", [
        ([2, 5], [62.832, 62.832]),
        ([1.5, 4], [37.6992, 28.2744]),
        ([0, 10], [0, 0]),
        ([10, 0.5], [31.416, 157.08]),
    ]),
    ("programa2_sueldo.jpp", "Programa 2 - Aumento de sueldo (selectiva doble)", [
        ([800], [920]),
        ([1000], [1120]),
        ([999.99], [1149.9885]),
        ([1500], [1680]),
        ([0], [0]),
    ]),
    ("programa3_facultades.jpp", "Programa 3 - Facultades menores (selectiva anidada)", [
        ([2021001, 1, 6, 8.8], [2021001, 1, 1]),     # Economia, limite inclusivo
        ([2021002, 1, 5, 9.5], []),                  # Economia, semestre insuficiente
        ([2021003, 1, 6, 8.7], []),                  # Economia, promedio insuficiente
        ([2021004, 2, 7, 8.6], [2021004, 2, 1]),     # Computacion aceptado
        ([2021005, 2, 6, 8.9], []),                  # Computacion, semestre debe ser > 6
        ([2021006, 2, 7, 8.5], []),                  # Computacion, promedio debe ser > 8.5
        ([2021007, 3, 6, 8.6], [2021007, 3, 1]),     # Administracion aceptado
        ([2021008, 3, 5, 9.9], []),                  # Administracion, semestre debe ser > 5
        ([2021009, 4, 6, 8.51], [2021009, 4, 1]),    # Contabilidad aceptado
        ([2021010, 4, 6, 8.5], []),                  # Contabilidad, promedio debe ser > 8.5
        ([2021011, 5, 9, 10], []),                   # Carrera inexistente
    ]),
    ("programa4_mayor_menor.jpp", "Programa 4 - Mayor y menor de N enteros (repetitiva)", [
        ([5, 3, 9, -2, 7, 4], [9, -2]),
        ([1, 42], [42, 42]),
        ([3, 5, 5, 5], [5, 5]),
        ([4, -8, -3, -10, -1], [-1, -10]),
        ([0], []),
    ]),
    ("programa5_vinos.jpp", "Programa 5 - Produccion de vino (repetitiva anidada)", [
        # b) 150,105,70   a) 22,140,30,56,77   c) anio 2, 60 L   d) anio 2
        ([3, 10, 20, 30, 40, 50, 5, 60, 0, 15, 25, 7, 60, 0, 1, 2],
         [150, 105, 70, 22, 140, 30, 56, 77, 2, 60, 2]),
        # sin anio con tipo 3 = 0 -> no hay salida d)
        ([1, 1, 2, 3, 4, 5], [15, 1, 2, 3, 4, 5, 1, 2]),
        ([2, 0, 0, 0, 0, 0, 0, 7, 0, 0, 0], [0, 7, 0, 7, 0, 0, 0, 2, 7, 1]),
        ([0], [0, 0, 0, 0, 0, 0, -1]),
    ]),
]


# ----------------------------------------------------------------------------
# Interprete independiente de codigo intermedio de tres direcciones (.ci)
# ----------------------------------------------------------------------------
def _num(tok):
    if tok == "true":
        return 1
    if tok == "false":
        return 0
    return float(tok) if "." in tok else int(tok)


def run_tac(ci_code, symbols, inputs, max_steps=200000):
    dtypes = {s.name: s.dtype for s in symbols}
    lines = [ln.strip() for ln in ci_code.splitlines() if ln.strip()]
    labels = {ln[:-1]: i for i, ln in enumerate(lines) if ln.endswith(":") and " " not in ln}
    env, outputs, feed = {}, [], iter(inputs)

    def val(tok):
        if tok in env:
            return env[tok]
        return _num(tok)

    def coerce(name, v):
        t = dtypes.get(name)
        if t == "float":
            return float(v)
        if t == "int":
            return int(v)
        return v

    def binop(a, op, b):
        if op == "+": return a + b
        if op == "-": return a - b
        if op == "*": return a * b
        if op == "/":
            if isinstance(a, int) and isinstance(b, int):
                q = abs(a) // abs(b)
                return -q if (a < 0) ^ (b < 0) else q
            return a / b
        if op == "%": return a - int(a / b) * b
        if op == "^": return a ** b
        if op == "<": return int(a < b)
        if op == "<=": return int(a <= b)
        if op == ">": return int(a > b)
        if op == ">=": return int(a >= b)
        if op == "==": return int(a == b)
        if op == "!=": return int(a != b)
        if op == "&&": return int(bool(a) and bool(b))
        if op == "||": return int(bool(a) or bool(b))
        raise ValueError(f"operador desconocido {op}")

    pc, steps = 0, 0
    while pc < len(lines):
        steps += 1
        if steps > max_steps:
            raise RuntimeError("TAC: limite de pasos excedido")
        ln = lines[pc]
        pc += 1
        parts = ln.split()
        if ln.endswith(":") and len(parts) == 1:
            continue
        if parts[0] == "read":
            env[parts[1]] = coerce(parts[1], _num(str(next(feed))))
        elif parts[0] == "write":
            if ln[len("write "):].startswith('"'):
                continue  # cadenas: solo decorativas
            outputs.append(val(parts[1]))
        elif parts[0] == "goto":
            pc = labels[parts[1]]
        elif parts[0] in ("if_false", "if_true"):
            cond = bool(val(parts[1]))
            if cond == (parts[0] == "if_true"):
                pc = labels[parts[3]]
        elif len(parts) >= 3 and parts[1] == "=":
            dst = parts[0]
            if len(parts) == 3:
                env[dst] = coerce(dst, val(parts[2]))
            elif len(parts) == 4 and parts[2].startswith("!"):
                env[dst] = int(not val(parts[2][1:]))
            elif len(parts) == 4 and parts[2] == "!":
                env[dst] = int(not val(parts[3]))
            else:
                env[dst] = coerce(dst, binop(val(parts[2]), parts[3], val(parts[4])))
        else:
            raise ValueError(f"instruccion TAC no reconocida: {ln}")
    return outputs


def close(a, b, tol):
    return len(a) == len(b) and all(abs(x - y) <= tol for x, y in zip(a, b))


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    report = ["# Evidencia de validacion - Grupo 5\n",
              "Generado por `python Grupo5/run_grupo5.py`.\n",
              "*TM* = salida real del simulador sobre el `.tm` generado. "
              "*TAC* = salida de un interprete independiente sobre el `.ci` generado.\n"]
    failures = 0

    for fname, title, cases in CASES:
        src_path = os.path.join(PROGRAMS, fname)
        stem = os.path.splitext(fname)[0]
        proj = os.path.join(OUT_DIR, stem)
        shutil.rmtree(proj, ignore_errors=True)
        result = CompilerPipeline(project_root=proj).run(src_path, target_stage="full")

        report.append(f"\n---\n\n## {title}\n")
        report.append("### Codigo fuente\n```c\n" + result.source_code.strip() + "\n```\n")

        if not result.success:
            failures += 1
            msgs = "\n".join(f"{d.phase}: {d.message} (Ln {d.line})" for d in result.diagnostics)
            print(f"[FAIL] {title}: no compila\n{msgs}")
            report.append("**NO COMPILA**\n```\n" + msgs + "\n```\n")
            continue

        report.append("### Codigo intermedio (.ci)\n```\n" + result.ci_code.strip() + "\n```\n")
        report.append("### Casos de prueba\n")
        report.append("| # | Entradas | Esperado | Obtenido (TM) | Obtenido (TAC) | Resultado |")
        report.append("|---|----------|----------|---------------|----------------|-----------|")

        for idx, (inputs, expected) in enumerate(cases, start=1):
            sim = TMSimulator()
            sim.load_code(result.tm_code)
            feed = iter(inputs)
            tm_out = sim.run(input_callback=lambda: next(feed), quiet=True, max_steps=200000)
            tm_ok = sim.last_status == StepResult.HALT and close(tm_out, expected, 1e-9)

            tac_out = run_tac(result.ci_code, result.symbols, inputs)
            tac_ok = close(tac_out, expected, 1e-3)  # TAC usa pi real, TM usa 3.1416 (4 decimales)

            ok = tm_ok and tac_ok
            failures += 0 if ok else 1
            tag = "OK" if ok else "FALLO"
            print(f"[{tag}] {title} caso {idx}: in={inputs} esperado={expected} TM={tm_out} TAC={tac_out}")
            fmt = lambda xs: str([round(x, 4) if isinstance(x, float) else x for x in xs])
            report.append(f"| {idx} | `{inputs}` | `{expected}` | `{fmt(tm_out)}` | `{fmt(tac_out)}` | {tag} |")

        report.append("")

    with open(os.path.join(HERE, "EVIDENCIA.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(report) + "\n")

    print("\nRESULTADO:", "TODO CORRECTO" if failures == 0 else f"{failures} fallos")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
