"""Guards for secrets, workspace roots, lock keys, and host-place detection."""

from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path

from foxos.errors import FoxError
from foxos.hostguard import place
from foxos.locks import _lock_file
from foxos.secrets import _check_name, _load, get, put
from foxos.workspace import Workspace, default_root


class TestSecretNames(unittest.TestCase):
    def test_whitespace_only_names_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            os.environ["FOXOS_HOME"] = td
            with self.assertRaises(FoxError) as ctx:
                put("   \t  ", "s3cret-value")
            self.assertEqual(ctx.exception.code, "USAGE")


if __name__ == "__main__":
    unittest.main()
