import os
import sys
from pathlib import Path
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

from run_falsifier import output_enabled  # noqa: E402


class RunnerModeTests(unittest.TestCase):
    def test_no_write_environment_switch(self):
        with patch.dict(os.environ, {"DIMTRANS_NO_WRITE": "1"}):
            self.assertFalse(output_enabled())
        with patch.dict(os.environ, {}, clear=True):
            self.assertTrue(output_enabled())


if __name__ == "__main__":
    unittest.main()
