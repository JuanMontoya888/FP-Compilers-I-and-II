import importlib.util
import os

import pytest

from compiler.pipeline import CompilerPipeline
from compiler.tm_simulator.tm_simulator import StepResult, TMSimulator

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("run_grupo5", os.path.join(ROOT, "Grupo5", "run_grupo5.py"))
g5 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(g5)

ALL = [(f, t, i, e) for f, t, cases in g5.CASES for i, e in cases]


@pytest.mark.parametrize("fname,title,inputs,expected", ALL, ids=lambda v: v if isinstance(v, str) and v.endswith(".jpp") else None)
def test_grupo5_tm_and_tac(fname, title, inputs, expected, tmp_path):
    result = CompilerPipeline(project_root=str(tmp_path)).run(os.path.join(g5.PROGRAMS, fname), target_stage="full")
    assert result.success, result.diagnostics

    sim = TMSimulator()
    sim.load_code(result.tm_code)
    feed = iter(inputs)
    out = sim.run(input_callback=lambda: next(feed), quiet=True, max_steps=200000)
    assert sim.last_status == StepResult.HALT
    assert g5.close(out, expected, 1e-9)
    assert g5.close(g5.run_tac(result.ci_code, result.symbols, inputs), expected, 1e-3)


def _run(src, inputs, tmp_path):
    result = CompilerPipeline(project_root=str(tmp_path)).run(src, target_stage="full")
    assert result.success, result.diagnostics
    sim = TMSimulator()
    sim.load_code(result.tm_code)
    feed = iter(inputs)
    return result, sim.run(input_callback=lambda: next(feed), quiet=True, max_steps=20000)


def test_float_fixed_point_arithmetic(tmp_path):
    src = "main { float a = 2.5; int k = 3; float r; r = a * k / 2 + 0.25; cout << r; cout << k; }"
    _, out = _run(src, [], tmp_path)
    assert out == [4.0, 3]


def test_float_cin_and_unary(tmp_path):
    src = "main { float x; cin >> x; x++; cout << x; }"
    _, out = _run(src, ["2.5"], tmp_path)
    assert out == [3.5]


def test_temp_does_not_collide_with_user_variable_named_t1(tmp_path):
    src = "main { int t1 = 2; int t2 = 3; int r; r = (t1 + t2) * (t1 + 1); cout << r; }"
    result, out = _run(src, [], tmp_path)
    assert out == [15]
    assert g5.run_tac(result.ci_code, result.symbols, []) == [15]


def test_source_file_with_utf8_bom_compiles(tmp_path):
    p = tmp_path / "bom.jpp"
    p.write_bytes(b"\xef\xbb\xbf" + b"main { int a = 1; cout << a; }")
    result = CompilerPipeline(project_root=str(tmp_path)).run(str(p), target_stage="full")
    assert result.success, result.diagnostics
