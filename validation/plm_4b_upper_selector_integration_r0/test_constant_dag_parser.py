from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from constant_dag_check import audit_source


ROOT = Path(__file__).resolve().parents[2]


class ConstantDagParserTest(unittest.TestCase):
    def test_repaired_appendix_has_acyclic_upstream_to_downstream_order(self) -> None:
        result = audit_source(ROOT / "paper/master_r9/appendices/B_upper_proof.tex")
        self.assertTrue(result.ok, result.failures)
        self.assertEqual(result.topological_order[:4], ("C_f", "C_J", "K_1_star", "C_rad"))

    def test_downstream_redefinition_is_rejected(self) -> None:
        source = (ROOT / "paper/master_r9/appendices/B_upper_proof.tex").read_text(encoding="utf-8")
        mutated = source.replace("\\tag{B.12}", "\\tag{B.12}\n\\[K_d:=16.\\]", 1)
        with tempfile.TemporaryDirectory(prefix="plm4b_dag_test_") as tmp:
            path = Path(tmp) / "B_upper_proof.tex"
            path.write_text(mutated, encoding="utf-8")
            result = audit_source(path)
        self.assertFalse(result.ok)
        self.assertTrue(any("K_d" in failure and "assignment" in failure for failure in result.failures))

    def test_parent_appendix_fails_missing_frozen_nodes(self) -> None:
        result = audit_source(ROOT / "paper/iclr2027_candidate_c6_r1/appendices/B_upper_proof.tex")
        self.assertFalse(result.ok)
        self.assertTrue(any("C_f" in failure for failure in result.failures))


if __name__ == "__main__":
    unittest.main(verbosity=2)

