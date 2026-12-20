"""Offline unit tests for era-02-axial-classical."""

from __future__ import annotations

import ast
import contextlib
import io
import pathlib
import unittest

from era02_axial import loto_kaleidoscope_gain, verify_era02_evidence
from era02_axial.cli import main as cli_main

ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestEra02Axial(unittest.TestCase):
    """Verify Kaleidoscope LOTO gain, 1:1 PREREG SHA pin, and code hygiene."""

    def test_loto_kaleidoscope_gain_positive(self) -> None:
        """Confirm LOTO centroid beats mean single-witness cosine under orthogonal noise."""
        w = [[1.0, 0.5, 0.0, 0.0], [1.0, -0.5, 0.0, 0.0], [1.0, 0.0, 0.5, 0.0], [1.0, 0.0, -0.5, 0.0]]
        res = loto_kaleidoscope_gain(w)
        self.assertGreater(res["delta_gain"], 0.05)

    def test_evidence_cli_and_pep257(self) -> None:
        """Confirm Era 02 PREREG SHA pin matches, CLI succeeds, and docstrings/paths are clean."""
        rep = verify_era02_evidence(ROOT / "evidence")
        self.assertFalse(rep["certifies_zero_unknowns"])
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(cli_main(["audit-evidence"]), 0)
        self.assertIn("PVFT-ERA02", buf.getvalue())
        for p in sorted(ROOT.rglob("*.py")):
            if "__pycache__" in p.parts:
                continue
            txt = p.read_text(encoding="utf-8")
            self.assertNotIn("/home/" + "orwel", txt)
            tree = ast.parse(txt, filename=str(p))
            self.assertIsNotNone(ast.get_docstring(tree), msg=str(p))
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and not node.name.startswith("_"):
                    self.assertIsNotNone(ast.get_docstring(node), msg=f"{p}:{node.name}")


if __name__ == "__main__":
    unittest.main()
