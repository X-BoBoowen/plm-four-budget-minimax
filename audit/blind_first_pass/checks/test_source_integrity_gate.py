"""Regression gate for PLM-4B-PROOF-COMPLETE-R1 source integrity.

The target is supplied through PLM_SOURCE_TREE.  This is deliberately a gate,
not a test that blesses the protected R0 defects: the old Candidate-C1 tree
must fail, while each repaired R1 tree must pass.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

MODULE_ROOT = Path(__file__).resolve().parents[1]
if str(MODULE_ROOT) not in sys.path:
    sys.path.insert(0, str(MODULE_ROOT))

from source_integrity import scan_tree  # noqa: E402

PROJECT_ROOT = Path(__file__).resolve().parents[3]
OLD_C1 = PROJECT_ROOT / "paper" / "iclr2027_candidate_c1"
NEW_C1 = PROJECT_ROOT / "paper" / "iclr2027_candidate_c1_r1"
NEW_MASTER = PROJECT_ROOT / "paper" / "master_r3"


def test_target_tree_has_no_source_integrity_defects() -> None:
    raw_target = os.environ.get("PLM_SOURCE_TREE")
    assert raw_target, "PLM_SOURCE_TREE must name the source tree under audit"
    target = Path(raw_target)
    assert target.is_dir(), f"source tree does not exist: {target}"
    defects = scan_tree(target)
    assert not defects, "source-integrity defects:\n" + "\n".join(
        defect.render() for defect in defects
    )


def test_protected_r0_exposes_the_preregistered_mutations() -> None:
    defects = scan_tree(OLD_C1)
    signatures = {(item.path, item.code, item.detail) for item in defects}
    assert ("appendices/B_upper_proof.tex", "lone-CR", "") in signatures
    assert sum(item.detail == "qquad" for item in defects) == 4
    assert len(defects) == 5


def test_both_r1_delivery_trees_are_clean() -> None:
    assert not scan_tree(NEW_C1)
    assert not scan_tree(NEW_MASTER)


if __name__ == "__main__":
    test_protected_r0_exposes_the_preregistered_mutations()
    test_both_r1_delivery_trees_are_clean()
    print("PASS: protected R0 fails with five preregistered defects")
    print("PASS: Candidate-C1-R1 and Master-R3 have zero defects")
