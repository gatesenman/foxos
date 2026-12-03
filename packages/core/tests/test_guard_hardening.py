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


class TestSecretBom(unittest.TestCase):
    def test_utf8_bom_secrets_file_is_readable(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            os.environ["FOXOS_HOME"] = td
            path = Path(td) / "secrets.json"
            payload = {"OPENAI_API_KEY": {"value": "sk-live-abcdef", "updated": "2026-01-01T00:00:00+0000"}}
            path.write_bytes(b"\xef\xbb\xbf" + json.dumps(payload).encode("utf-8"))
            loaded = _load()
            self.assertIn("OPENAI_API_KEY", loaded)
            self.assertEqual(get("OPENAI_API_KEY"), "sk-live-abcdef")


if __name__ == "__main__":
    unittest.main()
